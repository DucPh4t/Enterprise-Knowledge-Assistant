#!/usr/bin/env python3
"""Phase 2 DEV-ONLY Naive Dense RAG baseline evaluation (P2.05, A02-7). NEVER runs on test."""

from __future__ import annotations

import asyncio
import json
import math
import sys
from datetime import date
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.domain.rag import Principal, RetrievalConfig  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.llm import FakeLLMProvider  # noqa: E402
from app.retrieval.dense import NumpyDenseRetriever  # noqa: E402
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402
from app.services.rag import RAGService  # noqa: E402

DEV_QUESTIONS_PATH = REPO_ROOT / "data" / "benchmark" / "dev" / "questions.jsonl"
DEV_MAPPING_PATH = REPO_ROOT / "data" / "benchmark" / "dev" / "gold_mapping.jsonl"
PRINCIPALS_PATH = REPO_ROOT / "data" / "benchmark" / "principals.json"
MANIFEST_PATH = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
INDEX_DIR = REPO_ROOT / ".local" / "ingest_bge_full"
OUTPUT_PATH = REPO_ROOT / ".local" / "phase2_dev_baseline.json"


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def _ndcg_at_k(ranked_ids: list[str], relevant_set: set[str], k: int) -> float:
    if not relevant_set:
        return 0.0
    dcg = 0.0
    for idx, cid in enumerate(ranked_ids[:k], start=1):
        if cid in relevant_set:
            dcg += 1.0 / math.log2(idx + 1)
    ideal_hits = min(len(relevant_set), k)
    idcg = sum(1.0 / math.log2(i + 1) for i in range(1, ideal_hits + 1))
    return dcg / idcg if idcg > 0 else 0.0


def _compute_ranking_metrics(
    ranked_ids: list[str],
    relevant_set: set[str],
    ks: tuple[int, ...] = (1, 3, 5),
) -> dict[str, float]:
    out: dict[str, float] = {}
    for k in ks:
        top_k = ranked_ids[:k]
        hits = [cid for cid in top_k if cid in relevant_set]
        out[f"hit@{k}"] = 1.0 if hits else 0.0
        out[f"recall@{k}"] = len(set(hits)) / len(relevant_set) if relevant_set else 0.0
        first_rank = next((i for i, cid in enumerate(top_k, start=1) if cid in relevant_set), 0)
        out[f"mrr@{k}"] = 1.0 / first_rank if first_rank else 0.0
        out[f"ndcg@{k}"] = _ndcg_at_k(ranked_ids, relevant_set, k)
    return out


async def _run_dev_baseline() -> int:
    dev_rows = _load_jsonl(DEV_QUESTIONS_PATH)
    assert all(r.get("split") == "dev" for r in dev_rows), "Refusing to run on non-dev split!"

    mapping_by_q = {str(m["question_id"]): m for m in _load_jsonl(DEV_MAPPING_PATH)}
    principals = json.loads(PRINCIPALS_PATH.read_text(encoding="utf-8"))

    repo = FileBackedChunkRepository.from_ingest_dir(
        manifest_path=MANIFEST_PATH,
        index_dir=INDEX_DIR,
    )
    embedder = BgeM3EmbeddingProvider(
        model_name="BAAI/bge-m3",
        device="cpu",
        dtype="float32",
        batch_size=8,
    )
    retriever = NumpyDenseRetriever(repository=repo, embedder=embedder)
    llm = FakeLLMProvider()
    service = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm,
    )

    chunk_scores: list[dict[str, float]] = []
    source_scores: list[dict[str, float]] = []
    ev_cov_5: list[float] = []
    all_ev_5: list[float] = []
    unauthorized_leaks = 0
    mechanical_valid_answers = 0
    total_answered_fake = 0
    abstain_diag_count = 0

    for row in dev_rows:
        qid = str(row["id"])
        p_cfg = principals[str(row["principal_fixture"])]
        principal = Principal(
            user_id=p_cfg["user_id"],
            role=p_cfg["role"],
            group_slugs=tuple(p_cfg["group_slugs"]),
        )
        as_of = date.fromisoformat(str(row.get("evaluation_as_of", "2026-01-01")))
        scope = repo.policy.build_retrieval_scope(principal, as_of=as_of)

        resp = await service.answer(
            question=str(row["question"]),
            principal=principal,
            as_of=as_of,
            retrieval_config=RetrievalConfig(top_k=30, context_top_k=5, mode="R0"),
        )

        # Verify 0 unauthorized chunks ever enter hits or citations
        for hit in resp.retrieved_hits:
            if hit.version_id not in scope.allowed_version_ids:
                unauthorized_leaks += 1
        for cit in resp.citations:
            if cit.version_id not in scope.allowed_version_ids:
                unauthorized_leaks += 1

        if resp.answer_status.value == "answered":
            total_answered_fake += 1
            if resp.citations:
                mechanical_valid_answers += 1

        if not row.get("answerable"):
            abstain_diag_count += 1
            continue

        gold_map = mapping_by_q[qid]
        rel_chunks = set(gold_map["all_relevant_chunk_ids"])
        rel_versions = {str(u["version_id"]) for u in gold_map["evidence_units"]}

        ranked_chunks = [str(h.chunk_id) for h in resp.retrieved_hits]
        # Source-level deduplicated ranking in retrieved order (§12.2)
        ranked_versions: list[str] = []
        seen_v: set[str] = set()
        for h in resp.retrieved_hits:
            vid = str(h.version_id)
            if vid not in seen_v:
                seen_v.add(vid)
                ranked_versions.append(vid)

        chunk_scores.append(_compute_ranking_metrics(ranked_chunks, rel_chunks))
        source_scores.append(_compute_ranking_metrics(ranked_versions, rel_versions))

        top5_set = set(ranked_chunks[:5])
        units = gold_map["evidence_units"]
        covered = sum(
            1
            for u in units
            if any(
                bool(s) and set(s).issubset(top5_set)
                for s in (
                    u.get("sufficient_chunk_sets")
                    or ([u["chunk_ids"]] if u.get("chunk_ids") else [])
                )
            )
        )
        ev_cov_5.append(covered / len(units) if units else 0.0)
        all_ev_5.append(1.0 if covered == len(units) else 0.0)

    def _avg(rows_list: list[dict[str, float]]) -> dict[str, float]:
        if not rows_list:
            return {}
        keys = rows_list[0].keys()
        return {k: round(sum(r[k] for r in rows_list) / len(rows_list), 4) for k in keys}

    summary = {
        "split": "dev",
        "mode": "R0_numpy_dense_flat",
        "embedding_model": embedder.model_name,
        "embedding_revision": embedder.model_revision,
        "llm_provider": llm.provider_name,
        "total_dev_queries": len(dev_rows),
        "positive_ranking_denominator": len(chunk_scores),
        "abstain_diagnostic_count": abstain_diag_count,
        "unauthorized_leaks": unauthorized_leaks,
        "chunk_level_metrics": _avg(chunk_scores),
        "source_level_metrics": _avg(source_scores),
        "evidence_coverage_at_5": round(sum(ev_cov_5) / len(ev_cov_5), 4) if ev_cov_5 else 0.0,
        "all_evidence_success_at_5": round(sum(all_ev_5) / len(all_ev_5), 4) if all_ev_5 else 0.0,
        "fake_llm_mechanical_citation_validity": (
            f"{mechanical_valid_answers}/{total_answered_fake}"
        ),
    }
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    assert unauthorized_leaks == 0
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(_run_dev_baseline()))
