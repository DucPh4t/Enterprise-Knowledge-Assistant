#!/usr/bin/env python3
"""Phase 3 dev-only R0-R5 retrieval evaluation (P3.05, A03-2, A03-12).

Refuses any non-dev split. Loads the frozen Phase 1 index into isolated eval collections
(eka_eval_<corpus_hash>_<index_config_hash>) and compares all modes with FLAT.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import statistics
import sys
import time
from datetime import date
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.domain.rag import AuthoritativeChunk, Principal, RetrievalConfig  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.reranker import BgeRerankerProvider  # noqa: E402
from app.retrieval.hybrid import VALID_MODES, MilvusRetriever  # noqa: E402
from app.retrieval.milvus_store import (  # noqa: E402
    ANALYZER_ASCIIFOLDING,
    ANALYZER_STANDARD,
    MilvusConfig,
    MilvusStore,
    analyzer_hash,
    eval_collection_name,
)
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402

BENCH = REPO_ROOT / "data" / "benchmark"
MANIFEST = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
INDEX_DIR = REPO_ROOT / ".local" / "ingest_bge_full"
OUT = REPO_ROOT / ".local" / "phase3_dev_retrieval.json"
BASELINE_OUT = REPO_ROOT / ".local" / "phase3_dev_r0_r5_baseline.json"
CORPUS_LOCK = REPO_ROOT / "data" / "synthetic" / "corpus.lock.json"
KS = (1, 3, 5)

# Locked dev tuning grid (A03-12). Chunking/models/context/prompt are NEVER tuned.
GRID_TOPK = (20, 30, 50)
GRID_FUSION = (20, 30)
GRID_RRF_K = (30, 60)
GRID_ANALYZERS = {
    "standard+lowercase": ANALYZER_STANDARD,
    "standard+lowercase+asciifolding": ANALYZER_ASCIIFOLDING,
}


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def _ndcg(ranked: list[str], rel: set[str], k: int) -> float:
    dcg = sum(1.0 / math.log2(i + 1) for i, c in enumerate(ranked[:k], 1) if c in rel)
    ideal = sum(1.0 / math.log2(i + 1) for i in range(1, min(len(rel), k) + 1))
    return dcg / ideal if ideal else 0.0


def _metrics(ranked: list[str], rel: set[str]) -> dict[str, float]:
    out: dict[str, float] = {}
    for k in KS:
        top = ranked[:k]
        hit = [c for c in top if c in rel]
        out[f"hit@{k}"] = 1.0 if hit else 0.0
        out[f"recall@{k}"] = len(set(hit)) / len(rel) if rel else 0.0
        first = next((i for i, c in enumerate(top, 1) if c in rel), 0)
        out[f"mrr@{k}"] = 1.0 / first if first else 0.0
        out[f"ndcg@{k}"] = _ndcg(ranked, rel, k)
    return out


def _avg(rows: list[dict[str, float]]) -> dict[str, float]:
    return {k: round(sum(r[k] for r in rows) / len(rows), 4) for k in rows[0]} if rows else {}


class _CachedEmbedder:
    """Deterministic query-embedding cache (calls still counted by the retriever)."""

    def __init__(self, inner: BgeM3EmbeddingProvider) -> None:
        self._inner = inner
        self._cache: dict[str, list[float]] = {}
        self.model_name = inner.model_name
        self.model_revision = inner.model_revision
        self.dimension = inner.dimension

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._inner.embed_documents(texts)

    def embed_query(self, text: str) -> list[float]:
        if text not in self._cache:
            self._cache[text] = self._inner.embed_query(text)
        return self._cache[text]


class _CachedReranker:
    """Cross-encoder scores are config-independent -> cache by (query, chunk_id)."""

    def __init__(self, inner: BgeRerankerProvider) -> None:
        self._inner = inner
        self._cache: dict[tuple[str, str], float] = {}
        self.model_name = inner.model_name
        self.model_revision = inner.model_revision

    @property
    def truncation_count(self) -> int:
        return self._inner.truncation_count

    def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]:
        missing = [c for c in chunks if (query, str(c.chunk_id)) not in self._cache]
        if missing:
            for c, s in zip(missing, self._inner.score(query, missing), strict=True):
                self._cache[(query, str(c.chunk_id))] = s
        return [self._cache[(query, str(c.chunk_id))] for c in chunks]


def _build_store(
    repo: FileBackedChunkRepository,
    chunks: list[AuthoritativeChunk],
    vectors: Any,
    corpus_hash: str,
    analyzer_name: str,
    analyzer: dict[str, Any],
) -> MilvusStore:
    cfg_hash = f"{repo.policy.index_config_hash}{analyzer_hash(analyzer)}"
    name = eval_collection_name(corpus_hash, cfg_hash)
    store = MilvusStore(MilvusConfig(collection=name, analyzer_params=analyzer))
    created = store.ensure_collection()
    if created or store.count() != len(chunks):
        store.insert_chunks(chunks, vectors)
    store.load()
    assert store.count() == len(chunks), f"{analyzer_name}: exact count mismatch"
    return store


def _evaluate_mode(
    mode: str,
    retr: MilvusRetriever,
    repo: FileBackedChunkRepository,
    dev_rows: list[dict[str, Any]],
    gold: dict[str, dict[str, Any]],
    principals: dict[str, Any],
    cfg: dict[str, int],
) -> dict[str, Any]:
    before = (
        retr.counters.embed_calls,
        retr.counters.rerank_calls,
        retr.counters.reranked_candidates,
    )
    chunk_rows: list[dict[str, float]] = []
    src_rows: list[dict[str, float]] = []
    cov: list[float] = []
    all_ev: list[float] = []
    leaks = 0
    lat: list[float] = []
    for row in dev_rows:
        pc = principals[str(row["principal_fixture"])]
        principal = Principal(
            user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
        )
        as_of = date.fromisoformat(str(row["evaluation_as_of"]))
        scope = repo.policy.build_retrieval_scope(principal, as_of=as_of)
        rc = RetrievalConfig(
            mode=mode,
            dense_top_k=cfg["topk"],
            sparse_top_k=cfg["topk"],
            fusion_top_k=cfg["fusion"],
            rrf_k=cfg["rrf_k"],
            principal=principal,
        )
        t0 = time.perf_counter()
        hits = retr.search(str(row["question"]), scope, rc)
        lat.append((time.perf_counter() - t0) * 1000.0)
        leaks += sum(1 for h in hits if h.version_id not in scope.allowed_version_ids)
        if not row["answerable"]:
            continue
        g = gold[str(row["id"])]
        rel = set(g["all_relevant_chunk_ids"])
        rel_v = {str(u["version_id"]) for u in g["evidence_units"]} | {
            str(alt["version_id"])
            for u in g["evidence_units"]
            for alt in u.get("alternative_sources", [])
        }
        ranked = [str(h.chunk_id) for h in hits]
        ranked_v: list[str] = []
        for h in hits:
            if str(h.version_id) not in ranked_v:
                ranked_v.append(str(h.version_id))
        chunk_rows.append(_metrics(ranked, rel))
        source_rows_ref = src_rows
        source_rows_ref.append(_metrics(ranked_v, rel_v))
        top5 = set(ranked[:5])
        units = g["evidence_units"]
        covered = sum(
            1
            for u in units
            if any(set(s).issubset(top5) for s in u.get("sufficient_chunk_sets", [u["chunk_ids"]]))
        )
        cov.append(covered / len(units))
        all_ev.append(1.0 if covered == len(units) else 0.0)
    lat_sorted = sorted(lat)
    p95 = lat_sorted[min(len(lat_sorted) - 1, math.ceil(0.95 * len(lat_sorted)) - 1)]
    return {
        "mode": mode,
        "n_positive": len(chunk_rows),
        "chunk": _avg(chunk_rows),
        "source": _avg(src_rows),
        "evidence_coverage@5": round(sum(cov) / len(cov), 4),
        "all_evidence@5": round(sum(all_ev) / len(all_ev), 4),
        "unauthorized_leaks": leaks,
        "embed_calls": retr.counters.embed_calls - before[0],
        "rerank_calls": retr.counters.rerank_calls - before[1],
        "reranked_candidates": retr.counters.reranked_candidates - before[2],
        "latency_ms_p50": round(statistics.median(lat), 1),
        "latency_ms_p95": round(p95, 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare retrieval modes on the dev split.")
    parser.add_argument("--baseline-only", action="store_true", help="Skip tuning and selection.")
    parser.add_argument("--analyzer", choices=tuple(GRID_ANALYZERS), help="Run one BM25 analyzer.")
    args = parser.parse_args()
    analyzers = (args.analyzer,) if args.analyzer else tuple(GRID_ANALYZERS)
    dev_rows = _jsonl(BENCH / "dev" / "questions.jsonl")
    assert all(r["split"] == "dev" for r in dev_rows), "Phase 3 tuning must never touch test."
    gold = {str(g["question_id"]): g for g in _jsonl(BENCH / "dev" / "gold_mapping.jsonl")}
    principals = json.loads((BENCH / "principals.json").read_text(encoding="utf-8"))
    corpus_hash = json.loads(CORPUS_LOCK.read_text(encoding="utf-8"))["corpus_freeze_hash"]

    repo = FileBackedChunkRepository.from_ingest_dir(manifest_path=MANIFEST, index_dir=INDEX_DIR)
    admin = Principal(
        user_id="eval-admin",
        role="admin",
        group_slugs=("all", "hr", "engineering", "finance", "management"),
    )
    scope = repo.policy.build_retrieval_scope(admin, as_of=date(2026, 1, 1))
    ids = [cid for cid in repo.chunk_ids_order]
    hydrated = repo.get_authorized_chunks(ids, admin, scope)
    ordered = [hydrated[c] for c in ids if c in hydrated]
    keep_idx = [i for i, c in enumerate(ids) if c in hydrated]
    vectors = repo.embeddings[keep_idx]

    embedder = BgeM3EmbeddingProvider(model_name="BAAI/bge-m3", device="cpu", dtype="float32")
    if (embedder.model_name, embedder.model_revision) != (
        repo.embedding_model,
        repo.embedding_revision,
    ):
        raise ValueError("Query embedding model and revision must match the dev index.")
    reranker = BgeRerankerProvider(device="cpu")

    results: list[dict[str, Any]] = []
    stores: dict[str, MilvusStore] = {}
    for an_name in analyzers:
        stores[an_name] = _build_store(
            repo, ordered, vectors, corpus_hash, an_name, GRID_ANALYZERS[an_name]
        )

    # 1) Each mode starts with fresh query and reranking caches.
    base_cfg = {"topk": 30, "fusion": 20, "rrf_k": 60}
    for an_name, store in stores.items():
        for mode in VALID_MODES:
            retr = MilvusRetriever(
                store=store,
                repository=repo,
                embedder=_CachedEmbedder(embedder),
                reranker=_CachedReranker(reranker),
            )
            res = _evaluate_mode(mode, retr, repo, dev_rows, gold, principals, base_cfg)
            res.update(analyzer=an_name, config=base_cfg, phase="baseline")
            results.append(res)
            print(
                f"[baseline] {an_name:34s} {mode} cov@5={res['evidence_coverage@5']:.4f} "
                f"ndcg@5={res['chunk']['ndcg@5']:.4f} p95={res['latency_ms_p95']}ms",
                flush=True,
            )

    # 2) Sweep RRF only for hybrid modes. Reuse model scores within the grid.
    if not args.baseline_only:
        for an_name, store in stores.items():
            retr = MilvusRetriever(
                store=store,
                repository=repo,
                embedder=_CachedEmbedder(embedder),
                reranker=_CachedReranker(reranker),
            )
            for topk, fusion in itertools.product(GRID_TOPK, GRID_FUSION):
                if fusion > topk:
                    continue
                for mode in ("R2", "R3", "R4", "R5"):
                    rrf_values = GRID_RRF_K if mode in ("R2", "R3") else (base_cfg["rrf_k"],)
                    for rrf_k in rrf_values:
                        cfg = {"topk": topk, "fusion": fusion, "rrf_k": rrf_k}
                        res = _evaluate_mode(mode, retr, repo, dev_rows, gold, principals, cfg)
                        res.update(analyzer=an_name, config=cfg, phase="grid")
                        results.append(res)
            print(f"[grid] analyzer {an_name} done", flush=True)

    def _best(mode: str) -> dict[str, Any]:
        mode_results = [r for r in results if r["mode"] == mode]
        pool = [r for r in mode_results if r["phase"] == "grid"] or mode_results
        return max(
            pool,
            key=lambda r: (
                r["evidence_coverage@5"],
                r["chunk"]["ndcg@5"],
                -r["latency_ms_p95"],
            ),
        )

    selected = {} if args.baseline_only else {m: _best(m) for m in VALID_MODES}
    payload = {
        "split": "dev",
        "baseline_only": args.baseline_only,
        "embedding_model": embedder.model_name,
        "embedding_revision": embedder.model_revision,
        "reranker_model": reranker.model_name,
        "reranker_revision": reranker.model_revision,
        "rerank_truncations": reranker.truncation_count,
        "corpus_freeze_hash": corpus_hash,
        "n_chunks": len(ordered),
        "grid": {
            "topk": GRID_TOPK,
            "fusion": GRID_FUSION,
            "rrf_k": GRID_RRF_K,
            "analyzers": analyzers,
        },
        "selection_rule": "max EvidenceCoverage@5, then nDCG@5, then lower p95, tie by mode ID",
        "selected": selected,
        "results": results,
    }
    out = BASELINE_OUT if args.baseline_only else OUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Results saved to {out}")
    print(json.dumps({"selected": selected}, ensure_ascii=False, indent=2))
    assert all(r["unauthorized_leaks"] == 0 for r in results)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
