"""Exact NumPy cosine dense retriever with mandatory RetrievalScope enforcement (P2.01)."""

from __future__ import annotations

from typing import Protocol

import numpy as np

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.domain.rag import RetrievalConfig, RetrievalScope, SearchHit
from app.providers.embedding import EmbeddingProvider
from app.retrieval.repository import FileBackedChunkRepository, derive_cli_generation_id


class Retriever(Protocol):
    """Normative retriever interface (§8.1)."""

    def search(
        self,
        query: str,
        scope: RetrievalScope,
        config: RetrievalConfig,
    ) -> list[SearchHit]: ...


class NumpyDenseRetriever:
    """Exact cosine retriever over normalized NumPy vectors (R0 baseline, A02-1, A02-2)."""

    def __init__(
        self,
        *,
        repository: FileBackedChunkRepository,
        embedder: EmbeddingProvider,
    ) -> None:
        self._repo = repository
        self._embedder = embedder

    def search(
        self,
        query: str,
        scope: RetrievalScope,
        config: RetrievalConfig,
    ) -> list[SearchHit]:
        if scope.is_empty:
            return []

        if len(scope.allowed_version_ids) > config.max_scope_versions:
            raise ServiceUnavailableError(
                "Phạm vi tìm kiếm vượt quá giới hạn cho phép.",
                code=DomainErrorCode.RETRIEVAL_SCOPE_TOO_LARGE,
            )

        # Build exact allowlist mask over stored rows BEFORE scoring (§8.1, SEC07)
        allowed_indices = [
            idx
            for idx, ver_id in enumerate(self._repo.row_version_ids)
            if ver_id in scope.allowed_version_ids
        ]
        if not allowed_indices:
            return []

        query_vec = np.asarray(self._embedder.embed_query(query), dtype=np.float32)
        if query_vec.ndim != 1 or not np.isfinite(query_vec).all():
            raise ServiceUnavailableError(
                "Vector truy vấn không hợp lệ.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            )
        q_norm = float(np.linalg.norm(query_vec))
        if q_norm <= 0.0:
            raise ServiceUnavailableError(
                "Vector truy vấn có chuẩn bằng 0.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            )
        query_unit = query_vec / q_norm

        sub_matrix = self._repo.embeddings[allowed_indices]
        if sub_matrix.shape[1] != query_unit.shape[0]:
            raise ServiceUnavailableError(
                "Kích thước vector truy vấn không khớp với chỉ mục.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            )

        # Normalize rows defensively so dot product equals exact cosine similarity
        row_norms = np.linalg.norm(sub_matrix, axis=1, keepdims=True)
        row_norms = np.where(row_norms > 0.0, row_norms, 1.0)
        scores = (sub_matrix / row_norms) @ query_unit

        # Deterministic sort: descending score, ascending chunk_id string tie-break (§8.2.3)
        scored_rows: list[tuple[float, str, int]] = []
        for local_idx, raw_score in enumerate(scores.tolist()):
            global_idx = allowed_indices[local_idx]
            cid = self._repo.chunk_ids_order[global_idx]
            scored_rows.append((float(raw_score), str(cid), global_idx))

        scored_rows.sort(key=lambda item: (-item[0], item[1]))
        top_rows = scored_rows[: max(config.top_k, 0)]

        hits: list[SearchHit] = []
        for rank_idx, (score_val, _, global_idx) in enumerate(top_rows, start=1):
            cid = self._repo.chunk_ids_order[global_idx]
            ver_id = self._repo.row_version_ids[global_idx]
            gen_id = scope.version_to_generation.get(
                ver_id,
                derive_cli_generation_id(ver_id, self._repo.policy.index_config_hash),
            )
            hits.append(
                SearchHit(
                    vector_id=str(cid),
                    chunk_id=cid,
                    version_id=ver_id,
                    generation_id=gen_id,
                    rank=rank_idx,
                    score=score_val,
                    channel="dense",
                )
            )
        return hits
