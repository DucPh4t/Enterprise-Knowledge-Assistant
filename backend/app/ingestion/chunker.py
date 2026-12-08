"""Deterministic page/section-aware token chunker implementing §5.2."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from typing import Protocol
from uuid import UUID

from app.ingestion.cleaner import clean_text, is_boilerplate_short_page
from app.ingestion.models import (
    ChunkRecord,
    IngestionError,
    IngestionErrorCode,
    Locator,
    ParsedBlock,
    ParsedDocument,
    derive_chunk_id,
)

CHUNKER_VERSION = "eka-chunker-1.0"
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-Ỹ0-9\[])")


class TokenizerProvider(Protocol):
    """Abstraction over embedding tokenizer (real BGE-M3 tokenizer or deterministic fallback)."""

    name: str

    def count_tokens(self, text: str) -> int: ...

    def split_to_token_windows(self, text: str, max_tokens: int, overlap: int) -> list[str]: ...


class WhitespaceTokenizer:
    """Deterministic model-free tokenizer for offline unit tests and CI."""

    name: str = "whitespace-proxy-1.0"

    def count_tokens(self, text: str) -> int:
        # Add +2 to mirror XLM-RoBERTa BOS/EOS special tokens
        words = text.split()
        return len(words) + 2 if words else 0

    def split_to_token_windows(self, text: str, max_tokens: int, overlap: int) -> list[str]:
        words = text.split()
        if not words:
            return []
        effective_max = max(max_tokens - 2, 1)
        effective_overlap = min(max(overlap, 0), max(effective_max - 1, 0))
        step = max(effective_max - effective_overlap, 1)
        windows: list[str] = []
        start = 0
        while start < len(words):
            end = min(start + effective_max, len(words))
            windows.append(" ".join(words[start:end]))
            if end >= len(words):
                break
            start += step
        return windows


class HfTokenizerProvider:
    """Hugging Face tokenizer wrapper (used with BAAI/bge-m3 when models group is installed)."""

    def __init__(self, model_name: str = "BAAI/bge-m3") -> None:
        from transformers import AutoTokenizer

        self.name = f"hf:{model_name}"
        self._tokenizer = AutoTokenizer.from_pretrained(model_name)

    def count_tokens(self, text: str) -> int:
        if not text.strip():
            return 0
        ids: list[int] = self._tokenizer.encode(text, add_special_tokens=True)
        return len(ids)

    def split_to_token_windows(self, text: str, max_tokens: int, overlap: int) -> list[str]:
        ids: list[int] = self._tokenizer.encode(text, add_special_tokens=False)
        if not ids:
            return []
        effective_max = max(max_tokens - 2, 1)
        effective_overlap = min(max(overlap, 0), max(effective_max - 1, 0))
        step = max(effective_max - effective_overlap, 1)
        windows: list[str] = []
        start = 0
        while start < len(ids):
            end = min(start + effective_max, len(ids))
            decoded_raw = self._tokenizer.decode(ids[start:end], skip_special_tokens=True)
            decoded = (
                decoded_raw.strip()
                if isinstance(decoded_raw, str)
                else " ".join(decoded_raw).strip()
            )
            if decoded:
                windows.append(decoded)
            if end >= len(ids):
                break
            start += step
        return windows


@dataclass(frozen=True)
class ChunkConfig:
    chunk_size_tokens: int = 400
    chunk_overlap_tokens: int = 60
    min_chunk_tokens: int = 50
    hard_max_tokens: int = 460
    max_utf8_bytes: int = 16_384
    max_chunks_per_version: int = 5000


@dataclass
class _DraftChunk:
    text: str
    new_tokens: int
    locator: Locator


def _merge_locators(first: Locator, second: Locator) -> Locator:
    line_start = (
        min(first.line_start, second.line_start)
        if first.line_start is not None and second.line_start is not None
        else first.line_start or second.line_start
    )
    line_end = (
        max(first.line_end, second.line_end)
        if first.line_end is not None and second.line_end is not None
        else first.line_end or second.line_end
    )
    para_start = (
        min(first.paragraph_start, second.paragraph_start)
        if first.paragraph_start is not None and second.paragraph_start is not None
        else first.paragraph_start or second.paragraph_start
    )
    para_end = (
        max(first.paragraph_end, second.paragraph_end)
        if first.paragraph_end is not None and second.paragraph_end is not None
        else first.paragraph_end or second.paragraph_end
    )
    return Locator(
        page=first.page,
        section=first.section or second.section,
        line_start=line_start,
        line_end=line_end,
        paragraph_start=para_start,
        paragraph_end=para_end,
    )


def _split_oversized_unit(
    text: str,
    max_tokens: int,
    overlap: int,
    max_bytes: int,
    tokenizer: TokenizerProvider,
) -> list[str]:
    """Deterministically split a single oversized unit by sentence then token/UTF-8 windows."""
    if tokenizer.count_tokens(text) <= max_tokens and len(text.encode("utf-8")) <= max_bytes:
        return [text]

    sentences = [s.strip() for s in _SENTENCE_SPLIT_RE.split(text) if s.strip()]
    if len(sentences) > 1:
        pieces: list[str] = []
        current = ""
        for sent in sentences:
            candidate = f"{current} {sent}".strip() if current else sent
            if (
                tokenizer.count_tokens(candidate) <= max_tokens
                and len(candidate.encode("utf-8")) <= max_bytes
            ):
                current = candidate
            else:
                if current:
                    pieces.append(current)
                if (
                    tokenizer.count_tokens(sent) <= max_tokens
                    and len(sent.encode("utf-8")) <= max_bytes
                ):
                    current = sent
                else:
                    pieces.extend(
                        _enforce_utf8_cap(
                            tokenizer.split_to_token_windows(sent, max_tokens, overlap),
                            max_bytes,
                        )
                    )
                    current = ""
        if current:
            pieces.append(current)
        return _enforce_utf8_cap(pieces, max_bytes)

    return _enforce_utf8_cap(
        tokenizer.split_to_token_windows(text, max_tokens, overlap),
        max_bytes,
    )


def _enforce_utf8_cap(parts: list[str], max_bytes: int) -> list[str]:
    """Guarantee every string is <= max_bytes UTF-8 without splitting multi-byte codepoints."""
    out: list[str] = []
    for part in parts:
        cleaned = part.strip()
        if not cleaned:
            continue
        if len(cleaned.encode("utf-8")) <= max_bytes:
            out.append(cleaned)
            continue
        buf: list[str] = []
        buf_bytes = 0
        for ch in cleaned:
            ch_bytes = len(ch.encode("utf-8"))
            if buf_bytes + ch_bytes > max_bytes and buf:
                chunk_str = "".join(buf).strip()
                if chunk_str:
                    out.append(chunk_str)
                buf = [ch]
                buf_bytes = ch_bytes
            else:
                buf.append(ch)
                buf_bytes += ch_bytes
        if buf:
            chunk_str = "".join(buf).strip()
            if chunk_str:
                out.append(chunk_str)
    return out


def _group_key(block: ParsedBlock) -> tuple[int | None, str | None]:
    if block.locator.page is not None:
        return (block.locator.page, block.locator.section)
    return (None, block.locator.section)


def _prefix_heading(heading: str | None, text: str) -> str:
    if not heading:
        return text
    stripped_heading = heading.strip()
    if not stripped_heading or text.startswith(stripped_heading):
        return text
    return f"{stripped_heading}\n{text}"


def _tail_overlap_text(text: str, overlap_tokens: int, tokenizer: TokenizerProvider) -> str:
    if overlap_tokens <= 0:
        return ""
    words = text.split()
    if not words:
        return ""
    # Take trailing words fitting within overlap_tokens
    selected: list[str] = []
    for word in reversed(words):
        candidate = " ".join(reversed([*selected, word]))
        if tokenizer.count_tokens(candidate) > overlap_tokens:
            break
        selected.append(word)
    return " ".join(reversed(selected))


def chunk_document(
    parsed: ParsedDocument,
    *,
    document_id: UUID,
    version_id: UUID,
    tokenizer: TokenizerProvider,
    config: ChunkConfig | None = None,
) -> tuple[list[ChunkRecord], list[str]]:
    """Chunk a ParsedDocument deterministically per §5.2 invariants."""
    cfg = config or ChunkConfig()
    warnings = list(parsed.warnings)

    # Group contiguous blocks sharing the same (page, section) boundary
    groups: list[list[ParsedBlock]] = []
    for block in parsed.blocks:
        cleaned = clean_text(block.text)
        if not cleaned:
            continue
        cleaned_block = ParsedBlock(text=cleaned, locator=block.locator, heading=block.heading)
        if groups and _group_key(groups[-1][0]) == _group_key(cleaned_block):
            groups[-1].append(cleaned_block)
        else:
            groups.append([cleaned_block])

    # Handle short PDF pages (§5.2)
    filtered_groups: list[list[ParsedBlock]] = []
    page_groups: dict[int, list[list[ParsedBlock]]] = {}
    for grp in groups:
        page = grp[0].locator.page
        if page is not None:
            page_groups.setdefault(page, []).append(grp)

    dropped_pages: set[int] = set()
    for page, p_grps in page_groups.items():
        combined_page_text = "\n".join(b.text for g in p_grps for b in g)
        if tokenizer.count_tokens(
            combined_page_text
        ) < cfg.min_chunk_tokens and is_boilerplate_short_page(combined_page_text):
            dropped_pages.add(page)
            warnings.append(f"SHORT_PAGE_DROPPED:{page}")

    for grp in groups:
        page = grp[0].locator.page
        if page is not None and page in dropped_pages:
            continue
        filtered_groups.append(grp)

    drafts: list[_DraftChunk] = []

    for grp in filtered_groups:
        heading = grp[0].heading or grp[0].locator.section
        group_drafts: list[_DraftChunk] = []

        # Break group blocks into atomic units fitting chunk_size_tokens
        units: list[tuple[str, Locator]] = []
        heading_overhead = tokenizer.count_tokens(heading) if heading else 0
        unit_budget = max(cfg.chunk_size_tokens - heading_overhead, 40)
        for blk in grp:
            sub_units = _split_oversized_unit(
                blk.text,
                max_tokens=unit_budget,
                overlap=cfg.chunk_overlap_tokens,
                max_bytes=cfg.max_utf8_bytes - (len(heading.encode("utf-8")) + 2 if heading else 0),
                tokenizer=tokenizer,
            )
            for sub in sub_units:
                units.append((sub, blk.locator))

        current_parts: list[str] = []
        current_loc: Locator | None = None
        prev_overlap: str = ""

        def _commit_current(
            grp_heading: str | None = heading,
            out_drafts: list[_DraftChunk] = group_drafts,
        ) -> None:
            nonlocal current_parts, current_loc, prev_overlap
            if not current_parts or current_loc is None:
                return
            new_body = "\n\n".join(current_parts).strip()
            new_tok = tokenizer.count_tokens(new_body)
            combined = f"{prev_overlap}\n{new_body}".strip() if prev_overlap else new_body
            final_text = _prefix_heading(grp_heading, combined)

            # Enforce hard token & byte caps by dropping overlap first if needed
            if (
                tokenizer.count_tokens(final_text) > cfg.hard_max_tokens
                or len(final_text.encode("utf-8")) > cfg.max_utf8_bytes
            ):
                final_text = _prefix_heading(grp_heading, new_body)

            for safe_piece in _split_oversized_unit(
                final_text,
                max_tokens=cfg.hard_max_tokens,
                overlap=0,
                max_bytes=cfg.max_utf8_bytes,
                tokenizer=tokenizer,
            ):
                out_drafts.append(
                    _DraftChunk(
                        text=safe_piece,
                        new_tokens=new_tok,
                        locator=current_loc,
                    )
                )
            prev_overlap = _tail_overlap_text(new_body, cfg.chunk_overlap_tokens, tokenizer)
            current_parts = []
            current_loc = None

        for unit_text, unit_loc in units:
            candidate_parts = [*current_parts, unit_text]
            candidate_new = "\n\n".join(candidate_parts).strip()
            candidate_full = _prefix_heading(
                heading,
                f"{prev_overlap}\n{candidate_new}".strip() if prev_overlap else candidate_new,
            )
            if current_parts and (
                tokenizer.count_tokens(candidate_full) > cfg.chunk_size_tokens
                or len(candidate_full.encode("utf-8")) > cfg.max_utf8_bytes
            ):
                _commit_current()
                current_parts = [unit_text]
                current_loc = unit_loc
            else:
                current_parts = candidate_parts
                current_loc = (
                    _merge_locators(current_loc, unit_loc) if current_loc is not None else unit_loc
                )

        _commit_current()

        # Same-page & same-section PDF tail-chunk merging (§5.2: NEW tokens only)
        if (
            len(group_drafts) >= 2
            and group_drafts[-1].locator.page is not None
            and group_drafts[-1].locator.page == group_drafts[-2].locator.page
            and group_drafts[-1].locator.section == group_drafts[-2].locator.section
            and group_drafts[-1].new_tokens < cfg.min_chunk_tokens
        ):
            merged_text = f"{group_drafts[-2].text}\n\n{group_drafts[-1].text}".strip()
            if (
                tokenizer.count_tokens(merged_text) <= cfg.hard_max_tokens
                and len(merged_text.encode("utf-8")) <= cfg.max_utf8_bytes
            ):
                merged_loc = _merge_locators(group_drafts[-2].locator, group_drafts[-1].locator)
                group_drafts[-2] = _DraftChunk(
                    text=merged_text,
                    new_tokens=group_drafts[-2].new_tokens + group_drafts[-1].new_tokens,
                    locator=merged_loc,
                )
                group_drafts.pop()

        drafts.extend(group_drafts)

    # Dedup exact repeated chunks within same version AND same locator (§5.2)
    seen_keys: set[tuple[str, str]] = set()
    deduped: list[_DraftChunk] = []
    for draft in drafts:
        loc_key = draft.locator.model_dump_json()
        text_hash = hashlib.sha256(draft.text.encode("utf-8")).hexdigest()
        key = (text_hash, loc_key)
        if key in seen_keys:
            continue
        seen_keys.add(key)
        deduped.append(draft)

    if not deduped:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message="Không tạo được chunk hợp lệ nào từ tài liệu.",
            status_code=422,
        )
    if len(deduped) > cfg.max_chunks_per_version:
        raise IngestionError(
            ingestion_code=IngestionErrorCode.PARSE_FAILED,
            message=f"Số chunk vượt quá giới hạn tối đa ({cfg.max_chunks_per_version}).",
            status_code=422,
        )

    records: list[ChunkRecord] = []
    for ordinal, draft in enumerate(deduped):
        text_bytes = draft.text.encode("utf-8")
        tok_count = max(tokenizer.count_tokens(draft.text), 1)
        records.append(
            ChunkRecord(
                chunk_id=derive_chunk_id(version_id, ordinal),
                document_id=document_id,
                version_id=version_id,
                ordinal=ordinal,
                text=draft.text,
                text_hash=hashlib.sha256(text_bytes).hexdigest(),
                locator=draft.locator,
                token_count=tok_count,
                byte_length=len(text_bytes),
                parser_version=parsed.parser_version,
                chunker_version=CHUNKER_VERSION,
            )
        )

    return records, warnings
