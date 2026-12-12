import importlib
import json

import pytest


def test_packets_blind_deduplicated_and_original_grades_reused(v2_root, tmp_path):
    p = importlib.import_module("evaluation.ragas_v2.packets")
    from evaluation.ragas_v2.inputs import load_dev

    cases = load_dev(v2_root)
    manifest = p.build_packets(cases, "cfg", tmp_path / "review")
    assert manifest["counts"]["controls_cf"] == 24
    assert manifest["counts"]["context_precision"] <= 110
    assert manifest["occurrences"]["context_precision"] == 110
    for row in p.load_packet_rows(tmp_path / "review"):
        assert row["grade"] is None and row["reviewer"] is None
        assert not row["human_confirmed"]
        assert "case_id" not in row["payload"]
    key = json.loads((tmp_path / "review/key.json").read_text())
    assert key and all(k.startswith("B2-") for k in key)


def test_annotation_payload_cannot_be_changed_and_drafts_do_not_qualify(v2_root, tmp_path):
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.packets import (
        build_packets,
        load_packet_rows,
        validate_annotations,
    )

    build_packets(load_dev(v2_root), "cfg", tmp_path / "review")
    rows = load_packet_rows(tmp_path / "review")
    assert validate_annotations(rows, rows)["fully_reviewed_n"] == 0
    changed = [dict(r) for r in rows]
    changed[0]["payload"] = {"question": "tampered"}
    with pytest.raises(ValueError):
        validate_annotations(rows, changed)


def test_metric_specific_mae_confusion_f1_and_partial_denominators():
    c = importlib.import_module("evaluation.ragas_v2.calibration")
    assert c.binary_stats([0, 0, 1, 1], [0, 1, 0, 1]) == {
        "n": 4,
        "confusion": [[1, 1], [1, 1]],
        "agreement": 0.5,
        "precision": 0.5,
        "recall": 0.5,
        "f1": 0.5,
        "per_class_f1": [0.5, 0.5],
        "macro_f1": 0.5,
    }
    f = c.ordinal_stats([0, 1, 2], [0.0, 0.5, 1.0])
    assert f["mae"] == 0 and f["agreement_within_0_25"] == 1
    cc = c.correctness_stats([0, 1, 2], [0, 1, 2])
    assert cc["macro_f1"] == 1 and cc["confusion"] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    assert c.correctness_stats([2], [2])["all_classes_present"] is False


def test_no_unreviewed_metric_is_accepted(v2_root):
    from evaluation.ragas_v2.calibration import compare_dev
    from evaluation.ragas_v2.inputs import load_dev

    report = compare_dev(load_dev(v2_root), [], {}, {}, "cfg")
    assert report["human_review_confirmed"] is False
    assert report["status"] == "PENDING_HUMAN_CALIBRATION"
    assert all(m["mean"] is None for m in report["metrics"].values())
    assert report["metrics"]["answer_relevancy"]["role"] == "diagnostic"


def test_actual_old_dev_grades_are_loaded_read_only(v2_root):
    from evaluation.ragas_v2.calibration import natural_human

    before = (
        v2_root / "runs/phase7_ragas_dev_generation_v1/blind_dev_human_scored.jsonl"
    ).read_bytes()
    human = natural_human(v2_root)
    assert len(human) == 24 and human["R0:dev-027"]["C"] == 0
    assert (
        v2_root / "runs/phase7_ragas_dev_generation_v1/blind_dev_human_scored.jsonl"
    ).read_bytes() == before


