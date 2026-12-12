from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from evaluation.ragas_contract import digest, read_rows

from .contracts import METRICS, GlobalStopError, sha
from .inputs import eligibility
from .packets import precision_key, recall_key

CRITERIA = dict(
    technical_invalid_rate_max=0.10,
    correctness_mae_max=0.25,
    correctness_macro_f1_min=0.70,
    faithfulness_mae_max=0.25,
    faithfulness_agreement_within_0_25_min=0.80,
    context_agreement_min=0.80,
    context_f1_min=0.80,
    context_macro_f1_min=0.80,
    relevance_role="diagnostic",
    quality_thresholds_status="PROPOSED_NEEDS_HUMAN_CONFIRMATION_NOT_SPEC_TARGETS",
)


def binary_stats(human, predicted):
    matrix = [[0, 0], [0, 0]]
    for h, p in zip(human, predicted, strict=True):
        if type(h) is not int or type(p) is not int or h not in (0, 1) or p not in (0, 1):
            raise ValueError("Binary labels required")
        matrix[h][p] += 1
    tn, fp = matrix[0]
    fn, tp = matrix[1]
    positive = 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None
    negative = 2 * tn / (2 * tn + fp + fn) if 2 * tn + fp + fn else None
    return dict(
        n=len(human),
        confusion=matrix,
        agreement=(tn + tp) / len(human) if human else None,
        precision=tp / (tp + fp) if tp + fp else None,
        recall=tp / (tp + fn) if tp + fn else None,
        f1=2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None,
        per_class_f1=[negative, positive],
        macro_f1=((negative or 0) + (positive or 0)) / 2 if human else None,
    )


def ordinal_stats(human, predicted):
    differences = [abs(h / 2 - p) for h, p in zip(human, predicted, strict=True)]
    return dict(
        n=len(human),
        mae=sum(differences) / len(human) if human else None,
        agreement_within_0_25=sum(d <= 0.25 for d in differences) / len(human) if human else None,
        human_classes=sorted(set(human)),
    )


def correctness_stats(human, predicted):
    matrix = [[0] * 3 for _ in range(3)]
    for h, p in zip(human, predicted, strict=True):
        if type(h) is not int or type(p) is not int or h not in (0, 1, 2) or p not in (0, 1, 2):
            raise ValueError("C0/1/2 required")
        matrix[h][p] += 1
    f1s = []
    for i in range(3):
        tp = matrix[i][i]
        denom = sum(matrix[i]) + sum(row[i] for row in matrix)
        f1s.append(2 * tp / denom if denom else None)
    return dict(
        **ordinal_stats(human, [p / 2 for p in predicted]),
        confusion=matrix,
        per_class_f1=f1s,
        macro_f1=sum(v or 0 for v in f1s) / 3 if human else None,
        all_classes_present=set(human) == {0, 1, 2},
        exact_agreement=sum(h == p for h, p in zip(human, predicted, strict=True)) / len(human)
        if human
        else None,
    )


def natural_human(root: Path):
    manifest = json.loads((root / "docs/results/ragas/dev-calibration-manifest.json").read_text())
    run = root / "runs/phase7_ragas_dev_generation_v1"
    for name in [
        "blind_dev_human_scored.jsonl",
        "blind_dev_key.json",
        "dev_human_review_events.jsonl",
    ]:
        p = run / name
        rel = str(p.relative_to(root))
        if sha(p) != manifest["artifacts"][rel]["sha256"]:
            raise GlobalStopError("Original24 human DEV grades changed")
    key = {
        k["blind_id"]: k["sample_id"] for k in json.loads((run / "blind_dev_key.json").read_text())
    }
    rows = read_rows(run / "blind_dev_human_scored.jsonl")
    return {
        key[r["blind_id"]]: dict(
            C=r["answer_correctness"],
            F=r["faithfulness"],
            reviewer=r["reviewer"],
            reviewed_at=r["reviewed_at"],
            source="actual user chat grades, preserved",
        )
        for r in rows
    }


