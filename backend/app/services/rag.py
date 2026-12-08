"""Core RAGService orchestrating ACL scope, retrieval, context budget, and validated generation."""

from __future__ import annotations

import dataclasses
import logging
import time
import unicodedata
from datetime import UTC, date, datetime

from app.core.errors import (
    DomainError,
    DomainErrorCode,
    ServiceUnavailableError,
    ValidationDomainError,
)
from app.domain.rag import (
    AnswerStatus,
    AuthoritativeChunk,
    ChatHistoryTurn,
    GenerationConfig,
    LLMMessage,
    LLMUsage,
    Principal,
    RAGResponse,
    RetrievalConfig,
)
from app.generation.citations import OutputValidationError, validate_and_normalize_generation
from app.generation.context import build_context_and_messages
from app.generation.prompts import (
    PROMPT_VERSION,
    build_retry_correction_prompt,
    safe_abstention_message,
)
from app.providers.llm import LLMProvider
from app.retrieval.dense import Retriever
from app.retrieval.repository import AccessPolicy, ChunkRepository

logger = logging.getLogger("eka.services.rag")


def _validate_and_normalize_query(question: str, *, max_question_chars: int = 2000) -> str:
    """Validate and NFC-normalize user query preserving Vietnamese diacritics & policy codes."""
    if not isinstance(question, str):
        raise ValidationDomainError("Câu hỏi phải là chuỗi văn bản hợp lệ.")
    if "\x00" in question:
        raise ValidationDomainError("Câu hỏi chứa ký tự không hợp lệ.")
    cleaned = unicodedata.normalize("NFC", question).strip()
    if not cleaned:
        raise ValidationDomainError("Câu hỏi không được để trống.")
    if len(cleaned) > max_question_chars:
        raise ValidationDomainError(
            f"Câu hỏi vượt quá giới hạn {max_question_chars} ký tự.",
            details={"max_question_chars": max_question_chars, "length": len(cleaned)},
        )
    return cleaned


def _sum_usage(first: LLMUsage, second: LLMUsage) -> LLMUsage:
    return LLMUsage(
        prompt_tokens=first.prompt_tokens + second.prompt_tokens,
        completion_tokens=first.completion_tokens + second.completion_tokens,
        total_tokens=first.total_tokens + second.total_tokens,
        prompt_cache_hit_tokens=first.prompt_cache_hit_tokens + second.prompt_cache_hit_tokens,
        prompt_cache_miss_tokens=first.prompt_cache_miss_tokens + second.prompt_cache_miss_tokens,
        estimated_cost_usd=round(first.estimated_cost_usd + second.estimated_cost_usd, 8),
    )


