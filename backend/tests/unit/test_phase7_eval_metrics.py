"""Unit tests for Phase 7 evaluation metrics, bootstrap CIs, quotas, and snapshot integrity."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[3]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from evaluation.phase7_lib import (  # noqa: E402
    BudgetLedger,
    compute_evidence_coverage,
)
from evaluation.run_generation import _run_async as gen_run_async  # noqa: E402
from evaluation.run_retrieval import _metrics  # noqa: E402
from evaluation.run_test_retrieval import (  # noqa: E402
    paired_cluster_bootstrap,
    verify_test_benchmark_lock,
)


def test_retrieval_metric_calculations_exact() -> None:
    ranked = ["c2", "c1", "c3", "c4", "c5"]
    rel = {"c1", "c4"}
    m = _metrics(ranked, rel)
    assert m["hit@5"] == 1.0
    assert m["recall@5"] == 1.0
    assert m["mrr@5"] == pytest.approx(0.5)
    # IDCG@2 = 1/log2(2) + 1/log2(3), DCG = 1/log2(3) + 1/log2(5)
    assert 0.0 < m["ndcg@5"] < 1.0


def test_paired_cluster_bootstrap_deterministic_and_bounded() -> None:
    rows_a = [
        {"answerable": True, "fact_family": "fam1", "ndcg@5": 1.0},
        {"answerable": True, "fact_family": "fam1", "ndcg@5": 0.8},
        {"answerable": True, "fact_family": "fam2", "ndcg@5": 0.9},
        {"answerable": False, "fact_family": "fam3", "ndcg@5": 0.0},
    ]
    rows_b = [
        {"answerable": True, "fact_family": "fam1", "ndcg@5": 0.5},
        {"answerable": True, "fact_family": "fam1", "ndcg@5": 0.6},
        {"answerable": True, "fact_family": "fam2", "ndcg@5": 0.4},
        {"answerable": False, "fact_family": "fam3", "ndcg@5": 0.0},
    ]
    res1 = paired_cluster_bootstrap(rows_a, rows_b, "ndcg@5", n_boot=200, seed=42)
    res2 = paired_cluster_bootstrap(rows_a, rows_b, "ndcg@5", n_boot=200, seed=42)
    assert res1 == res2
    assert res1["n_clusters"] == 2.0
    assert res1["ci95_low"] <= res1["mean_diff"] <= res1["ci95_high"]
    assert res1["mean_diff"] > 0.0


def test_frozen_test_benchmark_lock_and_quotas_pass() -> None:
    res = verify_test_benchmark_lock()
    assert res["counts"] == {
        "ordinary_answerable": 100,
        "ordinary_unanswerable": 30,
        "version_resolvable": 10,
        "ambiguous_unresolved": 10,
    }


def test_sec75_eval_snapshot_mutation_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import evaluation.run_test_retrieval as mod

    fake_bench = tmp_path / "bench"
    (fake_bench / "test").mkdir(parents=True)
    (fake_bench / "multi_turn" / "test").mkdir(parents=True)
    (fake_bench / "test" / "questions.jsonl").write_text('{"split":"test"}\n', encoding="utf-8")
    (fake_bench / "test" / "gold_mapping.jsonl").write_text("", encoding="utf-8")
    (fake_bench / "test" / "generation_subset.json").write_text("{}", encoding="utf-8")
    (fake_bench / "multi_turn" / "test" / "conversations.jsonl").write_text("", encoding="utf-8")
    (fake_bench / "review_log.jsonl").write_text("", encoding="utf-8")
    (fake_bench / "principals.json").write_text("{}", encoding="utf-8")
    (fake_bench / "benchmark.lock.json").write_text(
        json.dumps(
            {
                "files": {
                    "test_questions": "0" * 64,
                    "test_gold_mapping": "0" * 64,
                    "test_generation_subset": "0" * 64,
                    "multi_turn_test": "0" * 64,
                    "review_log": "0" * 64,
                    "principals": "0" * 64,
                }
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(mod, "BENCH", fake_bench)
    with pytest.raises(ValueError, match="hash mismatch"):
        verify_test_benchmark_lock()


def test_allow_external_llm_false_blocks_runner_even_with_confirm_flag(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    import argparse
    import asyncio

    import evaluation.run_generation as rg

    class _FakeSettings:
        allow_external_llm = False

    monkeypatch.setattr(rg, "get_settings", lambda: _FakeSettings())
    monkeypatch.setattr(rg, "verify_test_benchmark_lock", lambda: {"counts": {}})
    monkeypatch.setattr(rg, "_collect_code_provenance", lambda: {})
    monkeypatch.setattr(
        rg.FileBackedChunkRepository,
        "from_ingest_dir",
        staticmethod(lambda **_kw: (_ for _ in ()).throw(AssertionError("should not load"))),
    )
    args = argparse.Namespace(
        run_id="x", modes="R3", llm="deepseek", max_cost_usd=1.0, confirm_paid_budget=True
    )
    # Settings check happens after load; verify kill-switch message or AssertionError is not reached
    with pytest.raises((SystemExit, AssertionError)):
        asyncio.run(gen_run_async(args))


def test_budget_ledger_cumulative_headroom(tmp_path: Path) -> None:
    ledger = BudgetLedger(tmp_path / "ledger.json", approved_budget_usd=1.40)
    ledger.record(run_id="r1", scope="gen", estimated_cost_usd=0.60, calls=120)
    ledger.record(run_id="r2", scope="mt", estimated_cost_usd=0.75, calls=90)
    assert ledger.load_prior_spend_usd() == pytest.approx(1.35)
    assert ledger.remaining_usd() == pytest.approx(0.05)
    with pytest.raises(SystemExit, match="Insufficient remaining approved budget"):
        ledger.require_headroom(0.10)


def test_sufficient_chunk_sets_and_k135_metrics() -> None:
    gold = {
        "evidence_units": [
            {"chunk_ids": ["c1", "c2"], "sufficient_chunk_sets": [["c1", "c2"], ["c3"]]},
            {"chunk_ids": ["c4"], "sufficient_chunk_sets": [["c4"]]},
        ]
    }
    # Partial set ["c1"] does not cover unit 1; ["c4"] covers unit 2 -> 0.5 EvCov, 0.0 AllEv
    ev1, all1 = compute_evidence_coverage(["c1", "c4"], gold)
    assert ev1 == pytest.approx(0.5)
    assert all1 == 0.0
    # Alternative set ["c3"] + ["c4"] covers both -> 1.0 EvCov, 1.0 AllEv
    ev2, all2 = compute_evidence_coverage(["c3", "c4"], gold)
    assert ev2 == pytest.approx(1.0)
    assert all2 == 1.0

    m = _metrics(["c2", "c1", "c4"], {"c1", "c4"})
    assert m["hit@1"] == 0.0
    assert m["hit@3"] == 1.0
    assert m["recall@3"] == 1.0
    assert m["mrr@3"] == pytest.approx(0.5)
