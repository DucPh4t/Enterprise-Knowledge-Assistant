"""Post-run descriptions only: no acceptance threshold, configuration selection or regrading."""

from __future__ import annotations

import random

from evaluation.ragas.inputs import eligibility

from .contracts import METRICS


def compare_human(cases, observations, human):
    by = {c["case_id"]: c for c in cases}
    output = {}
    for metric, field in (
        ("correctness", "answer_correctness"),
        ("faithfulness", "faithfulness"),
    ):
        output[metric] = {}
        for mode in ("R0", "R3"):
            comparisons = []
            for row in observations:
                if (
                    row["metric"] != metric
                    or row["status"] != "valid"
                    or by[row["case_id"]]["mode"] != mode
                ):
                    continue
                grade = human.get(row["case_id"], {}).get(field)
                if type(grade) is not int or grade not in (0, 1, 2):
                    continue
                gap = abs(row["value"] - grade / 2)
                comparisons.append(
                    {
                        "case_id": row["case_id"],
                        "human_raw": grade,
                        "human_normalized": grade / 2,
                        "judge": row["value"],
                        "abs_difference": gap,
                    }
                )
            output[metric][mode] = {
                "comparable_n": len(comparisons),
                "mae": sum(x["abs_difference"] for x in comparisons) / len(comparisons)
                if comparisons
                else None,
                "exact_agreement": sum(x["abs_difference"] < 1e-8 for x in comparisons)
                / len(comparisons)
                if comparisons
                else None,
                "disagreements": [x for x in comparisons if x["abs_difference"] >= 1e-8],
                "comparisons": comparisons,
                "role": "secondary_descriptive_human_remains_primary",
            }
    output["context_recall"] = {
        "status": "NO_TEST_HUMAN_CLAIM_LABELS",
        "human_comparable_n": 0,
        "note": "Original human C/F grades are not reference-claim attribution labels",
    }
    return output


def paired_comparison(cases, observations):
    result = {}
    rows = {(r["case_id"], r["metric"]): r for r in observations}
    grouped = {}
    for c in cases:
        grouped.setdefault(c["question_id"], {})[c["mode"]] = c
    for metric in METRICS:
        clusters = {}
        pairs = []
        paired_eligible = 0
        for qid, modes in grouped.items():
            if set(modes) != {"R0", "R3"}:
                continue
            if all(eligibility(modes[m], metric)["eligible"] for m in ("R0", "R3")):
                paired_eligible += 1
            a, b = (rows.get((modes[m]["case_id"], metric)) for m in ("R0", "R3"))
            if not a or not b or a["status"] != "valid" or b["status"] != "valid":
                continue
            delta = b["value"] - a["value"]
            clusters.setdefault(modes["R0"]["family"], []).append(delta)
            pairs.append(
                {
                    "question_id": qid,
                    "fact_family": modes["R0"]["family"],
                    "delta": delta,
                }
            )
        samples = []
        if clusters:
            rng = random.Random(42)  # noqa: S311 - reproducible bootstrap, not security randomness
            names = sorted(clusters)
            for _ in range(1000):
                values = [v for name in rng.choices(names, k=len(names)) for v in clusters[name]]
                samples.append(sum(values) / len(values))
            samples.sort()

        def percentile(q, samples=samples):
            pos = (len(samples) - 1) * q
            lo = int(pos)
            return samples[lo] + (samples[min(lo + 1, len(samples) - 1)] - samples[lo]) * (pos - lo)

        result[metric] = {
            "planned_question_pairs": len(grouped),
            "paired_valid_n": len(pairs),
            "paired_eligible_n": paired_eligible,
            "fact_family_clusters": len(clusters),
            "mean_delta_R3_minus_R0": sum(p["delta"] for p in pairs) / len(pairs)
            if pairs
            else None,
            "ci95": [percentile(0.025), percentile(0.975)] if samples else None,
            "resamples": 1000,
            "seed": 42,
            "unit": "fact_family",
            "pairs": pairs,
            "interpretation": (
                "Descriptive; small cluster counts and "
                "conditional paired eligibility limit inference"
            ),
        }
    return result
