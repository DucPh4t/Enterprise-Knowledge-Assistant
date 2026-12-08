"""Phase 3 offline tests for Python RRF, branch routing, and authorized reranking."""

from __future__ import annotations

from datetime import date
from uuid import UUID, uuid5

import pytest

from app.domain.rag import AuthoritativeChunk, Principal, RetrievalConfig, RetrievalScope, SearchHit
from app.ingestion.models import Locator
from app.providers.reranker import FakeReranker
from app.retrieval.fusion import rrf_fuse
from app.retrieval.hybrid import MilvusRetriever

NS = UUID("7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01")
VER = uuid5(NS, "ver")
GEN = uuid5(NS, "gen")


def _hit(name: str, rank: int, channel: str = "dense") -> SearchHit:
    cid = uuid5(NS, name)
    return SearchHit(
        vector_id=str(cid),
        chunk_id=cid,
        version_id=VER,
        generation_id=GEN,
        rank=rank,
        score=1.0 / rank,
        channel=channel,
    )


def test_a03_3_rrf_formula_union_and_tiebreak() -> None:
    dense = [_hit("a", 1), _hit("b", 2), _hit("c", 3)]
    sparse = [_hit("b", 1, "bm25"), _hit("d", 2, "bm25"), _hit("a", 3, "bm25")]
    fused = rrf_fuse([dense, sparse], rrf_k=60, top_k=20)
    by_id = {h.chunk_id: h for h in fused}

    expected_b = 1 / (60 + 2) + 1 / (60 + 1)
    expected_a = 1 / (60 + 1) + 1 / (60 + 3)
    assert by_id[uuid5(NS, "b")].score == pytest.approx(expected_b)
    assert by_id[uuid5(NS, "a")].score == pytest.approx(expected_a)
    assert [h.rank for h in fused] == [1, 2, 3, 4]
    assert fused[0].chunk_id == uuid5(NS, "b")  # b > a
    assert len({h.chunk_id for h in fused}) == 4  # union by chunk_id

    # c (dense rank 3 only) and d (sparse rank 2 only): d scores higher
    assert fused[2].chunk_id == uuid5(NS, "d")
    assert fused[3].chunk_id == uuid5(NS, "c")

    # exact tie -> ascending chunk_id
    t = rrf_fuse([[_hit("x", 1)], [_hit("y", 1, "bm25")]], top_k=5)
    assert [h.chunk_id for h in t] == sorted([uuid5(NS, "x"), uuid5(NS, "y")], key=str)

    assert len(rrf_fuse([dense, sparse], top_k=2)) == 2


class _FakeStore:
    def __init__(self) -> None:
        self.dense_calls: list[list[UUID]] = []
        self.bm25_calls: list[list[UUID]] = []

    def search_dense(self, qvec: list[float], gens: list[UUID], k: int) -> list[SearchHit]:
        self.dense_calls.append(gens)
        return [_hit("a", 1), _hit("b", 2), _hit("d", 3)][:k]

    def search_bm25(self, q: str, gens: list[UUID], k: int) -> list[SearchHit]:
        self.bm25_calls.append(gens)
        return [_hit("b", 1, "bm25"), _hit("c", 2, "bm25"), _hit("d", 3, "bm25")][:k]


class _Embedder:
    model_name = "e"
    model_revision = "1"
    dimension = 1024

    def __init__(self) -> None:
        self.calls = 0

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [[0.0] * 1024 for _ in texts]

    def embed_query(self, text: str) -> list[float]:
        self.calls += 1
        return [0.0] * 1024


def _scope() -> RetrievalScope:
    return RetrievalScope(allowed_version_ids=frozenset({VER}), version_to_generation={VER: GEN})