def test_partial_labels_and_pooled_means_never_pass(v2_root):
    from evaluation.ragas_v2.calibration import compare_dev
    from evaluation.ragas_v2.inputs import load_dev

    base = load_dev(v2_root)[0]
    cases = [
        {
            **base,
            "case_id": str(i),
            "cohort": "synthetic_control" if i == 3 else "natural_generation",
        }
        for i in range(4)
    ]
    results = [
        dict(
            case_id=str(i),
            metric="correctness",
            cohort=c["cohort"],
            source_sha256=c["source_sha256"],
            completed=True,
            status="valid",
            value=(i % 3) / 2,
            raw_C=i % 3,
            intermediate=[
                dict(
                    attempt=1,
                    events=[dict(output=dict(score=(i % 3) * 2 + 1, feedback="unit"))],
                )
            ],
        )
        for i, c in enumerate(cases)
    ]
    human = {str(i): dict(C=i, F=2) for i in range(3)}
    report = compare_dev(cases, results, human, {}, "cfg")
    assert report["metrics"]["correctness"]["mean"] is None
    assert not report["metrics"]["correctness"]["evidence_sufficient_for_human_review"]


def test_ready_tag_and_arbitrary_source_do_not_unlock_test(tmp_path):
    from evaluation.ragas_v2.calibration import verify_calibration
    from evaluation.ragas_v2.contracts import sha

    (tmp_path / "file").write_text("not calibration inputs")
    report = tmp_path / "report.json"
    confirm = tmp_path / "confirm.json"
    report.write_text(
        json.dumps(
            dict(
                protocol_hash="cfg",
                status="READY_FOR_HUMAN_CALIBRATION_REVIEW",
                metrics={},
                input_files={"file": sha(tmp_path / "file")},
            )
        )
    )
    confirm.write_text(
        json.dumps(
            dict(
                human_review_confirmed=True,
                report_sha256=sha(report),
                reviewer="unit-test",
                reviewed_at="2026-12-12T00:00:00+00:00",
            )
        )
    )
    with pytest.raises(RuntimeError):
        verify_calibration(tmp_path, report, confirm, "cfg")


def test_review_key_and_observation_identity_are_source_bound(v2_root, tmp_path):
    from evaluation.ragas_v2.calibration import compare_dev
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.packets import build_packets, validate_review_directory

    cases = load_dev(v2_root)
    folder = tmp_path / "review"
    build_packets(cases, "cfg", folder)
    key = json.loads((folder / "key.json").read_text())
    first = next(iter(key))
    key[first]["targets"][0]["case_id"] = "forged"
    (folder / "key.json").write_text(json.dumps(key))
    with pytest.raises(ValueError):
        validate_review_directory(cases, "cfg", folder)
    with pytest.raises(ValueError):
        compare_dev(
            cases,
            [dict(case_id="forged", metric="faithfulness", status="valid", value=1)],
            {},
            {},
            "cfg",
        )


def test_recall_coverage_review_targets_valid_cases_at_ten_percent_invalid(v2_root):
    from evaluation.ragas_v2.calibration import compare_dev
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.packets import recall_key

    base = load_dev(v2_root)[0]
    cases = [{**base, "case_id": str(i)} for i in range(10)]
    rows = []
    labels = {
        "context_recall": {},
        "reference_coverage_cases": [str(i) for i in range(9)],
    }
    for i, c in enumerate(cases):
        output = dict(
            classifications=[
                dict(statement="unit-positive", attributed=1, reason="unit"),
                dict(statement="unit-negative", attributed=0, reason="unit"),
            ]
        )
        rows.append(
            dict(
                case_id=c["case_id"],
                cohort=c["cohort"],
                metric="context_recall",
                source_sha256=c["source_sha256"],
                completed=True,
                status="valid" if i < 9 else "invalid",
                value=0.5 if i < 9 else None,
                attempts=1 if i < 9 else 2,
                intermediate=[dict(attempt=1, events=[dict(output=output)])] if i < 9 else [],
            )
        )
        for claim in output["classifications"]:
            labels["context_recall"][recall_key(c, claim["statement"])] = claim["attributed"]
    report = compare_dev(cases, rows, {}, labels, "cfg")
    metric = report["metrics"]["context_recall"]
    assert metric["invalid_n"] == 1 and metric["invalid_rate"] == 0.10
    assert report["reference_claim_human_coverage_complete"] is True
    assert metric["evidence_sufficient_for_human_review"] is True
