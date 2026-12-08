#!/usr/bin/env python3
"""Phase 3 dev-only R0-R5 retrieval evaluation (P3.05, A03-2, A03-12).

Refuses any non-dev split. Loads the frozen Phase 1 index into isolated eval collections
(eka_eval_<corpus_hash>_<index_config_hash>) and compares all modes with FLAT.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import statistics
import subprocess
import sys
import time
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.domain.rag import AuthoritativeChunk, Principal, RetrievalConfig  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.reranker import BgeRerankerProvider  # noqa: E402
from app.retrieval.fusion import rrf_fuse  # noqa: E402
from app.retrieval.hybrid import VALID_MODES, MilvusRetriever  # noqa: E402
from app.retrieval.milvus_store import (  # noqa: E402
    ANALYZER_ASCIIFOLDING,
    ANALYZER_STANDARD,
    MilvusConfig,
    MilvusStore,
    combined_index_config_hash,
    eval_collection_name,
)
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402

BENCH = REPO_ROOT / "data" / "benchmark"
MANIFEST = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
INDEX_DIR = REPO_ROOT / ".local" / "ingest_bge_full"
OUT = REPO_ROOT / ".local" / "phase3_dev_retrieval.json"
BASELINE_OUT = REPO_ROOT / ".local" / "phase3_dev_r0_r5_baseline.json"
CORPUS_LOCK = REPO_ROOT / "data" / "synthetic" / "corpus.lock.json"
BENCHMARK_LOCK = BENCH / "benchmark.lock.json"
KS = (1, 3, 5)

# Locked dev tuning grid (A03-12). Chunking/models/context/prompt are NEVER tuned.
GRID_TOPK = (20, 30, 50)
GRID_FUSION = (20, 30)
GRID_RRF_K = (30, 60)
GRID_ANALYZERS = {
    "standard+lowercase": ANALYZER_STANDARD,
    "standard+lowercase+asciifolding": ANALYZER_ASCIIFOLDING,
}


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _verify_frozen_artifacts(repo: FileBackedChunkRepository) -> dict[str, str]:
    """Verify corpus, benchmark, chunks, and dev split hashes before running (A03-12)."""
    corpus_lock = json.loads(CORPUS_LOCK.read_text(encoding="utf-8"))
    bench_lock = json.loads(BENCHMARK_LOCK.read_text(encoding="utf-8"))
    corpus_hash = str(corpus_lock["corpus_freeze_hash"])
    if str(bench_lock["corpus_freeze_hash"]) != corpus_hash:
        raise ValueError("benchmark.lock.json corpus_freeze_hash != corpus.lock.json")

    chunks_sha = _sha256_file(INDEX_DIR / "chunks.jsonl")
    if str(bench_lock["chunks_mapping_sha256"]) != chunks_sha:
        raise ValueError("chunks.jsonl sha256 != benchmark.lock.json chunks_mapping_sha256")

    dev_q_sha = _sha256_file(BENCH / "dev" / "questions.jsonl")
    dev_gm_sha = _sha256_file(BENCH / "dev" / "gold_mapping.jsonl")
    if str(bench_lock["files"]["dev_questions"]) != dev_q_sha:
        raise ValueError("dev/questions.jsonl sha256 != benchmark.lock.json")
    if str(bench_lock["files"]["dev_gold_mapping"]) != dev_gm_sha:
        raise ValueError("dev/gold_mapping.jsonl sha256 != benchmark.lock.json")

    return {
        "corpus_freeze_hash": corpus_hash,
        "chunks_sha256": chunks_sha,
        "dev_questions_sha256": dev_q_sha,
        "dev_gold_mapping_sha256": dev_gm_sha,
        "embedding_model": repo.embedding_model,
        "embedding_revision": repo.embedding_revision,
    }


def _collect_code_provenance() -> dict[str, Any]:
    """Capture git HEAD, dirty status, and SHA-256 hashes of Phase 3 retrieval/eval code."""
    files = [
        REPO_ROOT / "evaluation" / "run_retrieval.py",
        REPO_ROOT / "backend" / "app" / "retrieval" / "milvus_store.py",
        REPO_ROOT / "backend" / "app" / "retrieval" / "hybrid.py",
        REPO_ROOT / "backend" / "app" / "retrieval" / "fusion.py",
        REPO_ROOT / "backend" / "app" / "providers" / "reranker.py",
        REPO_ROOT / "backend" / "app" / "providers" / "embedding.py",
    ]
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True
    ).strip()
    dirty = bool(
        subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True
        ).strip()
    )
    return {
        "code_commit": commit,
        "git_dirty": dirty,
        "code_file_sha256": {
            str(p.relative_to(REPO_ROOT)): _sha256_file(p) for p in files if p.is_file()
        },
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
) -> tuple[MilvusStore, dict[str, Any]]:
    cfg_hash = combined_index_config_hash(repo.policy.index_config_hash, analyzer)
    name = eval_collection_name(corpus_hash, cfg_hash)
    store = MilvusStore(MilvusConfig(collection=name, analyzer_params=analyzer))
    created = store.ensure_collection()
    if created or store.count() == 0:
        store.insert_chunks(chunks, vectors)
    verification = store.verify_collection_chunks(chunks)
    verification["index_config_hash"] = cfg_hash
    return store, verification


def _evaluate_mode(
    mode: str,
    retr: MilvusRetriever,
    repo: FileBackedChunkRepository,
    dev_rows: list[dict[str, Any]],
    gold: dict[str, dict[str, Any]],
    principals: dict[str, Any],
    cfg: dict[str, int],
    *,
    include_per_query: bool = False,
) -> dict[str, Any]:
    before = (
        retr.counters.embed_calls,
        retr.counters.rerank_calls,
        retr.counters.reranked_candidates,
        retr.counters.milvus_dense_calls,
        retr.counters.milvus_bm25_calls,
    )
    chunk_rows: list[dict[str, float]] = []
    src_rows: list[dict[str, float]] = []
    cov: list[float] = []
    all_ev: list[float] = []
    stratum_cov: dict[str, list[float]] = {}
    stratum_ndcg5: dict[str, list[float]] = {}
    per_query: list[dict[str, Any]] = []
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
        q_ms = (time.perf_counter() - t0) * 1000.0
        lat.append(q_ms)
        q_leaks = sum(1 for h in hits if h.version_id not in scope.allowed_version_ids)
        leaks += q_leaks
        if not row["answerable"]:
            if include_per_query:
                per_query.append(
                    {
                        "question_id": str(row["id"]),
                        "answerable": False,
                        "strata": list(row.get("strata", [])),
                        "latency_ms": round(q_ms, 2),
                        "leaks": q_leaks,
                        "top5_chunks": [str(h.chunk_id) for h in hits[:5]],
                    }
                )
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
        cm = _metrics(ranked, rel)
        chunk_rows.append(cm)
        src_rows.append(_metrics(ranked_v, rel_v))
        top5 = set(ranked[:5])
        units = g["evidence_units"]
        covered = sum(
            1
            for u in units
            if any(set(s).issubset(top5) for s in u.get("sufficient_chunk_sets", [u["chunk_ids"]]))
        )
        q_cov = covered / len(units)
        cov.append(q_cov)
        all_ev.append(1.0 if covered == len(units) else 0.0)
        for st in row.get("strata", []):
            stratum_cov.setdefault(str(st), []).append(q_cov)
            stratum_ndcg5.setdefault(str(st), []).append(cm["ndcg@5"])
        if include_per_query:
            per_query.append(
                {
                    "question_id": str(row["id"]),
                    "answerable": True,
                    "category": str(row.get("category", "")),
                    "strata": list(row.get("strata", [])),
                    "hit@5": cm["hit@5"],
                    "ndcg@5": round(cm["ndcg@5"], 4),
                    "evidence_coverage@5": round(q_cov, 4),
                    "all_evidence@5": 1.0 if covered == len(units) else 0.0,
                    "latency_ms": round(q_ms, 2),
                    "leaks": q_leaks,
                    "top5_chunks": ranked[:5],
                }
            )
    lat_sorted = sorted(lat)
    p95 = lat_sorted[min(len(lat_sorted) - 1, math.ceil(0.95 * len(lat_sorted)) - 1)]
    out: dict[str, Any] = {
        "mode": mode,
        "n_positive": len(chunk_rows),
        "chunk": _avg(chunk_rows),
        "source": _avg(src_rows),
        "evidence_coverage@5": round(sum(cov) / len(cov), 4),
        "all_evidence@5": round(sum(all_ev) / len(all_ev), 4),
        "per_stratum": {
            st: {
                "n": len(vals),
                "evidence_coverage@5": round(sum(vals) / len(vals), 4),
                "chunk_ndcg@5": round(sum(stratum_ndcg5[st]) / len(stratum_ndcg5[st]), 4),
            }
            for st, vals in sorted(stratum_cov.items())
        },
        "unauthorized_leaks": leaks,
        "embed_calls": retr.counters.embed_calls - before[0],
        "rerank_calls": retr.counters.rerank_calls - before[1],
        "reranked_candidates": retr.counters.reranked_candidates - before[2],
        "milvus_dense_calls": retr.counters.milvus_dense_calls - before[3],
        "milvus_bm25_calls": retr.counters.milvus_bm25_calls - before[4],
        "latency_ms_p50": round(statistics.median(lat), 1),
        "latency_ms_p95": round(p95, 1),
    }
    if include_per_query:
        out["per_query"] = per_query
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare retrieval modes on the dev split.")
    parser.add_argument("--baseline-only", action="store_true", help="Skip tuning and selection.")
    parser.add_argument("--analyzer", choices=tuple(GRID_ANALYZERS), help="Run one BM25 analyzer.")
    args = parser.parse_args()
    started_at = datetime.now(UTC).isoformat()
    code_provenance = _collect_code_provenance()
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

    artifact_checks = _verify_frozen_artifacts(repo)
    corpus_hash = artifact_checks["corpus_freeze_hash"]

    embedder = BgeM3EmbeddingProvider(model_name="BAAI/bge-m3", device="cpu", dtype="float32")
    if (embedder.model_name, embedder.model_revision) != (
        repo.embedding_model,
        repo.embedding_revision,
    ):
        raise ValueError("Query embedding model and revision must match the dev index.")
    reranker = BgeRerankerProvider(device="cpu")

    results: list[dict[str, Any]] = []
    stores: dict[str, MilvusStore] = {}
    collection_verifications: dict[str, dict[str, Any]] = {}
    for an_name in analyzers:
        store, verif = _build_store(
            repo, ordered, vectors, corpus_hash, an_name, GRID_ANALYZERS[an_name]
        )
        stores[an_name] = store
        collection_verifications[an_name] = verif

    # 1) Quality sweep (cached query/reranker scores for quality metrics ONLY; NOT for p95 tie-break).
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
            res.update(
                analyzer=an_name,
                config=base_cfg,
                phase="baseline",
                latency_protocol="cached_quality_sweep_not_for_selection",
            )
            results.append(res)
            print(
                f"[baseline] {an_name:34s} {mode} cov@5={res['evidence_coverage@5']:.4f} "
                f"ndcg@5={res['chunk']['ndcg@5']:.4f}",
                flush=True,
            )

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
                        res.update(
                            analyzer=an_name,
                            config=cfg,
                            phase="grid",
                            latency_protocol="cached_quality_sweep_not_for_selection",
                        )
                        results.append(res)
            print(f"[grid] analyzer {an_name} done", flush=True)

    # 2) Fair uncached interleaved latency tie-break & matched R0-R5 evaluation (A03-12).
    def _warmup_models(warmup_rows: list[dict[str, Any]]) -> None:
        w_store = next(iter(stores.values()))
        w_retr = MilvusRetriever(
            store=w_store, repository=repo, embedder=embedder, reranker=reranker
        )
        for row in warmup_rows:
            pc = principals[str(row["principal_fixture"])]
            pr = Principal(
                user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
            )
            sc = repo.policy.build_retrieval_scope(
                pr, as_of=date.fromisoformat(str(row["evaluation_as_of"]))
            )
            rc = RetrievalConfig(
                mode="R3",
                dense_top_k=30,
                sparse_top_k=30,
                fusion_top_k=20,
                rrf_k=60,
                principal=pr,
            )
            w_retr.search(str(row["question"]), sc, rc)

    def _run_interleaved_uncached(
        entries: list[tuple[str, str, str, dict[str, int]]],
        rows: list[dict[str, Any]],
    ) -> dict[str, dict[str, Any]]:
        lat_map: dict[str, list[float]] = {label: [] for label, _, _, _ in entries}
        leaks_map: dict[str, int] = {label: 0 for label, _, _, _ in entries}
        per_q_map: dict[str, list[dict[str, Any]]] = {label: [] for label, _, _, _ in entries}
        retrs = {
            label: MilvusRetriever(
                store=stores[an_name], repository=repo, embedder=embedder, reranker=reranker
            )
            for label, _, an_name, _ in entries
        }
        for q_idx, row in enumerate(rows):
            pc = principals[str(row["principal_fixture"])]
            pr = Principal(
                user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
            )
            sc = repo.policy.build_retrieval_scope(
                pr, as_of=date.fromisoformat(str(row["evaluation_as_of"]))
            )
            rotated = entries[q_idx % len(entries) :] + entries[: q_idx % len(entries)]
            for label, mode, _, cfg in rotated:
                rc = RetrievalConfig(
                    mode=mode,
                    dense_top_k=cfg["topk"],
                    sparse_top_k=cfg["topk"],
                    fusion_top_k=cfg["fusion"],
                    rrf_k=cfg["rrf_k"],
                    principal=pr,
                )
                t0 = time.perf_counter()
                hits = retrs[label].search(str(row["question"]), sc, rc)
                q_ms = (time.perf_counter() - t0) * 1000.0
                lat_map[label].append(q_ms)
                q_leaks = sum(1 for h in hits if h.version_id not in sc.allowed_version_ids)
                leaks_map[label] += q_leaks
                per_q_map[label].append(
                    {
                        "question_id": str(row["id"]),
                        "latency_ms": round(q_ms, 2),
                        "leaks": q_leaks,
                        "top5_chunks": [str(h.chunk_id) for h in hits[:5]],
                    }
                )
        out_map: dict[str, dict[str, Any]] = {}
        for label, mode, an_name, cfg in entries:
            lats = sorted(lat_map[label])
            p95 = lats[min(len(lats) - 1, math.ceil(0.95 * len(lats)) - 1)]
            out_map[label] = {
                "mode": mode,
                "analyzer": an_name,
                "config": cfg,
                "n_queries": len(rows),
                "latency_ms_p50": round(statistics.median(lats), 1),
                "latency_ms_p95": round(p95, 1),
                "unauthorized_leaks": leaks_map[label],
                "embed_calls": retrs[label].counters.embed_calls,
                "rerank_calls": retrs[label].counters.rerank_calls,
                "reranked_candidates": retrs[label].counters.reranked_candidates,
                "milvus_dense_calls": retrs[label].counters.milvus_dense_calls,
                "milvus_bm25_calls": retrs[label].counters.milvus_bm25_calls,
                "per_query_latency": per_q_map[label],
            }
        return out_map

    def _best_quality(mode: str) -> dict[str, Any]:
        mode_results = [r for r in results if r["mode"] == mode]
        pool = [r for r in mode_results if r["phase"] == "grid"] or mode_results
        return max(
            pool,
            key=lambda r: (
                r["evidence_coverage@5"],
                r["chunk"]["ndcg@5"],
                -int(r["config"]["fusion"]),
                -int(r["config"]["topk"]),
                int(r["config"]["rrf_k"]),
                str(r["analyzer"]),
            ),
        )

    selected = {} if args.baseline_only else {m: _best_quality(m) for m in VALID_MODES}
    tie_break_latency: dict[str, Any] = {}
    equivalence_groups: list[dict[str, Any]] = []
    matched_ablation: dict[str, dict[str, Any]] = {}
    paired_deltas: dict[str, dict[str, float]] = {}
    selected_overall: dict[str, Any] = {}

    if not args.baseline_only and results:
        top_cov = max(r["evidence_coverage@5"] for r in results)
        top_ndcg = max(
            r["chunk"]["ndcg@5"] for r in results if r["evidence_coverage@5"] == top_cov
        )
        tied_pool = [
            r
            for r in results
            if r["evidence_coverage@5"] == top_cov and r["chunk"]["ndcg@5"] == top_ndcg
        ]
        unique_tied: dict[tuple[str, str, int, int, int], dict[str, Any]] = {}
        for r in tied_pool:
            k = (
                str(r["mode"]),
                str(r["analyzer"]),
                int(r["config"]["topk"]),
                int(r["config"]["fusion"]),
                int(r["config"]["rrf_k"]),
            )
            unique_tied.setdefault(k, r)

        # Group tied configs ONLY if they have identical (mode, analyzer, fusion) AND
        # identical ordered pre-rerank candidate chunk_ids across all 30 measurement queries.
        cached_emb = _CachedEmbedder(embedder)

        def _pre_rerank_sig(
            mode: str, an_name: str, cfg: dict[str, int], rows: list[dict[str, Any]]
        ) -> tuple[tuple[str, ...], ...]:
            store = stores[an_name]
            sig: list[tuple[str, ...]] = []
            for row in rows:
                pc = principals[str(row["principal_fixture"])]
                pr = Principal(
                    user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
                )
                sc = repo.policy.build_retrieval_scope(
                    pr, as_of=date.fromisoformat(str(row["evaluation_as_of"]))
                )
                gens = sorted(sc.allowed_generation_ids, key=str)
                q = str(row["question"])
                dense = (
                    store.search_dense(cached_emb.embed_query(q), gens, cfg["topk"])
                    if mode in ("R0", "R2", "R3", "R4")
                    else []
                )
                sparse = (
                    store.search_bm25(q, gens, cfg["topk"])
                    if mode in ("R1", "R2", "R3", "R5")
                    else []
                )
                if mode == "R0":
                    cands = dense
                elif mode == "R1":
                    cands = sparse
                elif mode == "R4":
                    cands = dense[: cfg["fusion"]]
                elif mode == "R5":
                    cands = sparse[: cfg["fusion"]]
                else:
                    cands = rrf_fuse([dense, sparse], rrf_k=cfg["rrf_k"], top_k=cfg["fusion"])
                sig.append(tuple(str(h.chunk_id) for h in cands))
            return tuple(sig)

        sig_groups: dict[tuple[Any, ...], list[tuple[str, str, int, int, int]]] = {}
        for k in sorted(unique_tied):
            mode, an_name, topk, fusion, rrf_k = k
            cfg = {"topk": topk, "fusion": fusion, "rrf_k": rrf_k}
            sig = _pre_rerank_sig(mode, an_name, cfg, dev_rows[:30])
            sig_groups.setdefault((mode, an_name, fusion, sig), []).append(k)

        rep_entries: list[tuple[str, str, str, dict[str, int]]] = []
        for grp_keys in sig_groups.values():
            rep_k = grp_keys[0]
            mode, an_name, topk, fusion, rrf_k = rep_k
            lbl = f"{mode}_{an_name}_t{topk}_f{fusion}_r{rrf_k}"
            rep_entries.append((lbl, mode, an_name, {"topk": topk, "fusion": fusion, "rrf_k": rrf_k}))
            equivalence_groups.append(
                {
                    "representative": lbl,
                    "proof": "identical (mode, analyzer, fusion) and ordered pre-rerank candidates on all 30q",
                    "members": [
                        {
                            "mode": m,
                            "analyzer": a,
                            "topk": t,
                            "fusion": f,
                            "rrf_k": rk,
                        }
                        for m, a, t, f, rk in grp_keys
                    ],
                }
            )

        print("[warmup] Running 5 uncached warm-up queries...", flush=True)
        _warmup_models(dev_rows[:5])
        print(
            f"[tie-break] Measuring {len(rep_entries)} distinct tied groups (from {len(unique_tied)} "
            "tied configs) interleaved over 30 uncached queries...",
            flush=True,
        )
        tie_break_latency = _run_interleaved_uncached(rep_entries, dev_rows[:30])

        best_rep = min(
            tie_break_latency.values(),
            key=lambda x: (
                x["latency_ms_p95"],
                x["mode"],
                x["config"]["fusion"],
                x["config"]["topk"],
                -x["config"]["rrf_k"],
                x["analyzer"],
            ),
        )
        sel_an = str(best_rep["analyzer"])
        sel_cfg = dict(best_rep["config"])
        selected_overall = dict(
            next(
                r
                for r in tied_pool
                if r["mode"] == best_rep["mode"]
                and r["analyzer"] == sel_an
                and r["config"] == sel_cfg
            )
        )
        selected_overall["latency_ms_p50"] = best_rep["latency_ms_p50"]
        selected_overall["latency_ms_p95"] = best_rep["latency_ms_p95"]
        selected_overall["latency_protocol"] = "rotated_interleaved_30q_uncached_after_5_warmup"

        print(
            f"[matched] Measuring R0-R5 interleaved over all {len(dev_rows)} uncached queries "
            f"at {sel_an} {sel_cfg}...",
            flush=True,
        )
        matched_entries = [(m, m, sel_an, sel_cfg) for m in VALID_MODES]
        matched_uncached = _run_interleaved_uncached(matched_entries, dev_rows)
        sel_store = stores[sel_an]
        for mode in VALID_MODES:
            retr = MilvusRetriever(
                store=sel_store,
                repository=repo,
                embedder=_CachedEmbedder(embedder),
                reranker=_CachedReranker(reranker),
            )
            m_res = _evaluate_mode(
                mode, retr, repo, dev_rows, gold, principals, sel_cfg, include_per_query=True
            )
            mu = matched_uncached[mode]
            m_res.update(
                analyzer=sel_an,
                config=sel_cfg,
                phase="matched_selected",
                latency_protocol="interleaved_50q_uncached_after_5_warmup",
                latency_ms_p50=mu["latency_ms_p50"],
                latency_ms_p95=mu["latency_ms_p95"],
                per_query_uncached_latency=mu["per_query_latency"],
            )
            matched_ablation[mode] = m_res
        for lhs, rhs in (("R4", "R0"), ("R5", "R1"), ("R3", "R2"), ("R3", "R4"), ("R3", "R5")):
            a, b = matched_ablation[lhs], matched_ablation[rhs]
            paired_deltas[f"{lhs}_vs_{rhs}"] = {
                "delta_evidence_coverage@5": round(
                    a["evidence_coverage@5"] - b["evidence_coverage@5"], 4
                ),
                "delta_all_evidence@5": round(a["all_evidence@5"] - b["all_evidence@5"], 4),
                "delta_chunk_ndcg@5": round(a["chunk"]["ndcg@5"] - b["chunk"]["ndcg@5"], 4),
                "delta_source_ndcg@5": round(a["source"]["ndcg@5"] - b["source"]["ndcg@5"], 4),
                "delta_latency_ms_p95": round(a["latency_ms_p95"] - b["latency_ms_p95"], 1),
            }
    payload = {
        "split": "dev",
        "started_at": started_at,
        "finished_at": datetime.now(UTC).isoformat(),
        **code_provenance,
        "baseline_only": args.baseline_only,
        "artifact_checks": artifact_checks,
        "collection_verifications": collection_verifications,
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
        "selection_rule": (
            "max EvidenceCoverage@5, then max Chunk nDCG@5, then min uncached interleaved p95 "
            "(5-warmup + 30q rotated), then mode ID, then deterministic intra-mode tie-break "
            "(fusion, topk, -rrf_k, analyzer)"
        ),
        "selected": selected,
        "equivalence_groups": equivalence_groups,
        "tie_break_latency": {
            k: {kk: vv for kk, vv in v.items() if kk != "per_query_latency"}
            for k, v in tie_break_latency.items()
        },
        "selected_overall": selected_overall,
        "matched_ablation": matched_ablation,
        "paired_deltas": paired_deltas,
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