class RAGService:
    """Phase-agnostic RAG orchestrator backed by AccessPolicy, ChunkRepository, Retriever & LLM."""

    def __init__(
        self,
        *,
        access_policy: AccessPolicy,
        chunk_repository: ChunkRepository,
        retriever: Retriever,
        llm_provider: LLMProvider,
        llm_context_window: int = 65536,
        context_token_budget: int = 3000,
        max_output_tokens: int = 512,
        max_chat_history_turns: int = 4,
        max_question_chars: int = 2000,
        request_timeout_seconds: int = 180,
    ) -> None:
        self._policy = access_policy
        self._repo = chunk_repository
        self._retriever = retriever
        self._llm = llm_provider
        self._llm_context_window = llm_context_window
        self._context_token_budget = context_token_budget
        self._max_output_tokens = max_output_tokens
        self._max_chat_history_turns = max_chat_history_turns
        self._max_question_chars = max_question_chars
        self._request_timeout_seconds = request_timeout_seconds

    async def answer(
        self,
        *,
        question: str,
        principal: Principal,
        as_of: date | None = None,
        retrieval_config: RetrievalConfig | None = None,
        generation_config: GenerationConfig | None = None,
        history_turns: list[ChatHistoryTurn] | None = None,
    ) -> RAGResponse:
        started = time.monotonic()
        normalized_q = _validate_and_normalize_query(
            question, max_question_chars=self._max_question_chars
        )
        effective_date = as_of or datetime.now(tz=UTC).date()
        ret_cfg = retrieval_config or RetrievalConfig()
        gen_cfg = generation_config or GenerationConfig(
            model=self._llm.model_name,
            max_tokens=self._max_output_tokens,
        )

        # Step 1: Build server-side RetrievalScope; empty allowlist short-circuits before
        # retrieval and LLM (A02-2, §8.2.2).
        scope = self._policy.build_retrieval_scope(principal, as_of=effective_date)
        if scope.is_empty:
            return RAGResponse(
                answer_status=AnswerStatus.INSUFFICIENT_EVIDENCE,
                answer=safe_abstention_message(normalized_q),
                citations=[],
                supplied_chunk_ids=[],
                retrieved_hits=[],
                reference_date=effective_date,
                prompt_version=PROMPT_VERSION,
                short_circuited_empty_scope=True,
            )

        # Step 2: Retrieve ranked candidate hits within RetrievalScope
        hits = self._retriever.search(
            normalized_q, scope, dataclasses.replace(ret_cfg, principal=principal)
        )
        if not hits:
            return RAGResponse(
                answer_status=AnswerStatus.INSUFFICIENT_EVIDENCE,
                answer=safe_abstention_message(normalized_q),
                citations=[],
                supplied_chunk_ids=[],
                retrieved_hits=[],
                reference_date=effective_date,
                prompt_version=PROMPT_VERSION,
            )

        # Step 3: Authoritative ChunkRepository reload + ACL recheck before generation (§8.2.5)
        candidate_ids = [h.chunk_id for h in hits]
        try:
            hydrated_map = self._repo.get_authorized_chunks(candidate_ids, principal, scope)
        except DomainError:
            raise
        except Exception as exc:
            logger.error("authoritative_chunk_reload_failed", extra={"error": type(exc).__name__})
            raise ServiceUnavailableError(
                "Không thể xác minh quyền truy cập nguồn tài liệu.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc

        verified_chunks: list[AuthoritativeChunk] = []
        for hit in hits:
            chunk = hydrated_map.get(hit.chunk_id)
            if chunk is not None:
                verified_chunks.append(chunk)
            if len(verified_chunks) >= ret_cfg.context_top_k:
                break

        if not verified_chunks:
            return RAGResponse(
                answer_status=AnswerStatus.INSUFFICIENT_EVIDENCE,
                answer=safe_abstention_message(normalized_q),
                citations=[],
                supplied_chunk_ids=[],
                retrieved_hits=hits,
                reference_date=effective_date,
                prompt_version=PROMPT_VERSION,
            )

        # Step 4: Build context with deterministic token budget priority (§8.2.8)
        built = build_context_and_messages(
            question=normalized_q,
            chunks=verified_chunks,
            reference_date=effective_date,
            llm_context_window=self._llm_context_window,
            context_token_budget=self._context_token_budget,
            max_output_tokens=gen_cfg.max_tokens,
            history_turns=history_turns,
            max_chat_history_turns=self._max_chat_history_turns,
        )

        # If no evidence chunk fit inside budget, abstain safely without invoking LLM
        if not built.labeled_chunks:
            return RAGResponse(
                answer_status=AnswerStatus.INSUFFICIENT_EVIDENCE,
                answer=safe_abstention_message(normalized_q),
                citations=[],
                supplied_chunk_ids=[],
                retrieved_hits=hits,
                reference_date=effective_date,
                prompt_version=PROMPT_VERSION,
                estimated_prompt_tokens=built.estimated_prompt_tokens,
            )

        # Step 5: Call LLM with at most 1 bounded retry on strict output validation error (§8.2.9)
        messages = list(built.messages)
        total_usage = LLMUsage()
        retry_count = 0
        last_model: str | None = None
        last_provider: str | None = None

        for attempt in range(2):
            elapsed = time.monotonic() - started
            remaining_deadline = self._request_timeout_seconds - elapsed
            if remaining_deadline <= 1.0:
                raise DomainError(
                    code=DomainErrorCode.LLM_TIMEOUT,
                    message="Hết thời hạn xử lý yêu cầu trả lời.",
                    status_code=504,
                )

            attempt_cfg = gen_cfg.model_copy(
                update={
                    "timeout_seconds": max(1, min(gen_cfg.timeout_seconds, int(remaining_deadline)))
                }
            )
            llm_result = await self._llm.generate(messages, attempt_cfg)
            total_usage = _sum_usage(total_usage, llm_result.usage)
            last_model = llm_result.model
            last_provider = llm_result.provider

            try:
                validated = validate_and_normalize_generation(
                    raw_content=llm_result.content,
                    question=normalized_q,
                    label_map=built.label_map,
                )
            except OutputValidationError as exc:
                logger.warning(
                    "generation_output_validation_failed",
                    extra={"attempt": attempt + 1, "reason": str(exc)},
                )
                if attempt == 0:
                    retry_count = 1
                    correction = build_retry_correction_prompt(str(exc), built.supplied_labels)
                    messages = [
                        *built.messages,
                        LLMMessage(role="assistant", content=llm_result.content),
                        LLMMessage(role="user", content=correction),
                    ]
                    continue
                raise DomainError(
                    code=DomainErrorCode.GENERATION_INVALID,
                    message="Mô hình trả về định dạng câu trả lời hoặc trích dẫn không hợp lệ.",
                    status_code=502,
                ) from exc

            # Step 6: Post-generation authorization recheck before returning answer (§9.3, SEC15)
            supplied_ids = [ch.chunk_id for _, ch in built.labeled_chunks]
            post_authorized = self._repo.get_authorized_chunks(supplied_ids, principal, scope)
            if len(post_authorized) != len(supplied_ids):
                raise DomainError(
                    code=DomainErrorCode.FORBIDDEN,
                    message="Quyền truy cập nguồn tài liệu đã thay đổi trong quá trình xử lý.",
                    status_code=403,
                )

            return RAGResponse(
                answer_status=validated.answer_status,
                answer=validated.answer,
                citations=validated.citations,
                supplied_chunk_ids=supplied_ids,
                retrieved_hits=hits,
                reference_date=effective_date,
                prompt_version=PROMPT_VERSION,
                llm_model=last_model,
                llm_provider=last_provider,
                usage=total_usage,
                estimated_prompt_tokens=built.estimated_prompt_tokens,
                retry_count=retry_count,
            )

        raise DomainError(
            code=DomainErrorCode.GENERATION_INVALID,
            message="Không thể tạo câu trả lời hợp lệ.",
            status_code=502,
        )
