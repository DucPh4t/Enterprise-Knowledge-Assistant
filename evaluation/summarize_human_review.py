"""Validate and summarize completed Phase 7 human reviews, entirely offline.

No inference, ingestion, retrieval, provider imports or score corrections occur here.
Run with ``backend/.venv/bin/python -m evaluation.summarize_human_review``.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np
from evaluation.phase7_lib import validate_and_aggregate_rubric

ROOT = Path(__file__).resolve().parents[1]
SCORES = ("answer_correctness", "faithfulness", "citation_support", "policy_adherence")
HUMAN_FIELDS = {*SCORES, "reviewer", "reviewed_at", "notes"}
STRICT_RULE = (
    "C=2, F=2, S=2, P=1; F/S=N/A accepted only for correct abstention; "
    "infrastructure failure is unsuccessful. Denominator includes every planned item."
)


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def unique_index(rows: list[dict[str, Any]], field: str) -> dict[str, dict[str, Any]]:
    out = {str(row[field]): row for row in rows}
    if len(out) != len(rows):
        raise ValueError(f"Duplicate {field}")
    return out


def immutable_content(value: Any, *, scoring_level: bool = True) -> Any:
    """Only actual rubric score fields are mutable, never nested model evidence."""
    if not isinstance(value, dict):
        return value
    return {
        key: ([immutable_content(t) for t in val] if key == "turns" else val)
        for key, val in value.items()
        if not (scoring_level and key in HUMAN_FIELDS)
    }


def validate_packet(
    scored: list[dict[str, Any]],
    originals: list[dict[str, Any]],
    keys: list[dict[str, Any]],
    events: list[dict[str, Any]],
    *,
    source_sha256: str,
    multi_turn: bool,
) -> list[dict[str, Any]]:
    """Require bijective key/packet/event coverage and immutable source content."""
    source = unique_index(originals, "blind_id")
    reviewed = unique_index(scored, "blind_id")
    key_index = unique_index(keys, "blind_id")
    if not (source.keys() == reviewed.keys() == key_index.keys()):
        raise ValueError("Packet/key/scored blind-ID coverage mismatch")
    logical = [(k["mode"], k["conversation_id" if multi_turn else "question_id"]) for k in keys]
    if len(set(logical)) != len(logical):
        raise ValueError("Nonbijective key: duplicate mode/item identity")
    event_index = {}
    for event in events:
        if event["source_sha256"] != source_sha256:
            raise ValueError("Review-event source SHA256 mismatch")
        if event["event"] != "human_scores_confirmed" or event["reviewer"] != "user":
            raise ValueError("Review event must be explicitly human confirmed")
        for grade in event["scores"]:
            identity = (
                grade["blind_id"],
                grade.get("turn_index") if multi_turn else None,
            )
            if identity in event_index:
                raise ValueError("Duplicate review-event grade")
            event_index[identity] = (grade, event)
    flattened = []
    for blind_id, current in reviewed.items():
        if immutable_content(current) != immutable_content(source[blind_id]):
            raise ValueError(f"Immutable packet content mismatch: {blind_id}")
        turns = current["turns"] if multi_turn else [current]
        if multi_turn and sorted(t["turn_index"] for t in turns) != [1, 2, 3]:
            raise ValueError(f"Expected exactly three unique turns: {blind_id}")
        for turn in turns:
            identity = (blind_id, turn["turn_index"] if multi_turn else None)
            if identity not in event_index:
                raise ValueError(f"Missing review-event grade: {identity}")
            grade, event = event_index.pop(identity)
            if any(grade.get(metric) != turn.get(metric) for metric in SCORES):
                raise ValueError(f"Review-event grade mismatch: {identity}")
            if (
                turn.get("reviewer") != event["reviewer"]
                or turn.get("reviewed_at") != event["recorded_at"]
            ):
                raise ValueError(f"Review-event attribution mismatch: {identity}")
            flattened.append({**turn, **key_index[blind_id]})
    if event_index:
        raise ValueError("Extra review-event grades outside packet")
    aggregate_rows(flattened)  # Refuse partial scores and illegal N/A before unblinding output.
    return flattened


def is_infra(row: dict[str, Any]) -> bool:
    return bool(
        row.get("is_infra_failure")
        or row.get("status") == "failed"
        or row.get("answer_status") == "error"
    )


def is_correct_abstention(row: dict[str, Any]) -> bool:
    return (
        not is_infra(row)
        and row.get("expected_policy") in ("abstain", "abstain_ambiguous")
        and row.get("answer_status") == "insufficient_evidence"
    )


def strict_success(row: dict[str, Any]) -> bool:
    return (
        not is_infra(row)
        and row["answer_correctness"] == 2
        and row["policy_adherence"] == 1
        and all(
            row[metric] == 2 or (row[metric] == "N/A" and is_correct_abstention(row))
            for metric in ("faithfulness", "citation_support")
        )
    )


def fraction(numerator: int, denominator: int) -> dict[str, Any]:
    return {
        "numerator": numerator,
        "denominator": denominator,
        "rate": round(numerator / denominator, 6) if denominator else None,
    }


def aggregate_rows(rows: list[dict[str, Any]]) -> dict[str, Any]:
    # Existing validator applies SPEC §12.2 score ranges and completion metadata rules.
    canonical = [{**r, "status": "failed"} if is_infra(r) else r for r in rows]
    result = validate_and_aggregate_rubric(canonical)
    if result["status"] != "SCORED":
        raise ValueError("Incomplete human rubric: all planned rows require complete human scores")
    result["strict_success"] = fraction(sum(strict_success(r) for r in rows), len(rows))
    result["quality_failed_n"] = len(rows) - result["strict_success"]["numerator"]
    result["policy_failure_n"] = sum(r["policy_adherence"] != 1 for r in rows)
    return result


def failure_propagation(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Adjacent-turn descriptive P(failure_t | failure_t-1), not a causal estimate."""
    aggregate_rows(rows)
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["conversation_id"]].append(row)
    rules = {
        "strict_quality": lambda r: not strict_success(r),
        "correctness_only": lambda r: r["answer_correctness"] < 2,
        "policy": lambda r: r["policy_adherence"] != 1,
        "infrastructure": is_infra,
    }
    result = {}
    for name, failed in rules.items():
        failures, recoveries = [], []
        for cid, turns in sorted(grouped.items()):
            turns = sorted(turns, key=lambda t: t["turn_index"])
            if [t["turn_index"] for t in turns] != [1, 2, 3]:
                raise ValueError("Propagation requires exactly turns 1, 2, 3 per conversation")
            for previous, current in itertools.pairwise(turns):
                if failed(previous):
                    example = {
                        "conversation_id": cid,
                        "blind_id": current["blind_id"],
                        "from_turn": previous["turn_index"],
                        "to_turn": current["turn_index"],
                        "previous_scores": {k: previous[k] for k in SCORES},
                        "current_scores": {k: current[k] for k in SCORES},
                    }
                    (failures if failed(current) else recoveries).append(example)
        denominator = len(failures) + len(recoveries)
        result[name] = {
            "numerator": len(failures),
            "conditional_denominator": denominator,
            "rate": round(len(failures) / denominator, 6) if denominator else None,
            "recovery_count": len(recoveries),
            "recovery_rate": round(len(recoveries) / denominator, 6) if denominator else None,
            "propagated_examples": failures,
            "recovery_examples": recoveries,
        }
    return result


