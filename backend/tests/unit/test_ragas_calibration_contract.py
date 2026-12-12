"""No network: dev-only calibration, abstention denominators and quota safety."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


def contract():
    assert importlib.util.find_spec("evaluation.ragas_contract"), "Ragas contract missing"
    return importlib.import_module("evaluation.ragas_contract")


@pytest.fixture()
def frozen_root(tmp_path):
    """A clean CI checkout has bundles, not ignored local runs/chunks."""
    import shutil
    import tarfile

    root = tmp_path / "frozen"
    root.mkdir()
    shutil.copytree(ROOT / "data/benchmark", root / "data/benchmark")
    (root / "data/synthetic").mkdir(parents=True)
    shutil.copy(ROOT / "data/synthetic/corpus.lock.json", root / "data/synthetic/corpus.lock.json")
    (root / "docs/results").mkdir(parents=True)
    shutil.copy(
        ROOT / "docs/results/phase7-artifacts-manifest.json",
        root / "docs/results/phase7-artifacts-manifest.json",
    )
    for name in ("phase7-review-bundle.tar.gz", "phase7-a07-supplement-bundle.tar.gz"):
        with tarfile.open(ROOT / "docs/results" / name) as archive:
            archive.extractall(root, filter="data")
    return root


def test_pilot_is_selected_from_frozen_dev_metadata_only():
    plan = contract().prepare_dev_plan(ROOT)
    assert plan["split"] == "dev" and plan["planned_outputs"] == 24
    assert len(set(plan["question_ids"])) == 12
    assert all(q.startswith("dev-") for q in plan["question_ids"])
    assert plan["modes"] == ["R0", "R3"]


@pytest.mark.parametrize(
    "status,policy,expected",
    [
        ("answered", "answer", "eligible"),
        ("insufficient_evidence", "abstain", "correct_abstention_na"),
        ("insufficient_evidence", "answer", "incorrect_abstention"),
        ("error", "answer", "infra_failure"),
        ("answered", "abstain", "false_answer_no_reference"),
    ],
)
def test_native_metrics_do_not_turn_abstention_or_errors_into_zero(status, policy, expected):
    assert contract().disposition({"answer_status": status, "expected_policy": policy}) == expected


def test_invalid_metrics_stay_null_and_more_than_ten_percent_is_unreliable():
    records = [
        dict(
            sample_id=f"s{i}",
            metric="faithfulness",
            disposition="eligible",
            score=1.0 if i < 8 else None,
        )
        for i in range(10)
    ]
    result = contract().aggregate(records, {})["faithfulness"]
    assert result["invalid_n"] == 2 and result["valid_n"] == 8
    assert result["conditional_mean"] == 1 and result["status"] == "UNRELIABLE"
    assert result["human_mae"] is None


def test_calibration_requires_dev_human_identity_and_exact_judge_config():
    mod = contract()
    artifact = dict(
        split="test",
        judge_config_sha256="cfg",
        human_review_confirmed=True,
        reviewer="user",
        reviewed_at="2026-12-12T18:00:00+07:00",
        metrics={"faithfulness": {"status": "READY_FOR_HUMAN_COMPARISON"}},
    )
    with pytest.raises(ValueError, match="DEV"):
        mod.require_calibration(artifact, "cfg")
    artifact["split"] = "dev"
    with pytest.raises(ValueError):
        mod.require_calibration(artifact, "changed")
    artifact["human_review_confirmed"] = False
    with pytest.raises(ValueError):
        mod.require_calibration(artifact, "cfg")


def test_quota_reserves_unknown_calls_and_stops_before_next_dispatch(tmp_path):
    assert importlib.util.find_spec("evaluation.ragas_gateway"), "Gateway quota guard missing"
    mod = importlib.import_module("evaluation.ragas_gateway")
    path = tmp_path / "ledger.json"
    quota = mod.QuotaLedger(path, max_requests=1, max_input_units=10000, max_output_tokens=2048)
    quota.begin({"model": "ag/gemini-4-hydrogen-medium", "messages": [], "max_tokens": 2048})
    saved = json.loads(path.read_text())
    assert saved["attempts"][0]["status"] == "in_flight"
    with pytest.raises(RuntimeError):
        quota.begin({"model": "ag/gemini-4-hydrogen-medium", "messages": [], "max_tokens": 2048})
    quota.finish(None)
    assert json.loads(path.read_text())["attempts"][0]["status"] == "unknown_usage"
    assert quota.output_units == 2048


def test_dev_selector_cannot_change_test_subset_default():
    mod = importlib.import_module("evaluation.run_generation")
    assert hasattr(mod, "select_generation_rows"), "Frozen DEV selector missing"
    dev, split, _ = mod.select_generation_rows(ROOT, dev_pilot=True)
    test, test_split, _ = mod.select_generation_rows(ROOT, dev_pilot=False)
    assert split == "dev" and len(dev) == 12
    assert test_split == "test" and len(test) == 60
    assert all(row["id"].startswith("dev-") for row in dev)
    assert all(row["id"].startswith("test-") for row in test)


def test_gateway_model_mismatch_is_fatal_and_credentials_never_enter_trace(tmp_path):
    import asyncio

    import httpx

    mod = importlib.import_module("evaluation.ragas_gateway")
    ledger = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=4096
    )
    trace = tmp_path / "trace.jsonl"
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(
            200,
            json={"model": "deepseek-chat", "usage": {"prompt_tokens": 10, "completion_tokens": 2}},
        )

    async def check():
        transport = mod.GuardedTransport(
            httpx.MockTransport(handler), ledger, trace, confirmed=True, allowed=True
        )
        async with httpx.AsyncClient(transport=transport) as client:
            for _ in range(2):
                with pytest.raises(RuntimeError):
                    await client.post(
                        mod.BASE_URL + "/chat/completions",
                        headers={"Authorization": "Bearer secret-test-key"},
                        json={"model": mod.MODEL, "max_tokens": 100, "messages": []},
                    )

    asyncio.run(check())
    assert len(calls) == 1
    assert "secret-test-key" not in trace.read_text()


def test_gateway_counts_separately_reported_reasoning_before_next_dispatch(tmp_path):
    mod = importlib.import_module("evaluation.ragas_gateway")
    quota = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=800
    )
    quota.begin({"messages": [], "max_tokens": 800})
    quota.finish(
        {
            "model": mod.MODEL,
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 134,
                "completion_tokens_details": {"reasoning_tokens": 611},
            },
        }
    )
    assert quota.output_units == 745
    assert json.loads(quota.path.read_text())["output_units"] == 745
    with pytest.raises(RuntimeError, match="Quota exhausted"):
        quota.begin({"messages": [], "max_tokens": 100})
    assert len(quota.attempts) == 1


@pytest.mark.parametrize("reasoning", [-1, "611", True])
def test_gateway_malformed_reasoning_usage_is_unknown_and_blocks(tmp_path, reasoning):
    mod = importlib.import_module("evaluation.ragas_gateway")
    quota = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=4096
    )
    quota.begin({"messages": [], "max_tokens": 2048})
    quota.finish(
        {
            "model": mod.MODEL,
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 134,
                "completion_tokens_details": {"reasoning_tokens": reasoning},
            },
        }
    )
    assert quota.attempts[0]["status"] == "unknown_usage"
    assert quota.output_units == 2048
    with pytest.raises(RuntimeError, match="unresolved previous usage"):
        quota.begin({"messages": [], "max_tokens": 100})


def test_judge_never_dispatches_when_external_judge_disabled(tmp_path):
    import asyncio

    import httpx

    mod = importlib.import_module("evaluation.ragas_gateway")
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={})

    async def check():
        quota = mod.QuotaLedger(
            tmp_path / "q.json", max_requests=10, max_input_units=10000, max_output_tokens=2048
        )
        transport = mod.GuardedTransport(
            httpx.MockTransport(handler), quota, tmp_path / "trace", confirmed=True, allowed=False
        )
        async with httpx.AsyncClient(transport=transport) as client:
            with pytest.raises(RuntimeError, match="ALLOW_EXTERNAL_JUDGE"):
                await client.post(
                    mod.BASE_URL + "/chat/completions",
                    json={"model": mod.MODEL, "messages": [], "max_tokens": 2048},
                )

    asyncio.run(check())
    assert not calls and not (tmp_path / "q.json").exists()


def test_live_dev_samples_cannot_substitute_gold_or_altered_question(frozen_root):
    mod = contract()
    assert hasattr(mod, "validate_dev_samples"), "DEV source validation missing"
    from evaluation.run_ragas import dev_cost_samples

    samples = dev_cost_samples(mod.prepare_dev_plan(frozen_root))
    with pytest.raises(ValueError, match="actual DeepSeek"):
        mod.validate_dev_samples(frozen_root, samples)
    samples[0].update(generator="deepseek", question_sha256="bogus", question="Changed question")
    with pytest.raises(ValueError):
        mod.validate_dev_samples(frozen_root, samples)


def test_judge_context_matches_production_evidence_metadata():
    from datetime import date
    from types import SimpleNamespace

    from app.generation.context import _format_evidence_block
    from app.ingestion.models import Locator

    mod = contract()
    assert hasattr(mod, "render_evidence"), "Generator-visible metadata must not be discarded"
    entry = dict(
        title="Policy",
        fixture_id="HR-001",
        version_number=2,
        effective_from="2026-01-01",
        text="12 days",
        locator=dict(
            page=2, line_start=3, line_end=5, paragraph_start=2, paragraph_end=2, section="Leave"
        ),
    )
    chunk = SimpleNamespace(
        **{**entry, "effective_from": date(2026, 1, 1), "locator": Locator(**entry["locator"])}
    )
    assert mod.render_evidence(entry, "S1") == _format_evidence_block("S1", chunk)


def test_test_human_scores_are_loaded_read_only_by_blind_id(frozen_root):
    mod = contract()
    assert hasattr(mod, "load_test_human"), "TEST judge-vs-human comparison is required"
    human = mod.load_test_human(frozen_root)
    assert len(human) == 120
    assert human["BLIND-ST-009"]["answer_correctness"] == 0
    records = [
        dict(
            sample_id="BLIND-ST-009",
            metric="factual_correctness",
            disposition="eligible",
            score=1.0,
        )
    ]
    assert mod.aggregate(records, human)["factual_correctness"]["human_mae"] == 1.0


def test_dev_capture_rejects_fake_generator_provenance(tmp_path):
    mod = contract()
    assert hasattr(mod, "validate_dev_capture"), "Captured generation binding missing"
    (tmp_path / "generation_summary.json").write_text(
        json.dumps({"llm_mode": "fake", "split": "dev"})
    )
    (tmp_path / "generation.jsonl").write_text("")
    with pytest.raises(ValueError, match="DeepSeek"):
        mod.validate_dev_capture(ROOT, tmp_path / "ragas_samples.jsonl", [])


def test_dev_capture_binds_answer_to_recorded_generation(tmp_path, frozen_root):
    mod = contract()
    plan = mod.prepare_dev_plan(frozen_root)
    questions = {q["id"]: q for q in mod.read_rows(ROOT / "data/benchmark/dev/questions.jsonl")}
    raw = [
        dict(
            mode=m,
            question_id=qid,
            question=questions[qid]["question"],
            gold_answer=questions[qid]["gold_answer"],
            expected_policy=questions[qid]["expected_policy"],
            answer="Insufficient evidence",
            answer_status="insufficient_evidence",
            supplied_chunk_ids=[],
            citations=[],
        )
        for m in plan["modes"]
        for qid in plan["question_ids"]
    ]
    (tmp_path / "generation.jsonl").write_text("\n".join(json.dumps(r) for r in raw))
    (tmp_path / "generation_summary.json").write_text(
        json.dumps(dict(llm_mode="deepseek", split="dev", code_provenance={"git_dirty": False}))
    )
    mod.export_dev_packets(frozen_root, tmp_path, raw, generator="deepseek")
    samples = mod.read_rows(tmp_path / "ragas_samples.jsonl")
    mod.validate_dev_capture(frozen_root, tmp_path / "ragas_samples.jsonl", samples)
    samples[0]["answer"] = questions[plan["question_ids"][0]]["gold_answer"]
    with pytest.raises(ValueError, match="captured generator"):
        mod.validate_dev_capture(frozen_root, tmp_path / "ragas_samples.jsonl", samples)


def test_dev_pilot_aborts_on_retired_generator_instead_of_trying_all_questions():
    from types import SimpleNamespace

    mod = importlib.import_module("evaluation.run_generation")
    assert hasattr(mod, "reject_unavailable_dev_generator"), "Paid DEV fail-fast guard missing"
    with pytest.raises(RuntimeError, match="preserved"):
        mod.reject_unavailable_dev_generator(SimpleNamespace(details={"upstream_status": 400}))
    # Transient problems retain the existing provider's bounded retry behavior.
    mod.reject_unavailable_dev_generator(SimpleNamespace(details={"upstream_status": 429}))


def test_dev_pilot_cost_ledger_does_not_mutate_accepted_phase7_ledger(tmp_path):
    mod = importlib.import_module("evaluation.run_generation")
    assert hasattr(mod, "generation_ledger"), "Ragas pilot needs a separate approved cost ledger"
    original = tmp_path / "runs/phase7_offline_analysis/budget_ledger.json"
    original.parent.mkdir(parents=True)
    original.write_text('{"accepted_snapshot":true}\n')
    ledger = mod.generation_ledger(tmp_path, dev_pilot=True)
    ledger.start_attempt(run_id="dev-example", scope="Ragas DEV generation")
    assert original.read_text() == '{"accepted_snapshot":true}\n'
    saved = json.loads((tmp_path / "runs/phase7_ragas/budget_ledger.json").read_text())
    assert saved["approved_budget_usd"] == 0.10
