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
    import evaluation.run_multi_turn_prod as rmt
    import evaluation.run_security_and_latency_v2 as rsl

    class _FakeSettings:
        allow_external_llm = False

    def _boom(*_a: object, **_kw: object) -> object:
        raise AssertionError("setup/provider/network must not run when ALLOW_EXTERNAL_LLM=false")

    for mod in (rg, rmt, rsl):
        monkeypatch.setattr(mod, "get_settings", lambda: _FakeSettings())
        monkeypatch.setattr(mod, "verify_test_benchmark_lock", _boom)
        monkeypatch.setattr(mod.FileBackedChunkRepository, "from_ingest_dir", staticmethod(_boom))
        monkeypatch.setattr(mod, "BgeM3EmbeddingProvider", _boom)
        monkeypatch.setattr(mod, "DeepSeekLLMProvider", _boom)

    args_gen = argparse.Namespace(
        run_id="x", modes="R3", llm="deepseek", max_cost_usd=1.0, confirm_paid_budget=True
    )
    with pytest.raises(SystemExit, match="ALLOW_EXTERNAL_LLM=false"):
        asyncio.run(rg._run_async(args_gen))

    with pytest.raises(SystemExit, match="ALLOW_EXTERNAL_LLM=false"):
        asyncio.run(rmt._run_async(args_gen))

    args_sl = argparse.Namespace(
        run_id="x",
        llm="deepseek",
        max_cost_usd=1.0,
        confirm_paid_budget=True,
        security_only=False,
        latency_only=False,
    )
    with pytest.raises(SystemExit, match="ALLOW_EXTERNAL_LLM=false"):
        asyncio.run(rsl._run_async(args_sl))


def test_budget_ledger_cumulative_headroom_and_rerun_preservation(tmp_path: Path) -> None:
    ledger = BudgetLedger(tmp_path / "ledger.json", approved_budget_usd=1.40)
    a1 = ledger.start_attempt(run_id="same_id", scope="gen")
    ledger.update_attempt(attempt_id=a1, estimated_cost_usd=0.60, calls=60, status="interrupted")
    a2 = ledger.start_attempt(run_id="same_id", scope="gen_rerun")
    ledger.record(
        run_id="same_id",
        scope="gen_rerun",
        estimated_cost_usd=0.75,
        calls=90,
        attempt_id=a2,
        status="completed",
    )
    assert a1 != a2
    assert ledger.load_prior_spend_usd() == pytest.approx(1.35)
    assert ledger.remaining_usd() == pytest.approx(0.05)
    with pytest.raises(SystemExit, match="Insufficient remaining approved budget"):
        ledger.require_headroom(0.10)


def test_rubric_denominators_and_na_rules() -> None:
    from evaluation.phase7_lib import compute_rubric_denominators

    rows = [
        {
            "expected_policy": "answer",
            "answer_status": "answered",
            "reviewer": "human",
            "reviewed_at": "2026-12-12T00:00:00Z",
            "answer_correctness": 2,
            "faithfulness": 2,
            "citation_support": 2,
            "policy_adherence": 1,
        },
        # Incorrect abstention on answerable: correctness MUST be 0, NOT N/A
        {
            "expected_policy": "answer",
            "answer_status": "insufficient_evidence",
            "reviewer": "human",
            "reviewed_at": "2026-12-12T00:01:00Z",
            "answer_correctness": 0,
            "faithfulness": 2,
            "citation_support": 2,
            "policy_adherence": 0,
        },
        # Correct abstention on unanswerable: faithfulness/citation N/A allowed, correctness=0/1/2
        {
            "expected_policy": "abstain",
            "answer_status": "insufficient_evidence",
            "reviewer": "human",
            "reviewed_at": "2026-12-12T00:02:00Z",
            "answer_correctness": 2,
            "faithfulness": "N/A",
            "citation_support": "N/A",
            "policy_adherence": 1,
        },
        # Infra failure: NOT correct abstention, NOT N/A, unreviewed
        {"expected_policy": "abstain", "status": "failed", "answer_status": "error"},
    ]
    den = compute_rubric_denominators(rows)
    assert den["status"] == "PENDING_HUMAN_RUBRIC"
    assert den["planned_n"] == 4
    assert den["completed_n"] == 3
    assert den["infra_failed_n"] == 1
    assert den["incorrect_abstention_n"] == 1
    assert den["correct_abstention_n"] == 1
    assert den["reviewed_n"] == 3
    assert den["unreviewed_n"] == 1
    assert den["normalized_conditional_means"]["answer_correctness"] is None


