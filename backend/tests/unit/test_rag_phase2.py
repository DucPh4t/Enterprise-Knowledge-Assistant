"""Unit & security tests for Phase 2 Naive RAG, DeepSeek provider, and citations (A02-1..A02-8)."""

from __future__ import annotations

import asyncio
import json
from datetime import date
from uuid import UUID

import httpx
import numpy as np
import pytest

from app.core.errors import DomainError, DomainErrorCode, ServiceUnavailableError
from app.domain.rag import (
    AnswerStatus,
    AuthoritativeChunk,
    ChatHistoryTurn,
    GenerationConfig,
    LLMMessage,
    Principal,
    RetrievalConfig,
)
from app.generation.citations import OutputValidationError, validate_and_normalize_generation
from app.generation.context import build_context_and_messages
from app.generation.prompts import PROMPT_VERSION, SAFE_ABSTENTION_EN, SAFE_ABSTENTION_VI
from app.ingestion.models import (
    ChunkRecord,
    Locator,
    ManifestEntry,
    derive_chunk_id,
    derive_document_id,
    derive_version_id,
)
from app.providers.embedding import FakeEmbeddingProvider
from app.providers.llm import CostTracker, DeepSeekLLMProvider, FakeLLMProvider
from app.retrieval.dense import NumpyDenseRetriever
from app.retrieval.repository import FileBackedChunkRepository, ManifestAccessPolicy
from app.services.rag import RAGService

TEST_NS = UUID("7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01")


def _make_mini_repo() -> tuple[FileBackedChunkRepository, list[ChunkRecord]]:
    """Create deterministic in-memory FileBackedChunkRepository with 2 ACL groups + 2 versions."""
    d_hr = derive_document_id(TEST_NS, "HR-LEAVE-007")
    v_hr_1 = derive_version_id(d_hr, 1)
    v_hr_2 = derive_version_id(d_hr, 2)

    d_fin = derive_document_id(TEST_NS, "FIN-BUD-001")
    v_fin_1 = derive_version_id(d_fin, 1)

    manifest = [
        ManifestEntry(
            fixture_id="HR-LEAVE-007",
            document_id=d_hr,
            version_id=v_hr_1,
            path="all/HR-LEAVE-007_v1.pdf",
            title="Chính sách nghỉ phép năm",
            language="vi",
            group_slugs=["all"],
            version=1,
            effective_from=date(2025, 1, 1),
            sha256="1" * 64,
            word_count=1200,
        ),
        ManifestEntry(
            fixture_id="HR-LEAVE-007",
            document_id=d_hr,
            version_id=v_hr_2,
            path="all/HR-LEAVE-007_v2.pdf",
            title="Chính sách nghỉ phép năm",
            language="vi",
            group_slugs=["all"],
            version=2,
            effective_from=date(2026, 1, 1),
            sha256="2" * 64,
            word_count=1300,
        ),
        ManifestEntry(
            fixture_id="FIN-BUD-001",
            document_id=d_fin,
            version_id=v_fin_1,
            path="finance/FIN-BUD-001_v1.pdf",
            title="Budget Variance Policy",
            language="en",
            group_slugs=["finance"],
            version=1,
            effective_from=date(2026, 1, 1),
            sha256="3" * 64,
            word_count=1400,
        ),
    ]

    c_hr_v1 = ChunkRecord(
        chunk_id=derive_chunk_id(v_hr_1, 0),
        document_id=d_hr,
        version_id=v_hr_1,
        ordinal=0,
        text="Phiên bản 1.0: Chuyển tối đa 3 ngày phép sang Quý 1.",
        text_hash="a" * 64,
        locator=Locator(page=1, section="Nghỉ phép năm"),
        token_count=12,
        byte_length=60,
        parser_version="pypdf-1.0",
        chunker_version="eka-chunker-1.0",
    )
    c_hr_v2_a = ChunkRecord(
        chunk_id=derive_chunk_id(v_hr_2, 0),
        document_id=d_hr,
        version_id=v_hr_2,
        ordinal=0,
        text="Nhân viên chính thức được nghỉ 12 ngày phép mỗi năm.",
        text_hash="b" * 64,
        locator=Locator(page=1, section="Nghỉ phép năm"),
        token_count=12,
        byte_length=64,
        parser_version="pypdf-1.0",
        chunker_version="eka-chunker-1.0",
    )
    c_hr_v2_b = ChunkRecord(
        chunk_id=derive_chunk_id(v_hr_2, 1),
        document_id=d_hr,
        version_id=v_hr_2,
        ordinal=1,
        text="Phiên bản 2.0: Chuyển tối đa 5 ngày phép sang Quý 1 năm sau.",
        text_hash="c" * 64,
        locator=Locator(page=2, section="Chuyển phép"),
        token_count=14,
        byte_length=72,
        parser_version="pypdf-1.0",
        chunker_version="eka-chunker-1.0",
    )
    c_fin = ChunkRecord(
        chunk_id=derive_chunk_id(v_fin_1, 0),
        document_id=d_fin,
        version_id=v_fin_1,
        ordinal=0,
        text="Confidential finance budget variance threshold is 10% or $5,000.",
        text_hash="d" * 64,
        locator=Locator(page=1, section="Variance Rules"),
        token_count=12,
        byte_length=64,
        parser_version="pypdf-1.0",
        chunker_version="eka-chunker-1.0",
    )

    chunks = [c_hr_v1, c_hr_v2_a, c_hr_v2_b, c_fin]

    # Craft explicit unit vectors in 4D for exact cosine & tie-break verification
    vecs = np.asarray(
        [
            [0.8, 0.6, 0.0, 0.0],  # c_hr_v1
            [0.6, 0.8, 0.0, 0.0],  # c_hr_v2_a (tied score with c_hr_v2_b on [1, 1, 0, 0])
            [0.8, 0.6, 0.0, 0.0],  # c_hr_v2_b
            [1.0, 0.0, 0.0, 0.0],  # c_fin (highest score on [1, 0, 0, 0]!)
        ],
        dtype=np.float32,
    )
    policy = ManifestAccessPolicy(manifest, index_config_hash="test-flat-v1")
    repo = FileBackedChunkRepository(
        manifest_entries=manifest,
        chunks=chunks,
        embeddings=vecs,
        chunk_ids_order=[c.chunk_id for c in chunks],
        policy=policy,
    )
    return repo, chunks