def annotation_maps(audit, key, natural):
    human = dict(natural)
    labels = dict(context_precision={}, context_recall={}, relevance={})
    rubric_approved = set()
    reference_reviewed = set()
    for row in audit["rows"]:
        for target in key[row["item_id"]]["targets"]:
            kind = row["kind"]
            grade = row["grade"]
            cid = target["case_id"]
            if kind == "controls_cf":
                human[cid] = grade
            elif kind == "context_precision":
                labels["context_precision"][target["precision_key"]] = grade["useful"]
            elif kind == "recall_verdict":
                labels["context_recall"][target["recall_key"]] = grade["attributed"]
            elif kind == "relevance_optional":
                labels["relevance"][cid] = grade["R"]
            elif kind == "rubric" and grade["approved"]:
                rubric_approved.add(cid)
            elif kind == "reference_review" and grade["reference_confirmed"]:
                reference_reviewed.add(cid)
            elif kind == "reference_coverage" and grade["complete"]:
                labels.setdefault("reference_coverage_cases", []).append(cid)
    return human, labels, rubric_approved, reference_reviewed


def validate_observations(cases, observations):
    import math

    known = {c["case_id"]: c for c in cases}
    seen = set()
    for r in observations:
        k = (r.get("case_id"), r.get("metric"))
        if k in seen or k[0] not in known or k[1] not in METRICS:
            raise ValueError("Duplicate/unknown metric observation")
        seen.add(k)
        case = known[k[0]]
        if (
            r.get("source_sha256") != case["source_sha256"]
            or r.get("cohort") != case["cohort"]
            or r.get("completed") is not True
        ):
            raise ValueError("Observation identity/source/completion mismatch")
        eligible = eligibility(case, k[1])["eligible"]
        if r.get("status") not in ({"valid", "invalid"} if eligible else {"noncomparable"}):
            raise ValueError("Observation eligibility changed")
        if r["status"] != "valid":
            if r.get("value") is not None:
                raise ValueError("Invalid/noncomparable is not a quality score")
            continue
        value = r.get("value")
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("Invalid finite metric value")
        if not (-1.000001 if k[1] == "answer_relevancy" else 0) <= value <= 1.000001:
            raise ValueError("Metric value out of range")
        events = r.get("intermediate", [])
        if not events or not events[-1].get("events"):
            raise ValueError("Missing native intermediate evidence")
        events = events[-1]["events"]
        if k[1] == "correctness":
            raw = r.get("raw_C")
            if (
                type(raw) is not int
                or raw not in (0, 1, 2)
                or abs(value - raw / 2) > 1e-8
                or len(events) != 1
                or events[0]["output"]["score"] != raw * 2 + 1
            ):
                raise ValueError("Rubric scalar/evidence mismatch")
        elif k[1] == "context_precision":
            verdicts = [e["output"].get("verdict") for e in events]
            if len(verdicts) != len(case["contexts"]) or any(
                type(v) is not int or v not in (0, 1) for v in verdicts
            ):
                raise ValueError("Context verdict coverage mismatch")
            total = 0
            numerator = 0
            for i, v in enumerate(verdicts, 1):
                total += v
                if v:
                    numerator += total / i
            if abs(value - numerator / (total + 1e-10)) > 1e-7:
                raise ValueError("Precision value/evidence mismatch")
        elif k[1] == "context_recall":
            if len(events) != 1:
                raise ValueError("Recall call count mismatch")
            rows = events[0]["output"].get("classifications", [])
            if not rows or any(
                type(x.get("attributed")) is not int or x["attributed"] not in (0, 1) for x in rows
            ):
                raise ValueError("Recall evidence invalid")
            if abs(value - sum(x["attributed"] for x in rows) / len(rows)) > 1e-7:
                raise ValueError("Recall value/evidence mismatch")
        elif k[1] == "faithfulness":
            if len(events) != 2:
                raise ValueError("Faithfulness call count mismatch")
            statements = events[0]["output"].get("statements", [])
            verdicts = events[1]["output"].get("statements", [])
            if (
                not statements
                or [x.get("statement") for x in verdicts] != statements
                or any(
                    type(x.get("verdict")) is not int or x["verdict"] not in (0, 1)
                    for x in verdicts
                )
            ):
                raise ValueError("Faithfulness coverage mismatch")
            if abs(value - sum(x["verdict"] for x in verdicts) / len(verdicts)) > 1e-7:
                raise ValueError("Faithfulness value/evidence mismatch")
        elif len(events) != 3:
            raise ValueError("Relevancy generation count mismatch")