def paired_bootstrap(
    r3: list[dict[str, Any]],
    r0: list[dict[str, Any]],
    *,
    n_boot: int = 1000,
    seed: int = 42,
) -> dict[str, Any]:
    """Paired percentile cluster bootstrap, weighted by eligible item counts.

    Inputs are normalized validated metrics; ``None`` represents legitimate N/A.
    Pair by identity before filtering N/A; never zip rows in presentation order.
    """
    a, b = unique_index(r3, "pair_id"), unique_index(r0, "pair_id")
    if a.keys() != b.keys():
        raise ValueError("Unmatched pair IDs between R3 and R0")
    clusters = defaultdict(list)
    pair_ids, excluded = [], []
    for pair_id in sorted(a):
        if a[pair_id]["cluster_id"] != b[pair_id]["cluster_id"]:
            raise ValueError(f"Cluster mismatch for pair {pair_id}")
        if a[pair_id]["value"] is None or b[pair_id]["value"] is None:
            excluded.append(pair_id)
            continue
        pair_ids.append(pair_id)
        clusters[a[pair_id]["cluster_id"]].append(a[pair_id]["value"] - b[pair_id]["value"])
    names = sorted(clusters)
    weights = np.array([len(clusters[name]) for name in names])
    sums = np.array([sum(clusters[name]) for name in names])
    observed = float(sums.sum() / weights.sum()) if names else None
    low = high = None
    if names:
        rng = np.random.default_rng(seed)
        indices = rng.integers(0, len(names), size=(n_boot, len(names)))
        samples = sums[indices].sum(axis=1) / weights[indices].sum(axis=1)
        low, high = (float(x) for x in np.percentile(samples, [2.5, 97.5]))
    return {
        "comparison": "R3 minus R0",
        "planned_pairs": len(a),
        "paired_n": len(pair_ids),
        "excluded_na_pairs": len(excluded),
        "excluded_na_pair_ids": excluded,
        "r3_na_n": sum(r["value"] is None for r in r3),
        "r0_na_n": sum(r["value"] is None for r in r0),
        "paired_ids": pair_ids,
        "n_clusters": len(names),
        "cluster_ids": names,
        "n_boot": n_boot,
        "seed": seed,
        "mean_diff": round(observed, 6) if observed is not None else None,
        "ci95_low": round(low, 6) if low is not None else None,
        "ci95_high": round(high, 6) if high is not None else None,
        "interpretation": "descriptive; few clusters; no significance or causal claim",
    }