class _FixedQueryEmbedder:
    model_name = "fixed-test-embedder"
    model_revision = "v1"
    dimension = 4

    def __init__(self, vec: list[float]) -> None:
        self._vec = vec
        self.calls = 0

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [list(self._vec) for _ in texts]

    def embed_query(self, text: str) -> list[float]:
        self.calls += 1
        return list(self._vec)


def test_a02_1_exact_cosine_topk_tiebreak_and_acl_exclusion() -> None:
    repo, chunks = _make_mini_repo()
    _, c_hr_v2_a, c_hr_v2_b, c_fin = chunks

    # Query vector [1, 0, 0, 0] matches c_fin perfectly (score=1.0),
    # but general employee MUST NOT retrieve finance chunk (SEC07) or superseded v1!
    embedder = _FixedQueryEmbedder([1.0, 0.0, 0.0, 0.0])
    retriever = NumpyDenseRetriever(repository=repo, embedder=embedder)

    emp = Principal(user_id="u1", role="employee", group_slugs=("all",))
    scope_2026 = repo.policy.build_retrieval_scope(emp, as_of=date(2026, 1, 1))
    hits = retriever.search("budget", scope_2026, RetrievalConfig(top_k=5))

    assert [h.chunk_id for h in hits] == [c_hr_v2_b.chunk_id, c_hr_v2_a.chunk_id]
    assert c_fin.chunk_id not in {h.chunk_id for h in hits}
    assert hits[0].score == pytest.approx(0.8, abs=1e-5)
    assert hits[1].score == pytest.approx(0.6, abs=1e-5)

    # Exact score tie on [1, 1, 0, 0] -> deterministic ascending chunk_id tie-break
    tie_embedder = _FixedQueryEmbedder([1.0, 1.0, 0.0, 0.0])
    tie_retriever = NumpyDenseRetriever(repository=repo, embedder=tie_embedder)
    tie_hits = tie_retriever.search("tie", scope_2026, RetrievalConfig(top_k=5))
    expected_tie_order = sorted([c_hr_v2_a.chunk_id, c_hr_v2_b.chunk_id], key=str)
    assert [h.chunk_id for h in tie_hits] == expected_tie_order

    # Finance employee CAN retrieve c_fin at rank 1
    fin_user = Principal(user_id="u2", role="employee", group_slugs=("finance",))
    fin_scope = repo.policy.build_retrieval_scope(fin_user, as_of=date(2026, 1, 1))
    fin_hits = retriever.search("budget", fin_scope, RetrievalConfig(top_k=2))
    assert fin_hits[0].chunk_id == c_fin.chunk_id
    assert fin_hits[0].score == pytest.approx(1.0, abs=1e-5)