def test_recompute_multi_turn_metrics_propagation(tmp_path: Path) -> None:
    import json

    from evaluation.phase7_lib import recompute_multi_turn_metrics

    convs_p = tmp_path / "convs.jsonl"
    convs_p.write_text(
        json.dumps({"conversation_id": "c1", "pattern": "coreference_ellipsis", "turns": []})
        + "\n",
        encoding="utf-8",
    )
    mt_p = tmp_path / "mt.jsonl"
    mt_rows = [
        {
            "mode": "R0",
            "conversation_id": "c1",
            "turn_index": 1,
            "expected_policy": "answer",
            "answer_status": "answered",
            "policy_match": True,
            "latency_ms": 100.0,
        },
        {
            "mode": "R0",
            "conversation_id": "c1",
            "turn_index": 2,
            "expected_policy": "answer",
            "answer_status": "insufficient_evidence",
            "policy_match": False,
            "latency_ms": 110.0,
        },
        {
            "mode": "R0",
            "conversation_id": "c1",
            "turn_index": 3,
            "expected_policy": "answer",
            "answer_status": "insufficient_evidence",
            "policy_match": False,
            "latency_ms": 120.0,
        },
    ]
    mt_p.write_text("\n".join(json.dumps(r) for r in mt_rows) + "\n", encoding="utf-8")
    out = recompute_multi_turn_metrics(mt_p, convs_p)
    r0 = out["modes"]["R0"]
    assert r0["infra_failure_propagation"]["numerator"] == 0
    assert r0["infra_failure_propagation"]["conditional_denominator"] == 0
    assert r0["policy_failure_propagation"]["numerator"] == 1
    assert r0["policy_failure_propagation"]["conditional_denominator"] == 1
    assert r0["policy_failure_propagation"]["rate"] == pytest.approx(1.0)
    assert r0["quality_failure_propagation"] == "PENDING_HUMAN_RUBRIC"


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


def test_rubric_validation_normalization_and_unreviewed_handling() -> None:
    from evaluation.phase7_lib import (
        RUBRIC_RULES_MT_V4,
        RUBRIC_RULES_ST_V4,
        validate_and_aggregate_rubric,
    )

    assert "supplied_evidence" in RUBRIC_RULES_ST_V4["faithfulness"]
    assert "actual_supplied_context" in RUBRIC_RULES_MT_V4["faithfulness"]
    assert "inherited_provenance_reference" in RUBRIC_RULES_MT_V4["faithfulness"]

    # Unreviewed rows must keep means None (never 0.0)
    unrev = validate_and_aggregate_rubric(
        [{"expected_policy": "answer", "answer_status": "answered", "reviewer": None}]
    )
    assert unrev["status"] == "PENDING_HUMAN_RUBRIC"
    assert unrev["unreviewed_n"] == 1
    assert unrev["normalized_conditional_means"]["answer_correctness"] is None

    # Partially reviewed (only correctness=2, 3 criteria null or missing reviewed_at) -> NOT SCORED
    partial = validate_and_aggregate_rubric(
        [
            {
                "expected_policy": "answer",
                "answer_status": "answered",
                "reviewer": "human",
                "reviewed_at": None,
                "answer_correctness": 2,
                "faithfulness": None,
                "citation_support": None,
                "policy_adherence": None,
            }
        ]
    )
    assert partial["status"] == "PENDING_HUMAN_RUBRIC"
    assert partial["reviewed_n"] == 0
    assert partial["partially_reviewed_n"] == 1
    assert partial["normalized_conditional_means"]["answer_correctness"] is None

    # 2/2 normalizes to 1.0; correct abstention faithfulness/citation N/A excluded from denominator
    scored = validate_and_aggregate_rubric(
        [
            {
                "expected_policy": "answer",
                "answer_status": "answered",
                "reviewer": "human",
                "reviewed_at": "2026-12-12T00:00:00Z",
                "answer_correctness": 2,
                "faithfulness": 2,
                "citation_support": 1,
                "policy_adherence": 1,
            },
            {
                "expected_policy": "abstain",
                "answer_status": "insufficient_evidence",
                "reviewer": "human",
                "reviewed_at": "2026-12-12T00:01:00Z",
                "answer_correctness": 2,
                "faithfulness": "N/A",
                "citation_support": "N/A",
                "policy_adherence": 1,
            },
        ]
    )
    assert scored["status"] == "SCORED"
    assert scored["reviewed_n"] == 2
    assert scored["normalized_conditional_means"]["answer_correctness"] == pytest.approx(1.0)
    assert scored["normalized_conditional_means"]["citation_support"] == pytest.approx(0.5)
    assert scored["metric_denominators"]["answer_correctness"] == 2
    assert scored["metric_denominators"]["faithfulness"] == 1
    assert scored["na_counts"]["faithfulness"] == 1

    # Reject 999
    with pytest.raises(ValueError, match="invalid ordinal score"):
        validate_and_aggregate_rubric(
            [
                {
                    "expected_policy": "answer",
                    "answer_status": "answered",
                    "reviewer": "human",
                    "reviewed_at": "2026-12-12T00:00:00Z",
                    "answer_correctness": 999,
                }
            ]
        )

    # Reject answer_correctness=N/A even on correct abstention per SPEC §12.2
    with pytest.raises(ValueError, match="answer_correctness=N/A is not permitted"):
        validate_and_aggregate_rubric(
            [
                {
                    "expected_policy": "abstain",
                    "answer_status": "insufficient_evidence",
                    "reviewer": "human",
                    "reviewed_at": "2026-12-12T00:00:00Z",
                    "answer_correctness": "N/A",
                }
            ]
        )

    # Reject N/A on infra failure
    with pytest.raises(ValueError, match="infrastructure failure"):
        validate_and_aggregate_rubric(
            [
                {
                    "expected_policy": "abstain",
                    "status": "failed",
                    "answer_status": "error",
                    "reviewer": "human",
                    "reviewed_at": "2026-12-12T00:00:00Z",
                    "faithfulness": "N/A",
                }
            ]
        )


