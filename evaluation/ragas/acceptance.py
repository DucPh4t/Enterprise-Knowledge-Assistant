"""Metric-level acceptance recomputed from unchanged actual DEV captures and human labels."""

from __future__ import annotations

import json
from datetime import datetime

from .calibration import CRITERIA, annotation_maps, compare_dev
from .contracts import METRICS, MODEL, OFFICIAL, GlobalStopError
from .data import digest, read_rows
from .inputs import load_dev
from .sources import read_json, source, verify_official_files


def metric_gates(report):
    if report.get("criteria") != CRITERIA:
        raise GlobalStopError("Calibration thresholds changed")
    gates = {}
    for metric in METRICS:
        overall = report["metrics"][metric]
        conditions = {"pooled_existing_gates": overall["evidence_sufficient_for_human_review"]}
        for cohort in ("natural_generation", "synthetic_control"):
            row = report["cohorts"][cohort][metric]
            stats = row["comparison"]
            ok = (
                row["eligible_n"] > 0
                and row["uncompleted_eligible_n"] == 0
                and row["valid_n"] > 0
                and row["invalid_rate"] <= 0.10
                and row["evidence_sufficient_for_human_review"]
            )
            if metric in ("correctness", "faithfulness"):
                ok = ok and stats["mae"] <= 0.25
                if metric == "faithfulness":
                    ok = ok and stats["agreement_within_0_25"] >= 0.80
                elif cohort == "synthetic_control":
                    ok = ok and stats["all_classes_present"] and stats["macro_f1"] >= 0.70
            else:
                ok = (
                    ok
                    and not row["duplicate_prediction_conflicts"]
                    and row["annotation_expected_occurrences"] == row["annotated_occurrences"]
                    and all(
                        stats[k] is not None and stats[k] >= 0.80
                        for k in ("agreement", "f1", "macro_f1")
                    )
                )
            conditions[cohort] = bool(ok)
        if metric == "correctness":
            conditions["human_rubric_complete"] = report["rubric_human_review_complete"]
        if metric == "context_recall":
            conditions["references_complete"] = report["reference_human_review_complete"]
            conditions["claim_coverage_complete"] = report[
                "reference_claim_human_coverage_complete"
            ]
        passed = all(conditions.values())
        gates[metric] = {
            "passed": passed,
            "status": "PASS" if passed else "FAIL",
            "gates": conditions,
        }
    gates["context_precision"] = {
        "passed": False,
        "status": "UNRELIABLE",
        "test_execution": "NOT_RUN",
        "original_gate": report["metrics"]["context_precision"][
            "evidence_sufficient_for_human_review"
        ],
        "control_f1": report["cohorts"]["synthetic_control"]["context_precision"]["comparison"][
            "f1"
        ],
        "duplicate_prediction_conflicts": report["metrics"]["context_precision"][
            "duplicate_prediction_conflicts"
        ],
    }
    gates["answer_relevancy"] = {
        "passed": False,
        "status": "DIAGNOSTIC_DEV_ONLY",
        "test_execution": "NOT_RUN",
    }
    return gates


def actual_dev_labels(root):
    key = {r["blind_id"]: r["sample_id"] for r in read_json(source(root, "dev-human-key.json.gz"))}
    natural = {
        key[r["blind_id"]]: {
            "C": r["answer_correctness"],
            "F": r["faithfulness"],
            "reviewer": r["reviewer"],
            "reviewed_at": r["reviewed_at"],
            "source": "actual user chat grades, preserved",
        }
        for r in read_rows(source(root, "dev-human-scored.jsonl.gz"))
    }
    rows = [
        r
        for r in read_rows(source(root, "dev-annotations.jsonl.gz"))
        if r.get("human_confirmed") is True
    ]
    if len(rows) != 211:
        raise GlobalStopError("Actual DEV annotations incomplete")
    for r in rows:
        if not r.get("reviewer") or not r.get("reviewed_at"):
            raise GlobalStopError("Human attribution missing")
        datetime.fromisoformat(r["reviewed_at"])
    key = read_json(source(root, "dev-annotation-key.json.gz"))
    human, labels, rubrics, refs = annotation_maps({"rows": rows}, key, natural)
    labels.update(rubric_approved_cases=sorted(rubrics), reference_reviewed_cases=sorted(refs))
    return human, labels


def verify_selection(root, selection=None):
    verify_official_files(root)
    base = root / OFFICIAL
    selection = selection or json.loads((base / "dev/selection.json").read_text())
    if (
        selection.get("human_confirmed") is not True
        or selection.get("official_metrics") != list(METRICS)
        or selection.get("model") != MODEL
        or selection.get("criteria") != CRITERIA
    ):
        raise GlobalStopError("Human selection/criteria/judge changed")
    if not selection.get("reviewer") or not selection.get("reviewed_at"):
        raise GlobalStopError("Human selection attribution missing")
    datetime.fromisoformat(selection["reviewed_at"])
    cases = load_dev(root)
    recorded = json.loads((base / "dev/execution-protocol.json").read_text())
    human, labels = actual_dev_labels(root)
    snapshot = json.loads((base / "dev/labels.json").read_text())
    if snapshot["human"] != human or snapshot["labels"] != {
        k: v for k, v in labels.items() if k in snapshot["labels"]
    }:
        raise GlobalStopError("Canonical label materialization differs from actual human sources")
    observations = [
        r
        for r in json.loads((base / "dev/observations.json").read_text())
        if r["metric"] in METRICS
    ]
    computed = compare_dev(cases, observations, human, labels, recorded["protocol_hash"])
    original = json.loads((base / "dev/calibration-report.json").read_text())
    if original["criteria"] != CRITERIA or original["source_cases_sha256"] != digest(cases):
        raise GlobalStopError("DEV source/threshold binding changed")
    for metric in METRICS:
        if computed["metrics"][metric] != original["metrics"][metric]:
            raise GlobalStopError("Recomputed DEV metric differs: " + metric)
        for cohort in ("natural_generation", "synthetic_control"):
            if computed["cohorts"][cohort][metric] != original["cohorts"][cohort][metric]:
                raise GlobalStopError("DEV cohort differs")
    for metric in ("correctness", "faithfulness"):
        if computed["pairwise"][metric] != original["pairwise"][metric]:
            raise GlobalStopError("DEV discrimination gate differs")
    for field in (
        "rubric_human_review_complete",
        "reference_human_review_complete",
        "reference_claim_human_coverage_complete",
    ):
        if computed[field] is not True or computed[field] != original[field]:
            raise GlobalStopError("Human DEV review/coverage incomplete")
    gates = metric_gates(original)
    if not all(gates[m]["passed"] for m in METRICS):
        raise GlobalStopError("Selected metric failed DEV calibration")
    # Package/native implementation is checked against the original measured environment.
    from importlib.metadata import version
    from pathlib import Path

    import ragas.metrics.collections as native

    from .contracts import sha

    directory = Path(native.__file__).parent
    for rel, h in recorded["config"]["native_sources"].items():
        if sha(directory / rel) != h:
            raise GlobalStopError("Pinned native sources changed")
    for package, v in recorded["config"]["packages"].items():
        if version(package) != v:
            raise GlobalStopError("Pinned judge package changed: " + package)
    return {
        "status": "ACCEPTED_PER_METRIC",
        "metrics": gates,
        "original_dev_status": original["status"],
        "dev_protocol_hash": recorded["protocol_hash"],
        "selection_sha256": digest(selection),
        "primary_evaluation": "human",
        "supplementary_evaluation": "ragas",
        "provenance": "AI-assisted drafts/analysis; actual user-confirmed grades and acceptance",
    }