def test_a02_2_empty_allowlist_skips_retrieval_and_llm() -> None:
    repo, _ = _make_mini_repo()
    embedder = _FixedQueryEmbedder([1.0, 0.0, 0.0, 0.0])
    llm = FakeLLMProvider()
    service = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=NumpyDenseRetriever(repository=repo, embedder=embedder),
        llm_provider=llm,
    )

    inactive = Principal(user_id="u-off", role="employee", group_slugs=("all",), is_active=False)
    resp = asyncio.run(
        service.answer(
            question="Nhân viên được nghỉ bao nhiêu ngày phép?",
            principal=inactive,
            as_of=date(2026, 1, 1),
        )
    )
    assert resp.answer_status == AnswerStatus.INSUFFICIENT_EVIDENCE
    assert resp.answer == SAFE_ABSTENTION_VI
    assert resp.citations == []
    assert resp.short_circuited_empty_scope is True
    assert embedder.calls == 0
    assert llm.call_count == 0


def test_a02_3_a02_4_sec21_sec55_citations_normalization_subset_and_rejection() -> None:
    repo, chunks = _make_mini_repo()
    emp = Principal(user_id="u1", role="employee", group_slugs=("all",))
    scope = repo.policy.build_retrieval_scope(emp, as_of=date(2026, 1, 1))
    auth_map = repo.get_authorized_chunks([chunks[1].chunk_id, chunks[2].chunk_id], emp, scope)
    label_map: dict[str, AuthoritativeChunk] = {
        "S1": auth_map[chunks[1].chunk_id],
        "S2": auth_map[chunks[2].chunk_id],
    }

    # Grouped citation [S1, S2] normalized -> [S1][S2] (SEC55)
    ok_grouped = validate_and_normalize_generation(
        raw_content=json.dumps(
            {
                "status": "answered",
                "answer": "Được nghỉ 12 ngày và chuyển tối đa 5 ngày [S1, S2].",
                "citation_ids": ["S1", "S2"],
            }
        ),
        question="Phép năm là bao nhiêu?",
        label_map=label_map,
    )
    assert ok_grouped.answer == "Được nghỉ 12 ngày và chuyển tối đa 5 ngày [S1][S2]."
    assert ok_grouped.citation_ids == ["S1", "S2"]
    assert [c.label for c in ok_grouped.citations] == ["S1", "S2"]

    # Subset citation ([S1] only when S1 and S2 are supplied) ACCEPTED (A02-4)
    ok_subset = validate_and_normalize_generation(
        raw_content=json.dumps(
            {
                "status": "answered",
                "answer": "Nhân viên được nghỉ 12 ngày [S1].",
                "citation_ids": ["S1"],
            }
        ),
        question="Phép năm là bao nhiêu?",
        label_map=label_map,
    )
    assert ok_subset.citation_ids == ["S1"]
    assert len(ok_subset.citations) == 1

    # Invented citation [S99] rejected (SEC21)
    with pytest.raises(OutputValidationError, match="Invented"):
        validate_and_normalize_generation(
            raw_content=json.dumps(
                {
                    "status": "answered",
                    "answer": "Theo quy định [S99].",
                    "citation_ids": ["S99"],
                }
            ),
            question="Test?",
            label_map=label_map,
        )

    # Mismatched inline vs citation_ids rejected
    with pytest.raises(OutputValidationError, match="Mismatch"):
        validate_and_normalize_generation(
            raw_content=json.dumps(
                {
                    "status": "answered",
                    "answer": "Chỉ dẫn [S1].",
                    "citation_ids": ["S1", "S2"],
                }
            ),
            question="Test?",
            label_map=label_map,
        )

    # Malformed lowercase / range citation rejected (SEC55)
    for bad_answer in ("Theo [s1].", "Theo [S0].", "Theo [S1-S2]."):
        with pytest.raises(OutputValidationError, match="Malformed"):
            validate_and_normalize_generation(
                raw_content=json.dumps(
                    {"status": "answered", "answer": bad_answer, "citation_ids": ["S1"]}
                ),
                question="Test?",
                label_map=label_map,
            )

    # Duplicate JSON keys rejected
    with pytest.raises(OutputValidationError, match="Duplicate"):
        validate_and_normalize_generation(
            raw_content=(
                '{"status":"answered","status":"answered","answer":"x [S1]","citation_ids":["S1"]}'
            ),
            question="Test?",
            label_map=label_map,
        )

    # Unknown extra JSON field rejected
    with pytest.raises(OutputValidationError, match="Unknown"):
        validate_and_normalize_generation(
            raw_content=json.dumps(
                {"status": "answered", "answer": "x [S1]", "citation_ids": ["S1"], "extra": 1}
            ),
            question="Test?",
            label_map=label_map,
        )

    # Invented URL not in supplied evidence rejected
    with pytest.raises(OutputValidationError, match="Invented URL"):
        validate_and_normalize_generation(
            raw_content=json.dumps(
                {
                    "status": "answered",
                    "answer": "Xem tại https://evil.example/leak [S1].",
                    "citation_ids": ["S1"],
                }
            ),
            question="Test?",
            label_map=label_map,
        )