def test_a03_12_per_mode_provider_call_counts() -> None:
    store, emb, rer = _FakeStore(), _Embedder(), FakeReranker()

    class _Repo:
        def get_authorized_chunks(self, ids: list[UUID], p: Principal, s: RetrievalScope) -> dict:
            return {}

    r = MilvusRetriever(store=store, repository=_Repo(), embedder=emb, reranker=rer)  # type: ignore[arg-type]
    scope = _scope()

    r.search("q", scope, RetrievalConfig(mode="R1"))
    assert emb.calls == 0 and len(store.dense_calls) == 0 and len(store.bm25_calls) == 1

    r.search("q", scope, RetrievalConfig(mode="R0"))
    assert emb.calls == 1 and len(store.dense_calls) == 1 and len(store.bm25_calls) == 1

    r.search("q", scope, RetrievalConfig(mode="R2"))
    assert emb.calls == 2 and len(store.dense_calls) == 2 and len(store.bm25_calls) == 2
    assert rer.call_count == 0  # R0-R2 never rerank

    assert r.search("q", RetrievalScope(allowed_version_ids=frozenset()), RetrievalConfig()) == []
    assert emb.calls == 2  # empty scope short-circuit

    with pytest.raises(ValueError):
        r.search("q", scope, RetrievalConfig(mode="R9"))
    assert r.counters.rerank_calls == 0


@pytest.mark.parametrize(
    ("mode", "dense_calls", "bm25_calls", "branch_ids", "authorized_id"),
    [
        ("R3", 1, 1, {"a", "c", "d", "b"}, "d"),
        ("R4", 1, 0, {"a", "b"}, "a"),
        ("R5", 0, 1, {"b", "c"}, "c"),
    ],
)
def test_rerank_mode_uses_only_authorized_candidates_within_budget(
    mode: str,
    dense_calls: int,
    bm25_calls: int,
    branch_ids: set[str],
    authorized_id: str,
) -> None:
    store, emb = _FakeStore(), _Embedder()
    scope = _scope()
    principal = Principal(user_id="employee", role="employee", group_slugs=("all",))
    authorized_chunk = AuthoritativeChunk(
        chunk_id=uuid5(NS, authorized_id),
        document_id=uuid5(NS, "doc"),
        version_id=VER,
        generation_id=GEN,
        fixture_id="SYNTHETIC-001",
        title="Synthetic policy",
        version_number=1,
        effective_from=date(2026, 1, 1),
        language="en",
        group_slugs=["all"],
        ordinal=0,
        text="Example policy",
        text_hash="0" * 64,
        locator=Locator(page=1),
    )

    class _Repo:
        def get_authorized_chunks(
            self, chunk_ids: list[UUID], user: Principal, retrieval_scope: RetrievalScope
        ) -> dict[UUID, AuthoritativeChunk]:
            assert user == principal and retrieval_scope == scope
            assert len(chunk_ids) == 2
            assert set(chunk_ids) <= {uuid5(NS, name) for name in branch_ids}
            return (
                {authorized_chunk.chunk_id: authorized_chunk}
                if authorized_chunk.chunk_id in chunk_ids
                else {}
            )

    class _Reranker(FakeReranker):
        def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]:
            assert chunks == [authorized_chunk]
            return super().score(query, chunks)

    reranker = _Reranker()
    r = MilvusRetriever(store=store, repository=_Repo(), embedder=emb, reranker=reranker)  # type: ignore[arg-type]
    config = RetrievalConfig(mode=mode, fusion_top_k=2, principal=principal)
    assert r.search("policy", RetrievalScope(allowed_version_ids=frozenset()), config) == []
    assert r.counters.embed_calls == r.counters.rerank_calls == 0
    hits = r.search("policy", scope, config)
    assert [hit.chunk_id for hit in hits] == [authorized_chunk.chunk_id]
    assert store.dense_calls == [[GEN]] * dense_calls and emb.calls == dense_calls
    assert store.bm25_calls == [[GEN]] * bm25_calls
    assert reranker.call_count == 1
    assert r.counters.reranked_candidates == 1