def metric_value(row: dict[str, Any], metric: str) -> float | None:
    if metric == "strict_success":
        return float(strict_success(row))
    if row[metric] == "N/A":
        if metric not in (
            "faithfulness",
            "citation_support",
        ) or not is_correct_abstention(row):
            raise ValueError("Illegal N/A in paired metric")
        return None
    return float(row[metric]) / (1 if metric == "policy_adherence" else 2)


def bootstrap_metrics(rows: list[dict[str, Any]], *, multi_turn: bool) -> dict[str, Any]:
    results = {}
    for metric in (*SCORES, "strict_success"):
        by_mode = {mode: [] for mode in ("R0", "R3")}
        for row in rows:
            identity = (
                f"{row['conversation_id']}.{row['turn_index']}"
                if multi_turn
                else row["question_id"]
            )
            by_mode[row["mode"]].append(
                {
                    "pair_id": identity,
                    "cluster_id": row["conversation_id"] if multi_turn else row["fact_family"],
                    "value": metric_value(row, metric),
                }
            )
        results[metric] = paired_bootstrap(by_mode["R3"], by_mode["R0"])
    return results


def verify_locks(root: Path) -> dict[str, Any]:
    """Read/hash frozen inputs directly, without importing any live evaluation runner."""
    benchmark = root / "data/benchmark"
    lock_path = benchmark / "benchmark.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    paths = {
        "test_questions": "test/questions.jsonl",
        "test_gold_mapping": "test/gold_mapping.jsonl",
        "test_generation_subset": "test/generation_subset.json",
        "multi_turn_test": "multi_turn/test/conversations.jsonl",
        "review_log": "review_log.jsonl",
        "principals": "principals.json",
    }
    verified = {}
    for key, relative in paths.items():
        digest = sha256(benchmark / relative)
        if digest != lock["files"][key]:
            raise ValueError(f"Frozen benchmark hash mismatch: {key}")
        verified[key] = digest
    return {"benchmark_lock_sha256": sha256(lock_path), "verified_sha256": verified}