def compare_dev(cases, observations, human, labels, config_hash):
    validate_observations(cases, observations)
    results = {(r["case_id"], r["metric"]): r for r in observations}
    report = dict(
        status="PENDING_HUMAN_CALIBRATION",
        protocol_hash=config_hash,
        source_cases_sha256=digest(cases),
        human_review_confirmed=False,
        reviewer=None,
        reviewed_at=None,
        criteria=CRITERIA,
        metrics={},
        cohorts={},
        pairwise={},
        strata={},
        evidence_diagnostics=[],
    )

    def summary(selected, metric):
        eligible_cases = [c for c in selected if eligibility(c, metric)["eligible"]]
        rs = [
            results[c["case_id"], metric]
            for c in eligible_cases
            if (c["case_id"], metric) in results
        ]
        valid = [r for r in rs if r["status"] == "valid"]
        invalid = [r for r in rs if r["status"] == "invalid"]
        h = []
        pred = []
        comparisons = []
        expected = annotated = 0
        unique = {}
        conflicts = []
        for c in eligible_cases:
            r = results.get((c["case_id"], metric))
            if not r or r["status"] != "valid":
                continue
            if metric in ("faithfulness", "correctness"):
                field = "F" if metric == "faithfulness" else "C"
                grade = human.get(c["case_id"], {}).get(field)
                if type(grade) is int and grade in (0, 1, 2):
                    value = r["raw_C"] if metric == "correctness" else r["value"]
                    h.append(grade)
                    pred.append(value)
                    comparisons.append(
                        dict(
                            case_id=c["case_id"],
                            cohort=c["cohort"],
                            language=c["language"],
                            human=grade,
                            predicted=value,
                        )
                    )
            elif metric.startswith("context_"):
                events = r["intermediate"][-1]["events"]
                values = (
                    [(precision_key(c, i), e["output"]["verdict"]) for i, e in enumerate(events)]
                    if metric == "context_precision"
                    else [
                        (recall_key(c, x["statement"]), x["attributed"])
                        for e in events
                        for x in e["output"].get("classifications", [])
                    ]
                )
                for key, value in values:
                    expected += 1
                    if key in labels.get(metric, {}):
                        truth = labels[metric][key]
                        if type(truth) is not int or truth not in (0, 1):
                            raise ValueError("Invalid context human label")
                        annotated += 1
                        unique.setdefault(key, dict(human=truth, predictions=set()))[
                            "predictions"
                        ].add(value)
        if metric.startswith("context_"):
            for key, row in unique.items():
                if len(row["predictions"]) != 1:
                    conflicts.append(key)
                    continue
                h.append(row["human"])
                pred.append(next(iter(row["predictions"])))
        stats = (
            correctness_stats(h, pred)
            if metric == "correctness"
            else ordinal_stats(h, pred)
            if metric == "faithfulness"
            else binary_stats(h, pred)
            if metric.startswith("context_")
            else dict(n=0, note="Diagnostic; C/F labels are not relevance labels")
        )
        rate = len(invalid) / len(rs) if rs else None
        gate = (
            bool(eligible_cases)
            and len(rs) == len(eligible_cases)
            and rate is not None
            and rate <= 0.10
        )
        if metric in ("correctness", "faithfulness"):
            gate = gate and len(h) == len(valid) and bool(h)
            if h:
                gate = gate and stats["mae"] <= 0.25
                if metric == "faithfulness":
                    gate = gate and stats["agreement_within_0_25"] >= 0.80
        elif metric.startswith("context_"):
            gate = (
                gate
                and expected == annotated
                and not conflicts
                and bool(h)
                and set(h) == {0, 1}
                and stats["agreement"] >= 0.80
                and stats["f1"] is not None
                and stats["f1"] >= 0.80
                and stats["macro_f1"] >= 0.80
            )
        else:
            gate = False
        reliability = (
            "UNRELIABLE"
            if rate is not None and rate > 0.10
            else "NOT_RUN"
            if not rs
            else "INCOMPLETE"
            if len(rs) < len(eligible_cases)
            else "TECHNICALLY_VALID"
        )
        return dict(
            planned_n=len(selected),
            eligible_n=len(eligible_cases),
            completed_eligible_n=len(rs),
            uncompleted_eligible_n=len(eligible_cases) - len(rs),
            valid_n=len(valid),
            invalid_n=len(invalid),
            invalid_rate=rate,
            reliability=reliability,
            noncomparable_n=len(selected) - len(eligible_cases),
            mean=sum(r["value"] for r in valid) / len(valid) if valid else None,
            comparison=stats,
            comparison_rows=comparisons,
            annotation_expected_occurrences=expected,
            annotated_occurrences=annotated,
            unique_context_comparisons=len(unique),
            duplicate_prediction_conflicts=conflicts,
            evidence_sufficient_for_human_review=bool(gate),
            role="diagnostic" if metric == "answer_relevancy" else "secondary_candidate",
        )

    for metric in METRICS:
        overall = summary(cases, metric)
        overall["mean"] = None
        overall["mean_note"] = "Natural/control quality means are reported separately; never pooled"
        report["metrics"][metric] = overall
        for cohort in ("natural_generation", "synthetic_control"):
            selected = [c for c in cases if c["cohort"] == cohort]
            report["cohorts"].setdefault(cohort, {})[metric] = summary(selected, metric)
        if metric in ("correctness", "faithfulness"):
            synthetic = report["cohorts"]["synthetic_control"][metric]
            values = [x["human"] for x in synthetic["comparison_rows"]]
            overall["evidence_sufficient_for_human_review"] &= all(
                report["cohorts"][cohort][metric]["evidence_sufficient_for_human_review"]
                for cohort in ("natural_generation", "synthetic_control")
            )
            if metric == "correctness":
                overall["evidence_sufficient_for_human_review"] &= (
                    set(values) == {0, 1, 2}
                    and synthetic["comparison"]["macro_f1"] is not None
                    and synthetic["comparison"]["macro_f1"] >= 0.70
                )
            else:
                overall["evidence_sufficient_for_human_review"] &= {0, 2}.issubset(set(values))
    for dimension in ("language", "family", "dev_partition"):
        report["strata"][dimension] = {}
        for value in sorted({c.get(dimension, "unspecified") for c in cases}):
            report["strata"][dimension][value] = {}
            for cohort in ("natural_generation", "synthetic_control"):
                selected = [
                    c
                    for c in cases
                    if c.get(dimension, "unspecified") == value and c["cohort"] == cohort
                ]
                report["strata"][dimension][value][cohort] = {
                    m: summary(selected, m) for m in METRICS
                }
    for metric, field in [
        ("correctness", "C"),
        ("faithfulness", "F"),
        ("answer_relevancy", "R"),
    ]:
        pairs = []
        for c in cases:
            parent = c.get("parent_id")
            if not parent:
                continue
            values = (
                labels.get("relevance", {})
                if metric == "answer_relevancy"
                else {cid: row.get(field) for cid, row in human.items()}
            )
            hc = values.get(c["case_id"])
            hp = values.get(parent)
            a = results.get((c["case_id"], metric))
            b = results.get((parent, metric))
            if (
                type(hc) is int
                and type(hp) is int
                and hc < hp
                and a
                and b
                and a["status"] == b["status"] == "valid"
            ):
                pairs.append(
                    dict(
                        case_id=c["case_id"],
                        parent=parent,
                        mutation=c["mutation"],
                        expected_from_human=True,
                        gap=b["value"] - a["value"],
                    )
                )
        by_type = {}
        for mutation in sorted({p["mutation"] for p in pairs}):
            selected = [p for p in pairs if p["mutation"] == mutation]
            by_type[mutation] = dict(
                n=len(selected),
                strict_order_n=sum(p["gap"] > 0 for p in selected),
                ties_n=sum(p["gap"] == 0 for p in selected),
                inversions_n=sum(p["gap"] < 0 for p in selected),
            )
        report["pairwise"][metric] = dict(
            n=len(pairs),
            correct_order_n=sum(p["gap"] > 0 for p in pairs),
            ties_n=sum(p["gap"] == 0 for p in pairs),
            inversions_n=sum(p["gap"] < 0 for p in pairs),
            by_mutation=by_type,
            pairs=pairs,
        )
    for metric, required in {
        "faithfulness": {"hallucinated_addition": 5, "context_support_removed": 2},
        "correctness": {"partial_omission": 5, "wrong_numeric": 5},
    }.items():
        counts = report["pairwise"][metric]["by_mutation"]
        passed = all(counts.get(k, {}).get("strict_order_n", 0) >= n for k, n in required.items())
        report["metrics"][metric]["paired_discrimination_ready"] = passed
        report["metrics"][metric]["evidence_sufficient_for_human_review"] &= passed
    for c in cases:
        units = c.get("evidence_units", [])
        ids = set(c.get("context_chunk_ids", []))
        if units:
            covered = [any(set(s).issubset(ids) for s in e["sufficient_chunk_sets"]) for e in units]
            report["evidence_diagnostics"].append(
                dict(
                    case_id=c["case_id"],
                    cohort=c["cohort"],
                    scope="supplied context, not full retriever ranking",
                    required=len(units),
                    covered=sum(covered),
                    evidence_coverage=sum(covered) / len(units),
                    all_evidence=all(covered),
                )
            )
    approvals = set(labels.get("rubric_approved_cases", [])) == {c["case_id"] for c in cases}
    references = set(labels.get("reference_reviewed_cases", [])) == {
        c["case_id"] for c in cases if eligibility(c, "context_recall")["eligible"]
    }
    report["rubric_human_review_complete"] = approvals
    report["reference_human_review_complete"] = references
    # Invalid results have no extracted claims and therefore no COV packet.
    # They remain in the planned/invalid denominator, never in human coverage.
    valid_recall_cases = {
        r["case_id"]
        for r in observations
        if r["metric"] == "context_recall" and r["status"] == "valid"
    }
    coverage = bool(valid_recall_cases) and (
        set(labels.get("reference_coverage_cases", [])) == valid_recall_cases
    )
    report["reference_claim_human_coverage_complete"] = coverage
    report["metrics"]["context_recall"]["evidence_sufficient_for_human_review"] &= coverage
    if (
        approvals
        and references
        and all(
            report["metrics"][m]["evidence_sufficient_for_human_review"]
            for m in METRICS
            if m != "answer_relevancy"
        )
    ):
        report["status"] = "READY_FOR_HUMAN_CALIBRATION_REVIEW"
    return report


