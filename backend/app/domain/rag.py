"""Normative RAG domain contracts shared across CLI, API, and evaluation (§8.1-§8.3)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import StrEnum
from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field, model_validator

from app.ingestion.models import Locator


class AnswerStatus(StrEnum):
    """Canonical answer policy outcome distinct from storage/visibility status (§8.3)."""

    ANSWERED = "answered"
    INSUFFICIENT_EVIDENCE = "insufficient_evidence"


class Principal(BaseModel):
    """Authenticated caller identity used by AccessPolicy / AuthorizationService."""

    user_id: str
    role: str = "employee"
    group_slugs: tuple[str, ...] = ("all",)
    is_active: bool = True
    auth_version: int = 1
    session_family_id: str | None = None
    access_expires_at: datetime | None = None


@dataclass(frozen=True)
class RetrievalScope:
    """Immutable server-computed allowlist passed to every Retriever (§8.1)."""

    allowed_version_ids: frozenset[UUID]
    version_to_generation: dict[UUID, UUID] = field(default_factory=dict)
    as_of: date = date(2026, 1, 1)

    @property
    def allowed_generation_ids(self) -> frozenset[UUID]:
        return frozenset(self.version_to_generation.values())

    @property
    def is_empty(self) -> bool:
        return len(self.allowed_version_ids) == 0


@dataclass(frozen=True)
class RetrievalConfig:
    """Retrieval knobs passed into Retriever.search (§8.1-§8.2)."""

    top_k: int = 30
    context_top_k: int = 5
    max_scope_versions: int = 500
    mode: str = "R0"
    dense_top_k: int = 30
    sparse_top_k: int = 30
    fusion_top_k: int = 20
    rrf_k: int = 60
    principal: Principal | None = None  # set by RAGService for ACL-checked reranking


class SearchHit(BaseModel):
    """Ranked candidate returned by a Retriever before authoritative hydration (§8.1)."""

    vector_id: str
    chunk_id: UUID
    version_id: UUID
    generation_id: UUID
    rank: int = Field(ge=1)
    score: float
    channel: str = "dense"


class AuthoritativeChunk(BaseModel):
    """Hydrated chunk loaded from authoritative ChunkRepository after ACL recheck (§8.2)."""

    chunk_id: UUID
    document_id: UUID
    version_id: UUID
    generation_id: UUID
    fixture_id: str
    title: str
    version_number: int = Field(ge=1)
    effective_from: date
    language: str
    group_slugs: list[str]
    ordinal: int = Field(ge=0)
    text: str
    text_hash: str
    locator: Locator


class CitationItem(Locator):
    """Public citation payload shared across JSON, SSE, and CLI transports (§8.3, §10)."""

    label: str
    chunk_id: UUID
    document_id: UUID
    version_id: UUID
    title: str
    version_number: int = Field(ge=1)
    effective_from: date
    locator: Locator
    snippet: str
    is_stale: bool = False

    # A CLI citation is not attached to a persisted message.
    source_path: str | None = None

    @model_validator(mode="before")
    @classmethod
    def include_public_locator_fields(cls, value: Any) -> Any:
        if isinstance(value, dict):
            locator = value.get("locator")
            if isinstance(locator, Locator):
                locator = locator.model_dump()
            if isinstance(locator, dict):
                return {**value, **locator}
        return value


class LLMMessage(BaseModel):
    """Role/content message sent to an LLMProvider."""

    role: str
    content: str


class GenerationConfig(BaseModel):
    """Bounded deterministic generation parameters (§8.2.9)."""

    model: str = "deepseek-chat"
    temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    max_tokens: int = Field(default=512, gt=0)
    seed: int = Field(default=42, ge=0)
    timeout_seconds: int = Field(default=120, gt=0)
    json_mode: bool = True


class LLMUsage(BaseModel):
    """Token and USD cost telemetry returned by LLMProvider (§8.2.9, A02-8)."""

    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
    prompt_cache_hit_tokens: int = 0
    prompt_cache_miss_tokens: int = 0
    estimated_cost_usd: float = 0.0


class LLMResult(BaseModel):
    """Raw completion returned by LLMProvider before citation validation."""

    content: str
    model: str
    provider: str
    usage: LLMUsage = Field(default_factory=LLMUsage)
    latency_ms: float = 0.0
    finish_reason: str | None = None


class ChatHistoryTurn(BaseModel):
    """Complete authorized historical Q&A pair (disambiguation only, §8.4)."""

    question: str
    answer: str
    source_chunk_ids: list[UUID] = Field(default_factory=list)


class RAGResponse(BaseModel):
    """End-to-end validated RAG result produced by RAGService."""

    answer_status: AnswerStatus
    answer: str
    citations: list[CitationItem] = Field(default_factory=list)
    supplied_chunk_ids: list[UUID] = Field(default_factory=list)
    retrieved_hits: list[SearchHit] = Field(default_factory=list)
    reference_date: date
    prompt_version: str
    llm_model: str | None = None
    llm_provider: str | None = None
    usage: LLMUsage = Field(default_factory=LLMUsage)
    estimated_prompt_tokens: int = 0
    retry_count: int = 0
    short_circuited_empty_scope: bool = False
