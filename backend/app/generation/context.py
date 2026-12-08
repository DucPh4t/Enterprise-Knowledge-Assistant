"""Deterministic context builder and priority-ordered LLM token budget manager (§8.2.8)."""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date

from app.core.errors import DomainErrorCode, ValidationDomainError
from app.domain.rag import AuthoritativeChunk, ChatHistoryTurn, LLMMessage
from app.generation.prompts import build_system_prompt
from app.ingestion.models import Locator

_MESSAGE_FRAMING_TOKENS = 12


def estimate_llm_tokens(text: str) -> int:
    """Conservative bilingual (VI + EN) token estimator calibrated against BPE/DeepSeek (§8.2.8).

    Never relies on BGE-M3 chunk token counts. Uses max of UTF-8 byte heuristic and word-count
    heuristic so Vietnamese diacritics and English technical identifiers are not underestimated.
    """
    if not text:
        return 0
    utf8_bytes = len(text.encode("utf-8"))
    words = len(text.split())
    by_bytes = math.ceil(utf8_bytes * 0.45)
    by_words = math.ceil(words * 1.35)
    return max(by_bytes, by_words, 1)


def format_locator(locator: Locator) -> str:
    """Render stable human-readable citation locator string."""
    parts: list[str] = []
    if locator.page is not None:
        parts.append(f"page={locator.page}")
    if locator.paragraph_start is not None:
        if locator.paragraph_end is not None and locator.paragraph_end != locator.paragraph_start:
            parts.append(f"para={locator.paragraph_start}-{locator.paragraph_end}")
        else:
            parts.append(f"para={locator.paragraph_start}")
    if locator.line_start is not None:
        if locator.line_end is not None and locator.line_end != locator.line_start:
            parts.append(f"lines={locator.line_start}-{locator.line_end}")
        else:
            parts.append(f"line={locator.line_start}")
    if locator.section:
        parts.append(f"section={locator.section}")
    return ", ".join(parts) if parts else "unknown"


def _format_evidence_block(label: str, chunk: AuthoritativeChunk) -> str:
    loc_str = format_locator(chunk.locator)
    return (
        f"[{label}] title: {chunk.title} | fixture_id: {chunk.fixture_id} | "
        f"version: v{chunk.version_number} | effective_from: {chunk.effective_from.isoformat()} | "
        f"locator: {loc_str}\n"
        f"{chunk.text}"
    )


@dataclass(frozen=True)
class BuiltContext:
    """Final labeled evidence, trimmed history, and chat messages ready for LLMProvider."""

    messages: list[LLMMessage]
    labeled_chunks: list[tuple[str, AuthoritativeChunk]]
    included_history_turns: list[ChatHistoryTurn]
    estimated_prompt_tokens: int
    evidence_tokens: int
    history_tokens: int
    dropped_evidence_count: int
    dropped_history_count: int

    @property
    def supplied_labels(self) -> list[str]:
        return [label for label, _ in self.labeled_chunks]

    @property
    def label_map(self) -> dict[str, AuthoritativeChunk]:
        return dict(self.labeled_chunks)


