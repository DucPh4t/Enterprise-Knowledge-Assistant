"""Python reference Reciprocal Rank Fusion (canonical for runtime and eval, §8.2.4)."""

from __future__ import annotations

from uuid import UUID

from app.domain.rag import SearchHit


def rrf_fuse(
    ranked_lists: list[list[SearchHit]],
    *,
    rrf_k: int = 60,
    top_k: int = 20,
) -> list[SearchHit]:
    """score(d) = sum(1 / (rrf_k + rank_i(d))), union by chunk_id, tie-break chunk_id asc."""
    scores: dict[UUID, float] = {}
    exemplar: dict[UUID, SearchHit] = {}
    for hits in ranked_lists:
        for rank, hit in enumerate(hits, start=1):  # 1-based rank in each branch
            scores[hit.chunk_id] = scores.get(hit.chunk_id, 0.0) + 1.0 / (rrf_k + rank)
            exemplar.setdefault(hit.chunk_id, hit)

    ordered = sorted(scores.items(), key=lambda kv: (-kv[1], str(kv[0])))[: max(top_k, 0)]
    fused: list[SearchHit] = []
    for new_rank, (cid, score) in enumerate(ordered, start=1):
        base = exemplar[cid]
        fused.append(base.model_copy(update={"rank": new_rank, "score": score, "channel": "rrf"}))
    return fused
