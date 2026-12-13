"""Offline contracts; never evaluate real frozen TEST outputs."""

import copy
import importlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def test_metric_level_acceptance_keeps_cp_failure_visible():
    m = importlib.import_module("evaluation.ragas.acceptance")
    report = json.loads((ROOT / "docs/results/ragas/dev/calibration-report.json").read_text())
    accepted = m.metric_gates(report)
    assert accepted["correctness"]["passed"]
    assert accepted["faithfulness"]["passed"]
    assert accepted["context_recall"]["passed"]
    assert accepted["context_precision"]["status"] == "UNRELIABLE"
    assert report["status"] == "PENDING_HUMAN_CALIBRATION"
    assert report["cohorts"]["synthetic_control"]["context_precision"]["comparison"]["f1"] == 0.75


@pytest.mark.parametrize("mutation", ["threshold", "mae", "recall_cohort", "coverage", "rubric"])
def test_each_metric_gate_rejects_bad_calibration(mutation):
    m = importlib.import_module("evaluation.ragas.acceptance")
    report = json.loads((ROOT / "docs/results/ragas/dev/calibration-report.json").read_text())
    if mutation == "threshold":
        report["criteria"]["context_f1_min"] = 0.7
        with pytest.raises(RuntimeError):
            m.metric_gates(report)
        return
    if mutation == "mae":
        report["cohorts"]["natural_generation"]["correctness"]["comparison"]["mae"] = 0.26
        target = "correctness"
    elif mutation == "recall_cohort":
        report["cohorts"]["synthetic_control"]["context_recall"]["comparison"]["f1"] = 0.79
        target = "context_recall"
    elif mutation == "coverage":
        report["reference_claim_human_coverage_complete"] = False
        target = "context_recall"
    else:
        report["rubric_human_review_complete"] = False
        target = "correctness"
    assert not m.metric_gates(report)[target]["passed"]


def test_readiness_requires_separate_final_test_consent():
    m = importlib.import_module("evaluation.ragas.authorization")
    draft = m.approval_draft("cfg", "sources", "selection")
    assert draft["budget_approved"] is True
    assert draft["approved"] is False
    with pytest.raises(RuntimeError):
        m.validate_test_approval(draft, "cfg", "sources", "selection")
    approved = copy.deepcopy(draft)
    approved.update(
        approved=True,
        readiness_approved=True,
        egress_approved=True,
        reviewer="fixture-only",
        reviewed_at="2026-12-13T12:00:00+07:00",
    )
    m.validate_test_approval(approved, "cfg", "sources", "selection")
    for field, value in [
        ("scope_id", "new-scope-reset"),
        ("kind", "dev"),
        ("model", "ag/gpt-6-luna-medium"),
        ("metrics", ["context_precision"]),
        ("config_hash", "changed"),
        ("readiness_approved", False),
        ("provider", "paid"),
    ]:
        changed = {**approved, field: value}
        with pytest.raises(RuntimeError):
            m.validate_test_approval(changed, "cfg", "sources", "selection")


def test_test_checkpoint_seal_and_changed_config_fail_closed(tmp_path):
    m = importlib.import_module("evaluation.ragas.execution")
    directory = tmp_path / "run"
    with m.TestRunState(directory, "cfg") as store:
        store.data["failures"]["example"] = [{"attempt": 1, "reason": "unit"}]
        store.save()
    with pytest.raises(RuntimeError, match="config"):
        m.TestRunState(directory, "changed")
    checkpoint = directory / "checkpoint.json"
    changed = json.loads(checkpoint.read_text())
    changed["failures"] = {}
    checkpoint.write_text(json.dumps(changed))
    with pytest.raises(RuntimeError, match="integrity"):
        m.TestRunState(directory, "cfg")


def test_excluded_metric_is_blocked_before_judge(tmp_path):
    m = importlib.import_module("evaluation.ragas.execution")
    with pytest.raises(RuntimeError):
        m.validate_plan_metrics(["faithfulness", "context_precision", "correctness"])


def test_aggregates_keep_noncomparable_and_invalid_out_of_quality_means():
    m = importlib.import_module("evaluation.ragas.execution")
    cases = [
        {
            "case_id": "unit1",
            "mode": "R0",
            "answer_status": "answered",
            "expected_policy": "answer",
            "reference": "unit",
            "cohort": "natural_generation",
            "source_sha256": "s1",
        }
    ]
    # Native correctness raw1 is C0, never silently dropped from quality.
    rows = [
        {
            "case_id": "unit1",
            "cohort": "natural_generation",
            "metric": "correctness",
            "completed": True,
            "source_sha256": "s1",
            "status": "valid",
            "value": 0.0,
            "raw_C": 0,
            "intermediate": [
                {"attempt": 1, "events": [{"output": {"score": 1, "feedback": "unit"}}]}
            ],
        }
    ]
    result = m.summarize(cases, rows)
    assert result["correctness"]["R0"]["conditional_mean"] == 0.0
    assert result["faithfulness"]["R0"]["status"] == "INCOMPLETE"
    assert result["context_recall"]["R0"]["completed_n"] == 0


def test_post_run_comparison_keeps_human_primary_and_cr_without_invented_labels():
    m = importlib.import_module("evaluation.ragas.analysis")
    cases = [
        {
            "case_id": "u0",
            "mode": "R0",
            "question_id": "unit-q",
            "family": "unit-family",
        },
        {
            "case_id": "u3",
            "mode": "R3",
            "question_id": "unit-q",
            "family": "unit-family",
        },
    ]
    observations = [
        {"case_id": "u0", "metric": "correctness", "status": "valid", "value": 0},
        {"case_id": "u3", "metric": "correctness", "status": "valid", "value": 1},
        {"case_id": "u0", "metric": "context_recall", "status": "valid", "value": 1},
        {"case_id": "u3", "metric": "context_recall", "status": "valid", "value": 1},
    ]
    human = {"u0": {"answer_correctness": 0}, "u3": {"answer_correctness": 1}}
    result = m.compare_human(cases, observations, human)
    assert result["correctness"]["R3"]["mae"] == 0.5
    assert result["correctness"]["R3"]["disagreements"][0]["case_id"] == "u3"
    assert result["context_recall"]["status"] == "NO_TEST_HUMAN_CLAIM_LABELS"
    for c in cases:
        c.update(
            cohort="natural_generation",
            answer_status="answered",
            expected_policy="answer",
            reference="unit",
        )
    paired = m.paired_comparison(cases, observations)
    assert paired["correctness"]["paired_valid_n"] == 1
    assert paired["correctness"]["mean_delta_R3_minus_R0"] == 1.0
    assert paired["faithfulness"]["paired_valid_n"] == 0
    assert paired["faithfulness"]["paired_eligible_n"] == 1