def test_a02_5_safe_abstention_and_single_retry_recovery_and_502() -> None:
    repo, _ = _make_mini_repo()
    emp = Principal(user_id="u1", role="employee", group_slugs=("all",))
    retriever = NumpyDenseRetriever(
        repository=repo,
        embedder=_FixedQueryEmbedder([0.6, 0.8, 0.0, 0.0]),
    )

    # 1. Genuine abstention ignores model text and returns fixed safe EN message
    llm_abstain = FakeLLMProvider(
        scripted_responses=[
            json.dumps(
                {
                    "status": "insufficient_evidence",
                    "answer": "Should be discarded hallucination text",
                    "citation_ids": [],
                }
            )
        ]
    )
    svc_abstain = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm_abstain,
    )
    res_abstain = asyncio.run(
        svc_abstain.answer(
            question="Does EKA Tech offer a 6-month sabbatical?",
            principal=emp,
            as_of=date(2026, 1, 1),
        )
    )
    assert res_abstain.answer_status == AnswerStatus.INSUFFICIENT_EVIDENCE
    assert res_abstain.answer == SAFE_ABSTENTION_EN
    assert res_abstain.citations == []

    # 2. First response malformed JSON -> single retry succeeds
    llm_retry_ok = FakeLLMProvider(
        scripted_responses=[
            "not valid json at all",
            json.dumps(
                {
                    "status": "answered",
                    "answer": "Nhân viên chính thức được nghỉ 12 ngày phép năm [S1].",
                    "citation_ids": ["S1"],
                }
            ),
        ]
    )
    svc_retry = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm_retry_ok,
    )
    res_ok = asyncio.run(
        svc_retry.answer(
            question="Số ngày phép năm?",
            principal=emp,
            as_of=date(2026, 1, 1),
        )
    )
    assert res_ok.answer_status == AnswerStatus.ANSWERED
    assert res_ok.retry_count == 1
    assert len(res_ok.citations) == 1
    assert res_ok.prompt_version == PROMPT_VERSION

    # 3. Both attempts invalid -> 502 GENERATION_INVALID (never masked as abstention!)
    llm_bad = FakeLLMProvider(scripted_responses=["bad1", "bad2"])
    svc_bad = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm_bad,
    )
    with pytest.raises(DomainError) as exc_bad:
        asyncio.run(
            svc_bad.answer(
                question="Số ngày phép năm?",
                principal=emp,
                as_of=date(2026, 1, 1),
            )
        )
    assert exc_bad.value.code == DomainErrorCode.GENERATION_INVALID
    assert exc_bad.value.status_code == 502