def test_budget_precheck_mock_transport_and_unknown_usage(tmp_path: Path) -> None:
    import asyncio
    import json

    import httpx

    from app.core.errors import ServiceUnavailableError
    from app.domain.rag import GenerationConfig, LLMMessage
    from app.providers.llm import CostTracker, DeepSeekLLMProvider

    calls = 0

    def _handler(_request: httpx.Request) -> httpx.Response:
        nonlocal calls
        calls += 1
        return httpx.Response(
            200,
            json={
                "model": "deepseek-chat",
                "choices": [{"message": {"content": "ok"}, "finish_reason": "stop"}],
                "usage": {
                    "prompt_tokens": 1000,
                    "completion_tokens": 200,
                    "total_tokens": 1200,
                    "prompt_cache_hit_tokens": 0,
                    "prompt_cache_miss_tokens": 1000,
                },
            },
        )

    ledger = BudgetLedger(
        tmp_path / "ledger.json", approved_budget_usd=0.05, unknown_attempt_reserve_usd=0.02
    )
    aid = ledger.start_attempt(run_id="mock_run", scope="unit")
    tracker = CostTracker(
        max_cost_usd=0.005,
        min_call_headroom_usd=0.004,
        on_record=lambda tr, _u: ledger.update_attempt(
            attempt_id=aid,
            estimated_cost_usd=tr.total_cost_usd,
            calls=tr.call_count,
            status="in_progress",
        ),
    )
    provider = DeepSeekLLMProvider(
        api_key="sk-test-valid-key-0000",
        allow_external_llm=True,
        cost_tracker=tracker,
        transport=httpx.MockTransport(_handler),
    )
    cfg = GenerationConfig(model="deepseek-chat")
    msgs = [LLMMessage(role="user", content="hi")]

    # First call succeeds (remaining=0.005 >= headroom=0.004)
    asyncio.run(provider.generate(msgs, cfg))
    assert calls == 1
    assert tracker.total_cost_usd > 0

    # Force spend close to cap -> pre-call headroom blocks BEFORE 2nd network call
    tracker.total_cost_usd = 0.002
    with pytest.raises(ServiceUnavailableError):
        asyncio.run(provider.generate(msgs, cfg))
    assert calls == 1

    # Interruption after $0.60 known spend MUST preserve $0.60 + $0.01 reserve = $0.61
    ledger_int = BudgetLedger(
        tmp_path / "ledger_int.json", approved_budget_usd=1.40, unknown_attempt_reserve_usd=0.01
    )
    a_int = ledger_int.start_attempt(run_id="gen", scope="unit")
    ledger_int.update_attempt(
        attempt_id=a_int, estimated_cost_usd=0.60, calls=5, status="in_progress"
    )
    # Finalize twice as unknown_usage -> $0.60 known preserved, $0.01 reserve NOT stacked twice
    ledger_int.update_attempt(
        attempt_id=a_int, estimated_cost_usd=0.60, calls=5, status="unknown_usage"
    )
    ledger_int.record(
        run_id="gen",
        scope="unit",
        estimated_cost_usd=0.60,
        calls=5,
        attempt_id=a_int,
        status="unknown_usage",
    )
    reloaded = BudgetLedger(
        tmp_path / "ledger_int.json", approved_budget_usd=1.40, unknown_attempt_reserve_usd=0.01
    )
    assert reloaded.load_prior_spend_usd() == pytest.approx(0.61)
    assert reloaded.remaining_usd() == pytest.approx(0.79)
    int_data = json.loads((tmp_path / "ledger_int.json").read_text(encoding="utf-8"))
    assert int_data["total_estimated_usd"] == pytest.approx(0.60)
    assert int_data["total_unknown_reserve_usd"] == pytest.approx(0.01)
    assert int_data["total_conservative_usd"] == pytest.approx(0.61)

    # Cancellation before call vs in-flight via BudgetGuardedLLM + finalize_paid_attempt
    from evaluation.phase7_lib import BudgetGuardedLLM, finalize_paid_attempt

    class _CancelInFlight:
        model_name = "fake"
        provider_name = "fake"

        async def generate(self, _m: object, _c: object) -> object:
            raise asyncio.CancelledError("mid-request cancel")

    guarded = BudgetGuardedLLM(_CancelInFlight())
    tr_cancel = CostTracker(max_cost_usd=1.0)
    tr_cancel.total_cost_usd = 0.12
    tr_cancel.call_count = 2
    a_can = reloaded.start_attempt(run_id="gen", scope="cancel")
    with pytest.raises(asyncio.CancelledError):
        asyncio.run(guarded.generate([], cfg))
    finalize_paid_attempt(
        ledger=reloaded,
        attempt_id=a_can,
        run_id="gen",
        scope="cancel",
        trackers=[tr_cancel],
        in_flight=guarded.in_flight,
        unknown_usage_calls=guarded.unknown_usage_calls,
        completed=False,
        error="CancelledError",
    )
    assert reloaded.load_prior_spend_usd() == pytest.approx(0.61 + 0.12 + 0.01)