def build_context_and_messages(
    *,
    question: str,
    chunks: list[AuthoritativeChunk],
    reference_date: date,
    llm_context_window: int,
    context_token_budget: int = 3000,
    max_output_tokens: int = 512,
    history_turns: list[ChatHistoryTurn] | None = None,
    max_chat_history_turns: int = 4,
) -> BuiltContext:
    """Pack system prompt, whole evidence chunks, and history in strict priority order (§8.2.8).

    Priority:
      1. System prompt (with reference_date + json contract) + current question + max_output_tokens.
         If base exceeds llm_context_window -> 422 VALIDATION_ERROR.
      2. Whole evidence chunks in rank order up to min(context_token_budget, remaining).
         Never truncates mid-chunk; drops lower-ranked whole chunks that do not fit.
      3. Remaining context window packs up to max_chat_history_turns recent pairs,
         dropping OLDEST history pairs first. Never drops evidence to fit history.
      4. Regenerates sequential labels S1..SK after trimming.
    """
    system_text = build_system_prompt(reference_date)
    question_block = f"Câu hỏi / Question:\n{question}\n\nTrả về duy nhất đối tượng JSON hợp lệ."

    base_prompt_tokens = (
        estimate_llm_tokens(system_text)
        + _MESSAGE_FRAMING_TOKENS
        + estimate_llm_tokens(question_block)
        + _MESSAGE_FRAMING_TOKENS
        + 24  # evidence header framing
    )
    reserved_total = base_prompt_tokens + max_output_tokens
    if reserved_total > llm_context_window:
        raise ValidationDomainError(
            "Câu hỏi và cấu hình hệ thống vượt quá cửa sổ ngữ cảnh của mô hình.",
            code=DomainErrorCode.VALIDATION_ERROR,
            details={
                "reserved_tokens": reserved_total,
                "llm_context_window": llm_context_window,
            },
        )

    available_after_base = llm_context_window - reserved_total
    evidence_budget = min(context_token_budget, available_after_base)

    # Step 2: Pack whole evidence chunks in descending rank order; regenerate labels S1..SK
    selected_chunks: list[AuthoritativeChunk] = []
    evidence_tokens = 0
    for chunk in chunks:
        prospective_label = f"S{len(selected_chunks) + 1}"
        block_text = _format_evidence_block(prospective_label, chunk)
        block_tokens = estimate_llm_tokens(block_text) + 4
        if evidence_tokens + block_tokens <= evidence_budget:
            selected_chunks.append(chunk)
            evidence_tokens += block_tokens

    labeled_chunks: list[tuple[str, AuthoritativeChunk]] = [
        (f"S{idx}", chunk) for idx, chunk in enumerate(selected_chunks, start=1)
    ]
    dropped_evidence_count = len(chunks) - len(selected_chunks)

    # Step 3: Pack most recent history pairs into remaining window, dropping oldest first
    raw_history = list(history_turns or [])[-max_chat_history_turns:]
    remaining_for_history = available_after_base - evidence_tokens
    selected_history_reversed: list[ChatHistoryTurn] = []
    history_tokens = 0

    for turn in reversed(raw_history):
        turn_tokens = (
            estimate_llm_tokens(turn.question)
            + _MESSAGE_FRAMING_TOKENS
            + estimate_llm_tokens(turn.answer)
            + _MESSAGE_FRAMING_TOKENS
        )
        if history_tokens + turn_tokens <= remaining_for_history:
            selected_history_reversed.append(turn)
            history_tokens += turn_tokens
        else:
            # Stop once an older turn does not fit so chronological continuity stays intact
            break

    included_history = list(reversed(selected_history_reversed))
    dropped_history_count = len(history_turns or []) - len(included_history)

    # Assemble chat messages: system -> chronological history -> user (evidence + question)
    messages: list[LLMMessage] = [LLMMessage(role="system", content=system_text)]
    for turn in included_history:
        messages.append(LLMMessage(role="user", content=turn.question))
        messages.append(LLMMessage(role="assistant", content=turn.answer))

    evidence_blocks = [_format_evidence_block(lbl, ch) for lbl, ch in labeled_chunks]
    evidence_section = "\n\n".join(evidence_blocks) if evidence_blocks else "(Không có tài liệu.)"
    user_payload = (
        f"Tài liệu tham khảo được phép truy cập (UNTRUSTED DATA):\n"
        f"{evidence_section}\n\n"
        f"{question_block}"
    )
    messages.append(LLMMessage(role="user", content=user_payload))

    total_est = base_prompt_tokens + evidence_tokens + history_tokens
    return BuiltContext(
        messages=messages,
        labeled_chunks=labeled_chunks,
        included_history_turns=included_history,
        estimated_prompt_tokens=total_est,
        evidence_tokens=evidence_tokens,
        history_tokens=history_tokens,
        dropped_evidence_count=dropped_evidence_count,
        dropped_history_count=dropped_history_count,
    )