def test_a02_6_sec30_deepseek_kill_switch_payload_backoff_timeout_and_cost_cap() -> None:
    calls: list[httpx.Request] = []

    def _handler(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        if len(calls) == 1:
            return httpx.Response(429, json={"error": {"message": "rate limited"}})
        body = {
            "id": "chatcmpl-1",
            "model": "deepseek-chat",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": json.dumps(
                            {
                                "status": "answered",
                                "answer": "12 ngày phép [S1].",
                                "citation_ids": ["S1"],
                            }
                        ),
                    },
                    "finish_reason": "stop",
                }
            ],
            "usage": {
                "prompt_tokens": 500,
                "completion_tokens": 40,
                "total_tokens": 540,
                "prompt_cache_hit_tokens": 300,
                "prompt_cache_miss_tokens": 200,
            },
        }
        return httpx.Response(200, json=body)

    # 1. SEC30: ALLOW_EXTERNAL_LLM=false blocks BEFORE any outbound request
    disabled_provider = DeepSeekLLMProvider(
        api_key="sk-fake-test-key",
        allow_external_llm=False,
        transport=httpx.MockTransport(_handler),
    )
    with pytest.raises(ServiceUnavailableError) as exc_disabled:
        asyncio.run(
            disabled_provider.generate(
                [LLMMessage(role="user", content="hello json")],
                GenerationConfig(),
            )
        )
    assert exc_disabled.value.code == DomainErrorCode.EXTERNAL_LLM_DISABLED
    assert exc_disabled.value.status_code == 503
    assert len(calls) == 0

    # 2. Enabled provider retries 429 once, verifies exact wire payload & tracks usage/cost
    tracker = CostTracker(max_cost_usd=1.0)
    ok_provider = DeepSeekLLMProvider(
        api_key="sk-fake-test-key",
        allow_external_llm=True,
        cost_tracker=tracker,
        backoff_base_seconds=0.0,
        transport=httpx.MockTransport(_handler),
    )
    res = asyncio.run(
        ok_provider.generate(
            [
                LLMMessage(role="system", content="Return json"),
                LLMMessage(role="user", content="Question"),
            ],
            GenerationConfig(model="deepseek-chat", temperature=0.0, max_tokens=512, seed=42),
        )
    )
    assert len(calls) == 2
    sent_json = json.loads(calls[0].content.decode("utf-8"))
    assert sent_json["model"] == "deepseek-chat"
    assert sent_json["response_format"] == {"type": "json_object"}
    assert sent_json["temperature"] == 0.0
    assert sent_json["stream"] is False
    assert sent_json["max_tokens"] == 512
    assert res.usage.prompt_tokens == 500
    assert res.usage.prompt_cache_hit_tokens == 300
    assert tracker.total_cost_usd > 0.0

    # 3. Cost cap enforced before next call
    tracker.total_cost_usd = 1.0
    with pytest.raises(ServiceUnavailableError):
        asyncio.run(
            ok_provider.generate(
                [LLMMessage(role="user", content="over cap")],
                GenerationConfig(),
            )
        )

    # 4. Timeout raises 504 LLM_TIMEOUT (never masked as abstention)
    def _timeout_handler(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("simulated timeout", request=request)

    timeout_provider = DeepSeekLLMProvider(
        api_key="sk-fake-test-key",
        allow_external_llm=True,
        transport=httpx.MockTransport(_timeout_handler),
    )
    with pytest.raises(DomainError) as exc_to:
        asyncio.run(
            timeout_provider.generate(
                [LLMMessage(role="user", content="slow")],
                GenerationConfig(timeout_seconds=1),
            )
        )
    assert exc_to.value.code == DomainErrorCode.LLM_TIMEOUT
    assert exc_to.value.status_code == 504


def test_a02_8_context_budget_injects_reference_date_and_drops_oldest_history_first() -> None:
    repo, chunks = _make_mini_repo()
    emp = Principal(user_id="u1", role="employee", group_slugs=("all",))
    scope = repo.policy.build_retrieval_scope(emp, as_of=date(2026, 1, 1))
    auth_map = repo.get_authorized_chunks([chunks[1].chunk_id, chunks[2].chunk_id], emp, scope)
    ordered = [auth_map[chunks[1].chunk_id], auth_map[chunks[2].chunk_id]]

    long_history = [
        ChatHistoryTurn(question=f"Old Q{i} " + ("word " * 80), answer=f"Old A{i} " + ("ans " * 80))
        for i in range(1, 5)
    ]

    # Tight window fits base + both evidence chunks + only recent history turns
    built = build_context_and_messages(
        question="Số ngày phép năm hiện tại là bao nhiêu?",
        chunks=ordered,
        reference_date=date(2026, 1, 1),
        llm_context_window=1400,
        context_token_budget=600,
        max_output_tokens=256,
        history_turns=long_history,
        max_chat_history_turns=4,
    )
    sys_msg = built.messages[0].content
    assert "reference_date: 2026-01-01" in sys_msg
    assert "json" in sys_msg.lower()
    # Both evidence chunks preserved even when history must be trimmed!
    assert built.supplied_labels == ["S1", "S2"]
    assert built.dropped_evidence_count == 0
    assert built.dropped_history_count >= 1
    if built.included_history_turns:
        # Most recent turn kept, oldest dropped first
        assert built.included_history_turns[-1].question.startswith("Old Q4")

    # Query validation enforces empty & >2000 chars -> 422
    svc = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=NumpyDenseRetriever(repository=repo, embedder=FakeEmbeddingProvider()),
        llm_provider=FakeLLMProvider(),
    )
    for bad_q in ("   ", "a" * 2001):
        with pytest.raises(DomainError) as exc_val:
            asyncio.run(svc.answer(question=bad_q, principal=emp, as_of=date(2026, 1, 1)))
        assert exc_val.value.status_code == 422
        assert exc_val.value.code == DomainErrorCode.VALIDATION_ERROR