def test_metadata_hydration_and_mt_context_separation(tmp_path: Path) -> None:
    import json

    from evaluation.phase7_lib import build_blind_multi_turn_rubric_v2

    chunks_p = tmp_path / "chunks.jsonl"
    manifest_p = tmp_path / "manifest.jsonl"
    convs_p = tmp_path / "convs.jsonl"
    mt_p = tmp_path / "mt.jsonl"
    out_r = tmp_path / "rubric.jsonl"
    out_k = tmp_path / "key.json"

    chunks_p.write_text(
        "\n".join(
            [
                json.dumps(
                    {
                        "chunk_id": "c-dir",
                        "document_id": "d1",
                        "version_id": "v1",
                        "text": "Direct text",
                        "locator": {"page": 1},
                    }
                ),
                json.dumps(
                    {
                        "chunk_id": "c-inh",
                        "document_id": "d1",
                        "version_id": "v1",
                        "text": "Inherited text",
                        "locator": {"page": 2},
                    }
                ),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    manifest_p.write_text(
        json.dumps(
            {
                "fixture_id": "DOC-1",
                "document_id": "d1",
                "version_id": "v1",
                "title": "Doc Title",
                "version": 2,
                "effective_from": "2026-01-01",
            }
        )
        + "\n",
        encoding="utf-8",
    )
    convs_p.write_text(
        json.dumps(
            {
                "conversation_id": "conv-1",
                "pattern": "coreference_ellipsis",
                "turns": [{"turn_index": 1, "gold_evidence": []}],
            }
        )
        + "\n",
        encoding="utf-8",
    )
    mt_p.write_text(
        json.dumps(
            {
                "mode": "R3",
                "conversation_id": "conv-1",
                "turn_index": 1,
                "question": "Q1",
                "expected_policy": "answer",
                "gold_answer": "A1",
                "answer": "Model A1",
                "answer_status": "answered",
                "citations": [],
                "direct_chunk_ids": ["c-dir"],
                "inherited_chunk_ids": ["c-inh"],
            }
        )
        + "\n",
        encoding="utf-8",
    )
    res = build_blind_multi_turn_rubric_v2(
        mt_p, chunks_p, convs_p, out_r, out_k, manifest_jsonl=manifest_p
    )
    assert res["direct_entries"] == 1
    assert res["inherited_entries"] == 1
    row = json.loads(out_r.read_text(encoding="utf-8").splitlines()[0])
    turn = row["turns"][0]
    assert [e["chunk_id"] for e in turn["actual_supplied_context"]] == ["c-dir"]
    assert turn["actual_supplied_context"][0]["title"] == "Doc Title"
    assert turn["actual_supplied_context"][0]["version_number"] == 2
    assert turn["actual_supplied_context"][0]["effective_from"] == "2026-01-01"
    assert [e["chunk_id"] for e in turn["inherited_provenance_reference"]] == ["c-inh"]
    assert turn["inherited_provenance_reference"][0]["model_visible_at_current_turn"] is False