def verify_calibration(root, report_path, confirmation_path, protocol_hash):
    from evaluation.run_ragas_v2 import protocol

    from .inputs import load_dev
    from .packets import (
        load_packet_rows,
        preserve_prior_annotations,
        validate_annotations,
        validate_review_directory,
    )

    report = json.loads(report_path.read_text())
    confirmation = json.loads(confirmation_path.read_text())
    roles = report.get("source_roles", {})
    if set(roles) != {
        "protocol",
        "observations",
        "annotations",
        "pre_annotations",
        "review_manifest",
        "key",
        "checkpoint",
        "smoke",
        "quota",
        "judge_traces",
    }:
        raise GlobalStopError("Complete calibration source roles required")
    paths = {}
    for rel, h in report.get("input_files", {}).items():
        path = (root / rel).resolve()
        if not path.is_relative_to(root.resolve()) or sha(path) != h:
            raise GlobalStopError("Calibration source changed")
    for role, rel in roles.items():
        if rel not in report.get("input_files", {}):
            raise GlobalStopError("Missing source hash")
        paths[role] = root / rel
    cases = load_dev(root)
    recorded = json.loads(paths["protocol"].read_text())
    _, current = protocol(
        cases, json.loads(paths["smoke"].read_text()), recorded["config"]["model"]
    )
    if (
        current != protocol_hash
        or recorded["protocol_hash"] != current
        or report.get("protocol_hash") != current
    ):
        raise GlobalStopError("Calibration config differs from current pipeline")
    observations = json.loads(paths["observations"].read_text())
    checkpoint = json.loads(paths["checkpoint"].read_text())
    if sorted(checkpoint["results"].values(), key=lambda r: (r["case_id"], r["metric"])) != sorted(
        observations, key=lambda r: (r["case_id"], r["metric"])
    ):
        raise GlobalStopError("Result/checkpoint mismatch")
    directory = paths["review_manifest"].parent
    if paths["key"].resolve() != (directory / "key.json").resolve():
        raise GlobalStopError("Calibration key path mismatch")
    validate_review_directory(cases, current, directory, observations)
    audit = validate_annotations(load_packet_rows(directory), read_rows(paths["annotations"]))
    if sha(paths["pre_annotations"]) != recorded["annotation_sha256"]:
        raise GlobalStopError("Pre-judge human snapshot changed")
    if paths["pre_annotations"].resolve() != (root / recorded["annotation_path"]).resolve():
        raise GlobalStopError("Pre-judge annotation path mismatch")
    expected_execution = digest([current, sha(paths["pre_annotations"])])
    if (
        recorded["execution_hash"] != expected_execution
        or checkpoint["config_hash"] != expected_execution
    ):
        raise GlobalStopError("Execution/checkpoint hash mismatch")
    preserve_prior_annotations(read_rows(paths["pre_annotations"]), read_rows(paths["annotations"]))
    quota = json.loads(paths["quota"].read_text())
    if (
        quota["config_hash"] != expected_execution
        or quota.get("fatal_reason")
        or quota.get("bound_run_id") != paths["protocol"].parent.name
    ):
        raise GlobalStopError("Quota/run binding mismatch")
    if any(a["status"] != "recorded" for a in quota["attempts"]):
        raise GlobalStopError("Unresolved provider usage in accepted evidence")
    from evaluation.ragas_gateway import JUDGE_MODEL_IDENTITIES

    model = recorded["config"]["model"]
    returned_models = JUDGE_MODEL_IDENTITIES[model]

    traces = read_rows(paths["judge_traces"])
    if len(traces) != len(quota["attempts"]) or len(traces) < sum(
        len(r["intermediate"][-1]["events"]) for r in observations if r["status"] == "valid"
    ):
        raise GlobalStopError("Provider trace coverage mismatch")
    for trace, attempt in zip(traces, quota["attempts"], strict=True):
        if (
            trace["request"]["model"] != model
            or trace["response"]["model"] not in returned_models
            or trace["response"].get("usage") != attempt["usage"]
        ):
            raise GlobalStopError("Provider identity/usage trace mismatch")
    human, labels, rubrics, refs = annotation_maps(
        audit, json.loads(paths["key"].read_text()), natural_human(root)
    )
    labels.update(rubric_approved_cases=sorted(rubrics), reference_reviewed_cases=sorted(refs))
    recomputed = compare_dev(cases, observations, human, labels, current)
    for key in (
        "status",
        "metrics",
        "cohorts",
        "pairwise",
        "strata",
        "evidence_diagnostics",
        "source_cases_sha256",
        "rubric_human_review_complete",
        "reference_human_review_complete",
        "reference_claim_human_coverage_complete",
    ):
        if report.get(key) != recomputed[key]:
            raise GlobalStopError("Calibration report differs from source-bound recomputation")
    if recomputed["status"] != "READY_FOR_HUMAN_CALIBRATION_REVIEW":
        raise GlobalStopError("Calibration evidence is incomplete")
    if (
        confirmation.get("human_review_confirmed") is not True
        or confirmation.get("report_sha256") != sha(report_path)
        or not str(confirmation.get("reviewer") or "").strip()
        or not confirmation.get("reviewed_at")
    ):
        raise GlobalStopError("Explicit human calibration acceptance missing")
    datetime.fromisoformat(confirmation["reviewed_at"])