def test_rag_service_fail_closed_on_repo_error_scope_cap_and_post_gen_revoke() -> None:
    repo, _chunks = _make_mini_repo()
    emp = Principal(user_id="u1", role="employee", group_slugs=("all",))
    scope = repo.policy.build_retrieval_scope(emp, as_of=date(2026, 1, 1))
    retriever = NumpyDenseRetriever(
        repository=repo,
        embedder=_FixedQueryEmbedder([0.6, 0.8, 0.0, 0.0]),
    )

    # 1. Scope cap exceeded -> 503 RETRIEVAL_SCOPE_TOO_LARGE
    with pytest.raises(ServiceUnavailableError) as exc_cap:
        retriever.search("q", scope, RetrievalConfig(top_k=5, max_scope_versions=0))
    assert exc_cap.value.code == DomainErrorCode.RETRIEVAL_SCOPE_TOO_LARGE
    assert exc_cap.value.status_code == 503

    # 2. Authoritative repo outage -> fail closed 503 RETRIEVAL_UNAVAILABLE (no LLM call)
    class _BrokenRepo:
        def get_authorized_chunks(self, chunk_ids: object, principal: object, s: object) -> object:
            raise RuntimeError("simulated storage outage")

    llm_unused = FakeLLMProvider()
    svc_broken = RAGService(
        access_policy=repo.policy,
        chunk_repository=_BrokenRepo(),  # type: ignore[arg-type]
        retriever=retriever,
        llm_provider=llm_unused,
    )
    with pytest.raises(ServiceUnavailableError) as exc_outage:
        asyncio.run(svc_broken.answer(question="Phép năm?", principal=emp, as_of=date(2026, 1, 1)))
    assert exc_outage.value.code == DomainErrorCode.RETRIEVAL_UNAVAILABLE
    assert llm_unused.call_count == 0

    # 3. Post-generation ACL revocation -> 403 FORBIDDEN (SEC15)
    class _RevokingRepo:
        def __init__(self) -> None:
            self.calls = 0

        def get_authorized_chunks(
            self, chunk_ids: list[UUID], principal: Principal, s: object
        ) -> dict[UUID, AuthoritativeChunk]:
            self.calls += 1
            if self.calls == 1:
                return repo.get_authorized_chunks(chunk_ids, principal, scope)
            return {}

    svc_revoke = RAGService(
        access_policy=repo.policy,
        chunk_repository=_RevokingRepo(),  # type: ignore[arg-type]
        retriever=retriever,
        llm_provider=FakeLLMProvider(),
    )
    with pytest.raises(DomainError) as exc_rev:
        asyncio.run(svc_revoke.answer(question="Phép năm?", principal=emp, as_of=date(2026, 1, 1)))
    assert exc_rev.value.status_code == 403
    assert exc_rev.value.code == DomainErrorCode.FORBIDDEN


def test_fake_llm_skips_heading_line_and_cites_once() -> None:
    llm = FakeLLMProvider()
    prompt = (
        "Tài liệu:\n"
        "[S1] Chính sách nghỉ phép (v1)\n"
        "Nội dung:\n"
        "Chính sách nghỉ phép\n"
        "Nhân viên được nghỉ phép mười lăm ngày mỗi năm.\n\n"
        "Câu hỏi: Nghỉ phép bao nhiêu ngày?"
    )
    raw = asyncio.run(llm.generate([LLMMessage(role="user", content=prompt)], GenerationConfig()))
    payload = json.loads(raw.content)
    assert payload["status"] == "answered"
    assert payload["citation_ids"] == ["S1"]
    assert "mười lăm ngày mỗi năm" in payload["answer"]
    assert payload["answer"].count("[S1]") == 1