def build_summary(root: Path = ROOT) -> dict[str, Any]:
    locks = verify_locks(root)
    questions = unique_index(read_jsonl(root / "data/benchmark/test/questions.jsonl"), "id")
    subset = json.loads((root / "data/benchmark/test/generation_subset.json").read_text())
    conversations = unique_index(
        read_jsonl(root / "data/benchmark/multi_turn/test/conversations.jsonl"),
        "conversation_id",
    )
    provenance, groups = {}, {}
    for kind, folder in (
        ("single", "phase7_offline_analysis"),
        ("multi", "phase7_v2_multi_turn_prod"),
    ):
        paths = {
            "packet": root / f"runs/{folder}/blind_{kind}_turn_rubric_v4.jsonl",
            "key": root / f"runs/{folder}/blind_{kind}_turn_key_v4.json",
            "scored": root / f"runs/phase7_human_review/blind_{kind}_turn_rubric_v4_scored.jsonl",
            "events": root / f"runs/phase7_human_review/{kind}_turn_v4_review_events.jsonl",
        }
        provenance[kind] = {
            name: {"path": str(p.relative_to(root)), "sha256": sha256(p)}
            for name, p in paths.items()
        }
        rows = validate_packet(
            read_jsonl(paths["scored"]),
            read_jsonl(paths["packet"]),
            json.loads(paths["key"].read_text()),
            read_jsonl(paths["events"]),
            source_sha256=sha256(paths["packet"]),
            multi_turn=kind == "multi",
        )
        counts = Counter(r["mode"] for r in rows)
        if counts != {
            "R0": 60 if kind == "single" else 45,
            "R3": 60 if kind == "single" else 45,
        }:
            raise ValueError(f"Mode counts mismatch: {kind}: {counts}")
        for mode in ("R0", "R3"):
            actual_ids = {
                r["question_id" if kind == "single" else "conversation_id"]
                for r in rows
                if r["mode"] == mode
            }
            if actual_ids != (
                set(subset["question_ids"]) if kind == "single" else conversations.keys()
            ):
                raise ValueError(f"Frozen planned-ID coverage mismatch: {kind}, {mode}")
        for row in rows:
            if kind == "single":
                row["fact_family"] = questions[row["question_id"]]["fact_family"]
        groups[kind] = rows

    single = {
        mode: aggregate_rows([r for r in groups["single"] if r["mode"] == mode])
        for mode in ("R0", "R3")
    }
    multi = {}
    conversation_pairs = {mode: [] for mode in ("R0", "R3")}
    for mode in ("R0", "R3"):
        rows = [r for r in groups["multi"] if r["mode"] == mode]
        grouped = defaultdict(list)
        for row in rows:
            grouped[row["conversation_id"]].append(row)
        for cid, turns in sorted(grouped.items()):
            conversation_pairs[mode].append(
                {
                    "pair_id": cid,
                    "cluster_id": cid,
                    "value": float(all(strict_success(t) for t in turns)),
                }
            )
        successes = sum(int(p["value"]) for p in conversation_pairs[mode])
        multi[mode] = {
            "all_turns": aggregate_rows(rows),
            "followups": aggregate_rows([r for r in rows if r["turn_index"] > 1]),
            "conversations": fraction(successes, len(grouped)),
            "failure_propagation": failure_propagation(rows),
            "by_pattern": {
                pattern: aggregate_rows([r for r in rows if r["pattern"] == pattern])
                for pattern in sorted({r["pattern"] for r in rows})
            },
        }
    special = next(
        r for r in groups["multi"] if r["blind_id"] == "BLIND-MT-003" and r["turn_index"] == 3
    )
    return {
        "schema_version": 1,
        "status": "SCORED",
        "offline_only": True,
        "strict_success_rule": STRICT_RULE,
        "quality_failure_rule": "failure = not strict success; includes partial scores and errors",
        "correctness_sensitivity_rule": "failure = answer_correctness < 2",
        "propagation_definition": (
            "P(failure at current turn | failure at immediately previous turn); "
            "transitions 1→2 and 2→3 only; actual generated history; no causal claim"
        ),
        "frozen_locks": locks,
        "source_provenance": provenance,
        "rating_preservation": {"BLIND-MT-003.3": {k: special[k] for k in SCORES}},
        "single_turn": single,
        "multi_turn": multi,
        "paired_r3_minus_r0": {
            "single_turn": bootstrap_metrics(groups["single"], multi_turn=False),
            "multi_turn_all": bootstrap_metrics(groups["multi"], multi_turn=True),
            "multi_turn_followups": bootstrap_metrics(
                [r for r in groups["multi"] if r["turn_index"] > 1], multi_turn=True
            ),
            "multi_turn_conversation_strict_success": paired_bootstrap(
                conversation_pairs["R3"], conversation_pairs["R0"]
            ),
        },
        "limitations": [
            "Single human rater; agreement cannot be estimated.",
            "Mode IDs were blinded/randomized; scoring presentation included gold answer/evidence.",
            "Human rubric is primary; this is not an independent LLM judge evaluation.",
            (
                "Bootstrap intervals are descriptive with few clusters; "
                "metric N/A exclusions reported."
            ),
            (
                "Strict success and correctness-only sensitivity are explicit descriptive "
                "reporting rules, "
                "not a new SPEC release gate; no test-set inference or configuration tuning."
            ),
        ],
    }


