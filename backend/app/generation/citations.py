"""Strict JSON response parser, citation normalizer, and validator (§8.3, SEC21, SEC55)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

from app.domain.rag import AnswerStatus, AuthoritativeChunk, CitationItem
from app.generation.prompts import safe_abstention_message

_ALLOWED_KEYS = frozenset({"status", "answer", "citation_ids"})
_SINGLE_LABEL_RE = re.compile(r"^S[1-9]\d*$")
_VALID_BRACKET_GROUP_RE = re.compile(r"\[S[1-9]\d*(?:\s*,\s*S[1-9]\d*)*\]")
# Any bracket token that looks like a source-citation attempt (including malformed [s1], [S0],
# [S1-S2], [S1; S2], [S1, s2]) so invalid citation syntax is caught rather than ignored.
_CANDIDATE_CITATION_BRACKET_RE = re.compile(r"\[\s*(?:[sS]\s*\d[^\]]*|[sS]\s*,[^\]]*)\]")
_URL_RE = re.compile(r"https?://[^\s)\]>\"']+", re.IGNORECASE)


class OutputValidationError(ValueError):
    """Raised when raw LLM output violates JSON schema, citation, or grounding contracts."""


@dataclass(frozen=True)
class ValidatedGeneration:
    """Validated and normalized model response ready for citation hydration."""

    answer_status: AnswerStatus
    answer: str
    citation_ids: list[str]
    citations: list[CitationItem]


def _reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    obj: dict[str, Any] = {}
    for key, val in pairs:
        if key in obj:
            raise OutputValidationError(f"Duplicate JSON key: {key!r}")
        obj[key] = val
    return obj


def _strip_optional_json_fence(raw_text: str) -> str:
    text = raw_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if len(lines) >= 3 and lines[-1].strip() == "```":
            first_line = lines[0].strip().lower()
            if first_line in {"```", "```json"}:
                return "\n".join(lines[1:-1]).strip()
    return text


def _normalize_inline_citations(answer: str) -> tuple[str, list[str]]:
    """Normalize [S1, S2] / [S1,S2] -> [S1][S2] and reject malformed source brackets (SEC55)."""
    # First check every citation-like bracket is strictly valid
    for match in _CANDIDATE_CITATION_BRACKET_RE.finditer(answer):
        token = match.group(0)
        if not _VALID_BRACKET_GROUP_RE.fullmatch(token):
            raise OutputValidationError(f"Malformed citation syntax: {token!r}")

    ordered_inline_ids: list[str] = []
    seen: set[str] = set()

    def _replace_group(match: re.Match[str]) -> str:
        inner = match.group(0)[1:-1]
        parts = [p.strip() for p in inner.split(",")]
        deduped_local: list[str] = []
        for label in parts:
            if not _SINGLE_LABEL_RE.fullmatch(label):
                raise OutputValidationError(f"Invalid citation label: {label!r}")
            if label not in seen:
                seen.add(label)
                ordered_inline_ids.append(label)
            if label not in deduped_local:
                deduped_local.append(label)
        return "".join(f"[{lbl}]" for lbl in deduped_local)

    normalized = _VALID_BRACKET_GROUP_RE.sub(_replace_group, answer)
    return normalized, ordered_inline_ids


def _check_no_invented_urls(answer: str, label_map: dict[str, AuthoritativeChunk]) -> None:
    urls = _URL_RE.findall(answer)
    if not urls:
        return
    combined_evidence = "\n".join(ch.text for ch in label_map.values())
    for url in urls:
        cleaned = url.rstrip(".,;:")
        if cleaned not in combined_evidence:
            raise OutputValidationError(f"Invented URL not present in evidence: {cleaned!r}")


def _build_citation_items(
    citation_ids: list[str],
    label_map: dict[str, AuthoritativeChunk],
) -> list[CitationItem]:
    items: list[CitationItem] = []
    for label in citation_ids:
        chunk = label_map[label]
        snippet = chunk.text[:300].strip()
        items.append(
            CitationItem(
                label=label,
                chunk_id=chunk.chunk_id,
                document_id=chunk.document_id,
                version_id=chunk.version_id,
                title=chunk.title,
                version_number=chunk.version_number,
                effective_from=chunk.effective_from,
                locator=chunk.locator,
                snippet=snippet,
                is_stale=False,
            )
        )
    return items


def validate_and_normalize_generation(
    *,
    raw_content: str,
    question: str,
    label_map: dict[str, AuthoritativeChunk],
) -> ValidatedGeneration:
    """Strictly parse and validate LLM JSON output and citations (§8.3, SEC21, SEC55)."""
    cleaned = _strip_optional_json_fence(raw_content)
    try:
        parsed = json.loads(cleaned, object_pairs_hook=_reject_duplicate_keys)
    except OutputValidationError:
        raise
    except ValueError as exc:
        raise OutputValidationError(f"Malformed JSON output: {exc}") from exc

    if not isinstance(parsed, dict):
        raise OutputValidationError("Top-level LLM JSON must be an object.")

    keys = set(parsed.keys())
    unknown = keys - _ALLOWED_KEYS
    missing = _ALLOWED_KEYS - keys
    if unknown:
        raise OutputValidationError(f"Unknown JSON fields: {sorted(unknown)}")
    if missing:
        raise OutputValidationError(f"Missing required JSON fields: {sorted(missing)}")

    status_raw = parsed["status"]
    answer_raw = parsed["answer"]
    citation_ids_raw = parsed["citation_ids"]

    if not isinstance(status_raw, str) or status_raw not in {
        AnswerStatus.ANSWERED.value,
        AnswerStatus.INSUFFICIENT_EVIDENCE.value,
    }:
        raise OutputValidationError(f"Invalid status value: {status_raw!r}")
    if not isinstance(answer_raw, str):
        raise OutputValidationError("Field `answer` must be a string.")
    if not isinstance(citation_ids_raw, list) or not all(
        isinstance(item, str) for item in citation_ids_raw
    ):
        raise OutputValidationError("Field `citation_ids` must be a list of strings.")

    # Safe abstention: ignore model free text and return fixed safe message (§8.3)
    if status_raw == AnswerStatus.INSUFFICIENT_EVIDENCE.value:
        return ValidatedGeneration(
            answer_status=AnswerStatus.INSUFFICIENT_EVIDENCE,
            answer=safe_abstention_message(question),
            citation_ids=[],
            citations=[],
        )

    # Answered path: enforce non-empty answer, normalized valid citations, exact set equality,
    # non-empty subset of supplied labels, and zero invented URLs.
    answer_trimmed = answer_raw.strip()
    if not answer_trimmed:
        raise OutputValidationError("Answered response must have non-empty `answer`.")

    deduped_field_ids: list[str] = []
    seen_field: set[str] = set()
    for cid in citation_ids_raw:
        cid_clean = cid.strip()
        if not _SINGLE_LABEL_RE.fullmatch(cid_clean):
            raise OutputValidationError(f"Invalid label in `citation_ids`: {cid!r}")
        if cid_clean not in seen_field:
            seen_field.add(cid_clean)
            deduped_field_ids.append(cid_clean)

    normalized_answer, inline_ids = _normalize_inline_citations(answer_trimmed)

    if not deduped_field_ids:
        raise OutputValidationError("Answered response must include at least one citation.")

    supplied_labels = set(label_map.keys())
    unknown_labels = set(deduped_field_ids) - supplied_labels
    if unknown_labels:
        raise OutputValidationError(
            f"Invented citation label(s) not in supplied context: {sorted(unknown_labels)}"
        )

    if set(inline_ids) != set(deduped_field_ids):
        raise OutputValidationError(
            f"Mismatch between inline citations {inline_ids} and citation_ids {deduped_field_ids}."
        )

    _check_no_invented_urls(normalized_answer, label_map)

    # Preserve first-seen inline citation order in final citations list
    citations = _build_citation_items(inline_ids, label_map)
    return ValidatedGeneration(
        answer_status=AnswerStatus.ANSWERED,
        answer=normalized_answer,
        citation_ids=inline_ids,
        citations=citations,
    )
