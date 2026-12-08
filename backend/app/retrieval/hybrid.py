"""Milvus-backed R0-R5 retriever (P3.03, P3.04, §8.2 steps 3-6)."""

from __future__ import annotations

from dataclasses import dataclass, field

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.domain.rag import RetrievalConfig, RetrievalScope, SearchHit
from app.providers.embedding import EmbeddingProvider
from app.providers.reranker import Reranker
from app.retrieval.fusion import rrf_fuse
from app.retrieval.milvus_store import MilvusStore
from app.retrieval.repository import ChunkRepository

VALID_MODES = ("R0", "R1", "R2", "R3", "R4", "R5")


@dataclass
class CallCounters:
    """Provider calls and candidates scored by the reranker (A03-12)."""

    embed_calls: int = 0
    rerank_calls: int = 0
    reranked_candidates: int = 0
    milvus_dense_calls: int = 0
    milvus_bm25_calls: int = 0
    history: list[str] = field(default_factory=list)


class MilvusRetriever:
    """Dense, BM25, and RRF retrieval with optional cross-encoder reranking."""

    def __init__(
        self,
        *,
        store: MilvusStore,
        repository: ChunkRepository,
        embedder: EmbeddingProvider | None = None,
        reranker: Reranker | None = None,
    ) -> None:
        self._store = store
        self._repo = repository
        self._embedder = embedder
        self._reranker = reranker
        self.counters = CallCounters()

    def search(self, query: str, scope: RetrievalScope, config: RetrievalConfig) -> list[SearchHit]:
        mode = config.mode
        if mode not in VALID_MODES:
            raise ValueError(f"Unknown retrieval mode {mode!r}")
        if scope.is_empty:
            return []
        if len(scope.allowed_version_ids) > config.max_scope_versions:
            raise ServiceUnavailableError(
                "Phạm vi tìm kiếm vượt quá giới hạn cho phép.",
                code=DomainErrorCode.RETRIEVAL_SCOPE_TOO_LARGE,
            )
        gens = sorted(scope.allowed_generation_ids, key=str)
        self.counters.history.append(mode)

        dense: list[SearchHit] = []
        sparse: list[SearchHit] = []
        if mode in ("R0", "R2", "R3", "R4"):
            if self._embedder is None:
                raise RuntimeError("Embedder required for dense branch.")
            self.counters.embed_calls += 1
            qvec = self._embedder.embed_query(query)
            self.counters.milvus_dense_calls += 1
            dense = self._store.search_dense(qvec, gens, config.dense_top_k)
        if mode in ("R1", "R2", "R3", "R5"):
            self.counters.milvus_bm25_calls += 1
            sparse = self._store.search_bm25(query, gens, config.sparse_top_k)

        if mode == "R0":
            return dense
        if mode == "R1":
            return sparse
        if mode == "R4":
            return self._rerank(query, dense[: config.fusion_top_k], scope, config)
        if mode == "R5":
            return self._rerank(query, sparse[: config.fusion_top_k], scope, config)
        fused = rrf_fuse([dense, sparse], rrf_k=config.rrf_k, top_k=config.fusion_top_k)
        if mode == "R2":
            return fused
        return self._rerank(query, fused, scope, config)

    def _rerank(
        self,
        query: str,
        candidates: list[SearchHit],
        scope: RetrievalScope,
        config: RetrievalConfig,
    ) -> list[SearchHit]:
        if not candidates:
            return []
        if self._reranker is None or config.principal is None:
            raise ServiceUnavailableError(
                "Thiếu bộ xếp hạng lại hoặc ngữ cảnh xác thực.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            )
        # Never rerank unverified text: reload from authoritative repo with ACL recheck (§8.2.5).
        verified = self._repo.get_authorized_chunks(
            [h.chunk_id for h in candidates], config.principal, scope
        )
        kept = [h for h in candidates if h.chunk_id in verified]
        if not kept:
            return []
        self.counters.rerank_calls += 1
        scores = self._reranker.score(query, [verified[h.chunk_id] for h in kept])
        self.counters.reranked_candidates += len(kept)
        order = sorted(
            range(len(kept)),
            key=lambda i: (-scores[i], kept[i].rank, str(kept[i].chunk_id)),
        )
        return [
            kept[i].model_copy(update={"rank": new_rank, "score": scores[i], "channel": "rerank"})
            for new_rank, i in enumerate(order, start=1)
        ]