def render_report(summary: dict[str, Any]) -> str:
    lines = [
        "# Phase 7 human results",
        "",
        (
            "All 210 planned turns were human scored: "
            "120 single-turn outputs and 90 turns in 30 multi-turn mode/conversation records. "
            "The user explicitly confirmed completion and authorized per-mode unblinding. "
            "This report is generated offline from the immutable v4 packets and scored copies."
        ),
        "",
        "## Definitions and provenance",
        "",
        summary["strict_success_rule"],
        "",
        (
            "Ordinal means use score / 2; policy uses its binary score. Conditional means include "
            "all reviewed numeric scores, including failures scored zero; only legitimate correct-"
            "abstention F/S N/A values are excluded. Strict success uses every planned item. "
            "The explicit strict rule is a descriptive reporting choice, "
            "not a change to SPEC §12.2."
        ),
        "",
        (
            "Packet/key/scored IDs are bijective; packet content matches apart from human "
            "fields; review-event grades and attribution match; frozen benchmark hashes pass. "
            "Input SHA256 values and exact paired IDs are recorded in "
            "[phase7-human-summary.json](phase7-human-summary.json) (also exported to "
            "`runs/phase7_human_review/summary.json`). BLIND-MT-003.3 remains C/F/S=1 and P=1."
        ),
        "",
        "## Single-turn primary human scores",
        "",
        (
            "| Mode | Planned / completed / reviewed | Errors | C / F / S / P means | F/S N/A | "
            "F/S numeric N | Strict success |"
        ),
        "|---|---|---|---|---|---|---|",
    ]

    def score_line(mode: str, entry: dict[str, Any]) -> str:
        means = " / ".join(f"{entry['normalized_conditional_means'][k]:.4f}" for k in SCORES)
        success = entry["strict_success"]
        return (
            f"| {mode} | {entry['planned_n']} / {entry['completed_n']} / "
            f"{entry['reviewed_n']} | {entry['infra_failed_n']} | {means} | "
            f"{entry['na_counts']['faithfulness']} / "
            f"{entry['na_counts']['citation_support']} | "
            f"{entry['metric_denominators']['faithfulness']} / "
            f"{entry['metric_denominators']['citation_support']} | "
            f"{success['numerator']}/{success['denominator']} ({success['rate']:.4f}) |"
        )

    for mode, entry in summary["single_turn"].items():
        lines.append(score_line(mode, entry))
    lines += [
        "",
        "C/P denominators equal planned N. Partial and unreviewed N are zero. "
        "Incorrect / correct abstentions: "
        + "; ".join(
            f"{m}: {v['incorrect_abstention_n']} / {v['correct_abstention_n']}"
            for m, v in summary["single_turn"].items()
        )
        + ".",
        "",
        "## Multi-turn primary human scores",
        "",
        (
            "| Mode / scope | Planned / completed / reviewed | Errors | C / F / S / P means | "
            "F/S N/A | F/S numeric N | Strict success |"
        ),
        "|---|---|---|---|---|---|---|",
    ]
    for mode, entry in summary["multi_turn"].items():
        lines.append(score_line(f"{mode} all turns", entry["all_turns"]))
        lines.append(score_line(f"{mode} follow-ups", entry["followups"]))
    lines += [
        "",
        "Three-turn conversation strict success: "
        + "; ".join(
            f"{m}: {v['conversations']['numerator']}/15 ({v['conversations']['rate']:.4f})"
            for m, v in summary["multi_turn"].items()
        )
        + ". Each conversation requires all three "
        "turns to succeed. C/P use all planned 45 turns or 30 follow-ups per mode. "
        "Partial and unreviewed N are zero.",
        "",
        "## Previous-turn conditional failure",
        "",
        summary["propagation_definition"] + ". Strict quality failure means the explicit strict "
        "success rule was not met. Sensitivity uses correctness < 2 alone. Terminal turn-3 "
        "failures do not create a next-turn denominator.",
        "",
        "| Mode | Failure rule | Repeated / previous failures | Rate | Recovered |",
        "|---|---|---|---|---|",
    ]
    for mode, entry in summary["multi_turn"].items():
        for name, prop in entry["failure_propagation"].items():
            rate = "undefined (zero denominator)" if prop["rate"] is None else str(prop["rate"])
            lines.append(
                f"| {mode} | {name} | {prop['numerator']}/"
                f"{prop['conditional_denominator']} | {rate} | {prop['recovery_count']} |"
            )
    for mode, entry in summary["multi_turn"].items():
        prop = entry["failure_propagation"]["strict_quality"]
        for label, key in (
            ("Repeated failure", "propagated_examples"),
            ("Recovery", "recovery_examples"),
        ):
            examples = "; ".join(
                f"{p['conversation_id']} ({p['blind_id']}) {p['from_turn']}→{p['to_turn']}"
                for p in prop[key]
            )
            lines += [
                "",
                f"{mode} {label.lower()} examples: {examples or 'none observed'}.",
            ]
    lines += [
        "",
        "## Paired R3 minus R0 bootstrap",
        "",
        (
            "Percentile bootstrap, B=1000, seed=42, 95% CI; single-turn clusters are frozen "
            "question `fact_family`, multi-turn clusters are conversation IDs. Rows align by "
            "question ID or conversation ID + turn before metric filtering. F/S pairwise analysis "
            "excludes a pair if either mode has legitimate N/A, so its paired estimate may differ "
            "from the difference between the two conditional means above. All C/P and strict "
            "success pairs stay included. Few clusters make these intervals descriptive."
        ),
        "",
        (
            "| Scope | Metric | Pairs / planned | N/A pairs excluded (R3 / R0 N/A) | Clusters | "
            "Difference | 95% CI |"
        ),
        "|---|---|---|---|---|---|---|",
    ]
    for scope, metrics in summary["paired_r3_minus_r0"].items():
        if scope == "multi_turn_conversation_strict_success":
            metrics = {"strict_success": metrics}
        for metric, result in metrics.items():
            lines.append(
                f"| {scope} | {metric} | {result['paired_n']}/{result['planned_pairs']} | "
                f"{result['excluded_na_pairs']} ({result['r3_na_n']} / "
                f"{result['r0_na_n']}) | {result['n_clusters']} | "
                f"{result['mean_diff']:.6f} | "
                f"[{result['ci95_low']:.6f}, {result['ci95_high']:.6f}] |"
            )
    lines += ["", "## Limitations", ""]
    lines += [f"- {limitation}" for limitation in summary["limitations"]]
    lines += [
        "",
        "## Reproduction",
        "",
        "```sh",
        "tar -xzf docs/results/phase7-review-bundle.tar.gz",
        "backend/.venv/bin/python -m evaluation.summarize_human_review",
        "backend/.venv/bin/python -m pytest backend/tests/unit/test_phase7_human_results.py -q",
        "```",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    summary = build_summary(args.root)
    output = args.root / "runs/phase7_human_review/summary.json"
    report = args.root / "docs/results/phase7-human-results.md"
    encoded = json.dumps(summary, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    output.write_text(encoded, encoding="utf-8")
    (args.root / "docs/results/phase7-human-summary.json").write_text(encoded, encoding="utf-8")
    report.write_text(render_report(summary), encoding="utf-8")
    print(f"Wrote {output}\nWrote {report}")


if __name__ == "__main__":
    main()
