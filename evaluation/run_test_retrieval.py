"""Phase 7 offline R0-R5 retrieval evaluation on the 150 frozen TEST queries (P7.01-P7.03).

Reuses the locked Phase 3 configuration (standard+lowercase+asciifolding, topk=30, fusion=20,
rrf_k=60) in an isolated Milvus FLAT collection without any test-set tuning or LLM calls.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

import numpy as np
import yaml  # type: ignore[import-untyped]

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "backend") not in sys.path:
    sys.path.insert(0, str(ROOT / "backend"))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.phase7_lib import reserve_run_directory  # noqa: E402
from evaluation.run_retrieval import (  # noqa: E402
    BENCH,
    GRID_ANALYZERS,
    INDEX_DIR,
    MANIFEST,
    _avg,
    _build_store,
    _collect_code_provenance,
    _jsonl,
    _metrics,
    _sha256_file,
    _verify_frozen_artifacts,
)

from app.domain.rag import Principal, RetrievalConfig  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.reranker import BgeRerankerProvider  # noqa: E402
from app.retrieval.hybrid import VALID_MODES, MilvusRetriever  # noqa: E402
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402

LOCKED_ANALYZER = "standard+lowercase+asciifolding"
LOCKED_CONFIG = {"topk": 30, "fusion": 20, "rrf_k": 60}


def serialize_ranking(hits: list[Any]) -> list[dict[str, Any]]:
    """Keep every returned candidate, before the context top-five cutoff."""
    return [
        {
            "rank": rank,
            "chunk_id": str(hit.chunk_id),
            "version_id": str(hit.version_id),
            "score": float(hit.score),
        }
        for rank, hit in enumerate(hits, 1)
    ]


def verify_test_benchmark_lock() -> dict[str, Any]:
    """Verify frozen test split, gold mapping, generation subset, and quotas (A07-1, A07-10)."""
    lock = json.loads((BENCH / "benchmark.lock.json").read_text(encoding="utf-8"))
    files = lock["files"]
    checks = {
        "test_questions": BENCH / "test" / "questions.jsonl",
        "test_gold_mapping": BENCH / "test" / "gold_mapping.jsonl",
        "test_generation_subset": BENCH / "test" / "generation_subset.json",
        "multi_turn_test": BENCH / "multi_turn" / "test" / "conversations.jsonl",
        "review_log": BENCH / "review_log.jsonl",
        "principals": BENCH / "principals.json",
    }
    verified: dict[str, str] = {}
    for key, path in checks.items():
        actual = _sha256_file(path)
        expected = str(files[key])
        if actual != expected:
            raise ValueError(f"Frozen artifact hash mismatch for {key}: {actual} != {expected}")
        verified[key] = actual

    test_rows = _jsonl(BENCH / "test" / "questions.jsonl")
    if len(test_rows) != 150 or not all(r["split"] == "test" for r in test_rows):
        raise ValueError(f"Expected 150 test rows, got {len(test_rows)}")
    groups: dict[str, int] = {}
    for r in test_rows:
        g = str(r["evaluation_group"])
        groups[g] = groups.get(g, 0) + 1
    expected_groups = {
        "ordinary_answerable": 100,
        "ordinary_unanswerable": 30,
        "version_resolvable": 10,
        "ambiguous_unresolved": 10,
    }
    if groups != expected_groups:
        raise ValueError(f"Test evaluation_group quota mismatch: {groups} != {expected_groups}")
    return {"verified_sha256": verified, "counts": groups}


def paired_cluster_bootstrap(
    per_query_a: list[dict[str, Any]],
    per_query_b: list[dict[str, Any]],
    metric: str,
    *,
    n_boot: int = 1000,
    seed: int = 42,
) -> dict[str, float]:
    """Paired cluster bootstrap over fact_family clusters (A - B, 95% CI)."""
    by_family_a: dict[str, list[float]] = {}
    by_family_b: dict[str, list[float]] = {}
    for row_a, row_b in zip(per_query_a, per_query_b, strict=True):
        if not row_a.get("answerable", False):
            continue
        fam = str(row_a["fact_family"])
        by_family_a.setdefault(fam, []).append(float(row_a[metric]))
        by_family_b.setdefault(fam, []).append(float(row_b[metric]))
    families = sorted(by_family_a.keys())
    if not families:
        return {"mean_diff": 0.0, "ci95_low": 0.0, "ci95_high": 0.0, "n_clusters": 0}

    diffs_per_cluster = [float(np.mean(by_family_a[f]) - np.mean(by_family_b[f])) for f in families]
    weights = np.array([len(by_family_a[f]) for f in families], dtype=np.float64)
    cluster_vals_a = np.array([float(np.sum(by_family_a[f])) for f in families], dtype=np.float64)
    cluster_vals_b = np.array([float(np.sum(by_family_b[f])) for f in families], dtype=np.float64)
    observed = float((cluster_vals_a.sum() - cluster_vals_b.sum()) / weights.sum())

    rng = np.random.default_rng(seed)
    n_c = len(families)
    boot_diffs = np.empty(n_boot, dtype=np.float64)
    for i in range(n_boot):
        idx = rng.integers(0, n_c, size=n_c)
        w_sum = float(weights[idx].sum())
        boot_diffs[i] = float((cluster_vals_a[idx].sum() - cluster_vals_b[idx].sum()) / w_sum)
    lo, hi = np.percentile(boot_diffs, [2.5, 97.5])
    return {
        "mean_diff": round(observed, 4),
        "ci95_low": round(float(lo), 4),
        "ci95_high": round(float(hi), 4),
        "n_clusters": float(n_c),
        "mean_cluster_diff": round(float(np.mean(diffs_per_cluster)), 4),
    }


def _compute_mode_summary(
    mode: str,
    per_query: list[dict[str, Any]],
    call_delta: dict[str, int],
) -> dict[str, Any]:
    pos = [r for r in per_query if r["answerable"]]
    neg = [r for r in per_query if not r["answerable"]]
    lat_all = [float(r["latency_ms"]) for r in per_query]
    p50 = float(np.percentile(lat_all, 50)) if lat_all else 0.0
    p95 = float(np.percentile(lat_all, 95)) if lat_all else 0.0

    # Mutually exclusive evaluation_group breakdown (A07-12)
    by_group: dict[str, Any] = {}
    for grp in sorted({str(r["evaluation_group"]) for r in per_query}):
        g_rows = [r for r in per_query if r["evaluation_group"] == grp]
        g_pos = [r for r in g_rows if r["answerable"]]
        entry: dict[str, Any] = {"n": len(g_rows), "leaks": sum(int(r["leaks"]) for r in g_rows)}
        if g_pos:
            entry["evidence_coverage@5"] = round(
                float(np.mean([r["evidence_coverage@5"] for r in g_pos])), 4
            )
            entry["all_evidence@5"] = round(float(np.mean([r["all_evidence@5"] for r in g_pos])), 4)
            entry["chunk_ndcg@5"] = round(float(np.mean([r["ndcg@5"] for r in g_pos])), 4)
            entry["chunk_hit@5"] = round(float(np.mean([r["hit@5"] for r in g_pos])), 4)
        else:
            entry["mean_top1_score"] = round(
                float(np.mean([r["top1_score"] for r in g_rows if r["top1_score"] is not None])), 4
            )
        by_group[grp] = entry

    # Overlapping strata reported separately without summing to 150 (A07-13)
    by_stratum: dict[str, Any] = {}
    all_strata = sorted({str(s) for r in per_query for s in r.get("strata", [])})
    for st in all_strata:
        s_rows = [r for r in per_query if st in r.get("strata", [])]
        s_pos = [r for r in s_rows if r["answerable"]]
        s_entry: dict[str, Any] = {"n": len(s_rows), "leaks": sum(int(r["leaks"]) for r in s_rows)}
        if s_pos:
            s_entry["evidence_coverage@5"] = round(
                float(np.mean([r["evidence_coverage@5"] for r in s_pos])), 4
            )
            s_entry["chunk_ndcg@5"] = round(float(np.mean([r["ndcg@5"] for r in s_pos])), 4)
            s_entry["chunk_hit@5"] = round(float(np.mean([r["hit@5"] for r in s_pos])), 4)
        by_stratum[st] = s_entry

    # Language & category slices (positive rows)
    by_lang: dict[str, Any] = {}
    for lang in sorted({str(r["language"]) for r in pos}):
        l_rows = [r for r in pos if r["language"] == lang]
        by_lang[lang] = {
            "n": len(l_rows),
            "evidence_coverage@5": round(
                float(np.mean([r["evidence_coverage@5"] for r in l_rows])), 4
            ),
            "chunk_ndcg@5": round(float(np.mean([r["ndcg@5"] for r in l_rows])), 4),
        }

    return {
        "mode": mode,
        "total_queries": len(per_query),
        "positive_queries": len(pos),
        "abstain_diagnostic_queries": len(neg),
        "evidence_coverage@5": round(float(np.mean([r["evidence_coverage@5"] for r in pos])), 4),
        "all_evidence@5": round(float(np.mean([r["all_evidence@5"] for r in pos])), 4),
        "chunk": _avg([r["chunk_metrics"] for r in pos]),
        "source": _avg([r["src_metrics"] for r in pos]),
        "acl_leaks": sum(int(r["leaks"]) for r in per_query),
        "provider_calls": call_delta,
        "latency_ms_p50": round(p50, 1),
        "latency_ms_p95": round(p95, 1),
        "by_evaluation_group": by_group,
        "by_overlapping_stratum": by_stratum,
        "by_language_positive": by_lang,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Phase 7 R0-R5 evaluation on 150 frozen TEST queries."
    )
    parser.add_argument("--run-id", default="phase7_test_retrieval")
    args = parser.parse_args()
    run_dir = reserve_run_directory(ROOT, args.run_id)
    started_at = datetime.now(UTC).isoformat()
    code_provenance = _collect_code_provenance()
    code_provenance["code_file_sha256"]["evaluation/run_test_retrieval.py"] = _sha256_file(
        Path(__file__)
    )
    code_provenance["code_file_sha256"]["evaluation/phase7_lib.py"] = _sha256_file(
        ROOT / "evaluation" / "phase7_lib.py"
    )
    test_lock = verify_test_benchmark_lock()

    test_rows = _jsonl(BENCH / "test" / "questions.jsonl")
    gold = {str(g["question_id"]): g for g in _jsonl(BENCH / "test" / "gold_mapping.jsonl")}
    principals = json.loads((BENCH / "principals.json").read_text(encoding="utf-8"))

    repo = FileBackedChunkRepository.from_ingest_dir(manifest_path=MANIFEST, index_dir=INDEX_DIR)
    artifact_checks = _verify_frozen_artifacts(repo)
    corpus_hash = artifact_checks["corpus_freeze_hash"]

    admin = Principal(
        user_id="eval-admin",
        role="admin",
        group_slugs=("all", "hr", "engineering", "finance", "management"),
    )
    scope = repo.policy.build_retrieval_scope(admin, as_of=date(2026, 1, 1))
    ids = list(repo.chunk_ids_order)
    hydrated = repo.get_authorized_chunks(ids, admin, scope)
    ordered = [hydrated[c] for c in ids if c in hydrated]
    keep_idx = [i for i, c in enumerate(ids) if c in hydrated]
    vectors = repo.embeddings[keep_idx]

    embedder = BgeM3EmbeddingProvider(model_name="BAAI/bge-m3", device="cpu", dtype="float32")
    if (embedder.model_name, embedder.model_revision) != (
        repo.embedding_model,
        repo.embedding_revision,
    ):
        raise ValueError("Query embedding model/revision must match frozen index.")
    reranker = BgeRerankerProvider(device="cpu")

    store, collection_verif = _build_store(
        repo,
        ordered,
        vectors,
        corpus_hash,
        LOCKED_ANALYZER,
        GRID_ANALYZERS[LOCKED_ANALYZER],
    )
    retr = MilvusRetriever(store=store, repository=repo, embedder=embedder, reranker=reranker)

    # 5 warm-up queries before interleaved uncached R0-R5 measurement
    for w_row in test_rows[:5]:
        pc = principals[str(w_row["principal_fixture"])]
        p = Principal(user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"]))
        sc = repo.policy.build_retrieval_scope(
            p, as_of=date.fromisoformat(str(w_row["evaluation_as_of"]))
        )
        rc = RetrievalConfig(
            mode="R3",
            dense_top_k=LOCKED_CONFIG["topk"],
            sparse_top_k=LOCKED_CONFIG["topk"],
            fusion_top_k=LOCKED_CONFIG["fusion"],
            rrf_k=LOCKED_CONFIG["rrf_k"],
            principal=p,
        )
        _ = retr.search(str(w_row["question"]), sc, rc)

    # Rotated interleaved uncached evaluation across all 150 frozen TEST queries
    per_mode_rows: dict[str, list[dict[str, Any]]] = {m: [] for m in VALID_MODES}
    mode_call_deltas: dict[str, dict[str, int]] = {
        m: {
            "embed_calls": 0,
            "rerank_calls": 0,
            "reranked_candidates": 0,
            "milvus_dense_calls": 0,
            "milvus_bm25_calls": 0,
        }
        for m in VALID_MODES
    }
    for q_idx, row in enumerate(test_rows):
        pc = principals[str(row["principal_fixture"])]
        principal = Principal(
            user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
        )
        as_of = date.fromisoformat(str(row["evaluation_as_of"]))
        scope = repo.policy.build_retrieval_scope(principal, as_of=as_of)

        rotated_modes = list(VALID_MODES[q_idx % len(VALID_MODES) :]) + list(
            VALID_MODES[: q_idx % len(VALID_MODES)]
        )
        for mode in rotated_modes:
            rc = RetrievalConfig(
                mode=mode,
                dense_top_k=LOCKED_CONFIG["topk"],
                sparse_top_k=LOCKED_CONFIG["topk"],
                fusion_top_k=LOCKED_CONFIG["fusion"],
                rrf_k=LOCKED_CONFIG["rrf_k"],
                principal=principal,
            )
            b = (
                retr.counters.embed_calls,
                retr.counters.rerank_calls,
                retr.counters.reranked_candidates,
                retr.counters.milvus_dense_calls,
                retr.counters.milvus_bm25_calls,
            )
            t0 = time.perf_counter()
            hits = retr.search(str(row["question"]), scope, rc)
            q_ms = (time.perf_counter() - t0) * 1000.0
            d = mode_call_deltas[mode]
            d["embed_calls"] += retr.counters.embed_calls - b[0]
            d["rerank_calls"] += retr.counters.rerank_calls - b[1]
            d["reranked_candidates"] += retr.counters.reranked_candidates - b[2]
            d["milvus_dense_calls"] += retr.counters.milvus_dense_calls - b[3]
            d["milvus_bm25_calls"] += retr.counters.milvus_bm25_calls - b[4]

            q_leaks = sum(1 for h in hits if h.version_id not in scope.allowed_version_ids)
            entry: dict[str, Any] = {
                "mode": mode,
                "question_id": str(row["id"]),
                "evaluation_group": str(row["evaluation_group"]),
                "expected_policy": str(row["expected_policy"]),
                "answerable": bool(row["answerable"]),
                "language": str(row["language"]),
                "category": str(row.get("category", "")),
                "fact_family": str(row["fact_family"]),
                "strata": list(row.get("strata", [])),
                "latency_ms": round(q_ms, 2),
                "leaks": q_leaks,
                "top5_chunks": [str(h.chunk_id) for h in hits[:5]],
                "ranked_hits": serialize_ranking(hits),
                "top1_score": round(float(hits[0].score), 6) if hits else None,
            }
            if row["answerable"]:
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
                sm = _metrics(ranked_v, rel_v)
                top5 = set(ranked[:5])
                units = g["evidence_units"]
                covered = sum(
                    1
                    for u in units
                    if any(
                        set(s).issubset(top5)
                        for s in u.get("sufficient_chunk_sets", [u["chunk_ids"]])
                    )
                )
                entry["chunk_metrics"] = cm
                entry["src_metrics"] = sm
                entry["hit@5"] = cm["hit@5"]
                entry["ndcg@5"] = cm["ndcg@5"]
                entry["evidence_coverage@5"] = covered / len(units)
                entry["all_evidence@5"] = 1.0 if covered == len(units) else 0.0
            per_mode_rows[mode].append(entry)
            with (run_dir / "retrieval.partial.jsonl").open("a", encoding="utf-8") as checkpoint:
                checkpoint.write(json.dumps(entry, ensure_ascii=False) + "\n")
        print(f"[TEST] completed {q_idx + 1}/{len(test_rows)} queries across R0-R5", flush=True)

    # Sort each mode's rows back to canonical question order for paired bootstrap
    q_order = {str(r["id"]): idx for idx, r in enumerate(test_rows)}
    for mode in VALID_MODES:
        per_mode_rows[mode].sort(key=lambda r: q_order[r["question_id"]])

    mode_summaries = {
        m: _compute_mode_summary(m, per_mode_rows[m], mode_call_deltas[m]) for m in VALID_MODES
    }
    for m, s in mode_summaries.items():
        print(
            f"[TEST {m}] EvCov@5={s['evidence_coverage@5']:.4f} "
            f"AllEv@5={s['all_evidence@5']:.4f} "
            f"Hit@5={s['chunk']['hit@5']:.4f} "
            f"nDCG@5={s['chunk']['ndcg@5']:.4f} "
            f"leaks={s['acl_leaks']} p50={s['latency_ms_p50']}ms p95={s['latency_ms_p95']}ms",
            flush=True,
        )

    paired_bootstrap: dict[str, Any] = {}
    for other in ("R0", "R1", "R2", "R4", "R5"):
        paired_bootstrap[f"R3_vs_{other}"] = {
            "evidence_coverage@5": paired_cluster_bootstrap(
                per_mode_rows["R3"], per_mode_rows[other], "evidence_coverage@5"
            ),
            "ndcg@5": paired_cluster_bootstrap(per_mode_rows["R3"], per_mode_rows[other], "ndcg@5"),
            "hit@5": paired_cluster_bootstrap(per_mode_rows["R3"], per_mode_rows[other], "hit@5"),
        }

    completed_at = datetime.now(UTC).isoformat()

    config_payload = {
        "selected_mode": "R3",
        "analyzer": LOCKED_ANALYZER,
        "retrieval": LOCKED_CONFIG,
        "context_top_k": 5,
        "milvus_index_type": "FLAT",
        "milvus_metric": "COSINE",
        "embedding_model": embedder.model_name,
        "embedding_revision": embedder.model_revision,
        "reranker_model": reranker.model_name,
        "reranker_revision": reranker.model_revision,
        "rerank_max_length": 1024,
        "bootstrap_iterations": 1000,
        "bootstrap_seed": 42,
    }
    (run_dir / "config.yaml").write_text(
        yaml.safe_dump(config_payload, sort_keys=False), encoding="utf-8"
    )

    with (run_dir / "retrieval.jsonl").open("w", encoding="utf-8") as fh:
        for mode in VALID_MODES:
            for row in per_mode_rows[mode]:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    summary = {
        "split": "test",
        "total_queries": len(test_rows),
        "positive_queries": 110,
        "abstain_diagnostic_queries": 40,
        "modes": mode_summaries,
        "paired_cluster_bootstrap": paired_bootstrap,
        "rerank_truncations": reranker.truncation_count,
    }
    (run_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    manifest = {
        "run_id": args.run_id,
        "started_at": started_at,
        "completed_at": completed_at,
        "code_provenance": code_provenance,
        "artifact_checks": artifact_checks,
        "test_lock_checks": test_lock,
        "collection_verification": collection_verif,
        "protocol": "5_warmup_then_150_test_rotated_interleaved_uncached",
    }
    (run_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Saved Phase 7 TEST retrieval artifacts to {run_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
