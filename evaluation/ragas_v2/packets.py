from __future__ import annotations

import json
import re
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path

from evaluation.ragas_contract import digest, read_rows
from evaluation.research_ragas_v2 import rubric_c

from .contracts import atomic_json, sha
from .inputs import eligibility


def recall_key(case, statement):
    return digest(
        [
            case["question"],
            case["reference"],
            case["contexts"],
            case["principal"],
            case["evaluation_as_of"],
            statement,
        ]
    )


def precision_key(case, index):
    return digest(
        [
            case["question"],
            case["reference"],
            case["contexts"][index],
            case["principal"],
            case["evaluation_as_of"],
        ]
    )


def build_packets(cases, config_hash, output: Path, observations=()):
    from .calibration import CRITERIA

    output.mkdir(parents=True, exist_ok=True)
    groups = {}
    occurrences = Counter()

    def add(kind, payload, target, identity=None):
        payload = {
            **payload,
            "AI_assistance": (
                "Candidate/rubric drafting assisted by AI; labels require actual human confirmation"
            ),
        }
        key = (kind, identity or digest(payload))
        occurrences[kind] += 1
        if key not in groups:
            groups[key] = dict(kind=kind, payload=payload, targets=[])
        groups[key]["targets"].append(target)

    by_id = {c["case_id"]: c for c in cases}
    for c in cases:
        target = dict(case_id=c["case_id"])
        common = dict(
            question=c["question"],
            reference=c["reference"],
            supplied_context=c["contexts"],
            reference_evidence=c["reference_contexts"],
            evaluation_as_of=c["evaluation_as_of"],
        )
        add(
            "rubric",
            dict(
                rubrics=rubric_c(c),
                raw_to_C={"1": 0, "3": 1, "5": 2},
                calibration_criteria=CRITERIA,
                requirement=(
                    "Review rubric and proposed calibration criteria only; not permission "
                    "to call APIs or accept calibration"
                ),
            ),
            target,
        )
        if c["cohort"] == "synthetic_control":
            add(
                "controls_cf",
                dict(
                    **common,
                    answer=c["answer"],
                    source_type="AI-assisted synthetic control, not natural generation",
                    requested_grade="C0/1/2,F0/1/2; no automated label",
                ),
                target,
            )
        if eligibility(c, "answer_relevancy")["eligible"]:
            add(
                "relevance_optional",
                dict(
                    question=c["question"],
                    answer=c["answer"],
                    requested_grade=(
                        "R0 off-topic/1 partial relevance/2 directly relevant; separate from "
                        "correctness"
                    ),
                ),
                target,
            )
        if eligibility(c, "context_precision")["eligible"]:
            for i, ctx in enumerate(c["contexts"]):
                add(
                    "context_precision",
                    dict(
                        question=c["question"],
                        reference=c["reference"],
                        context=ctx,
                        evaluation_as_of=c["evaluation_as_of"],
                        principal_groups=c["principal"]["group_slugs"],
                        requested_grade=(
                            "useful0/1 for answering the question/reference; judge this one context"
                        ),
                    ),
                    dict(**target, index=i, precision_key=precision_key(c, i)),
                    precision_key(c, i),
                )
            # Reference-review packet does not invent native model claim segmentation.
            add(
                "reference_review",
                dict(
                    **common,
                    proposed_reference_spans=[
                        s.strip()
                        for s in re.split(r"(?<=[.;])\s+(?=[A-ZÀ-Ỹ])", c["reference"])
                        if s.strip()
                    ],
                    requested_grade=(
                        "Confirm reference meaning/conditions and span coverage; proposed "
                        "splits are AI-assisted, not frozen gold changes. Native claim-level "
                        "labels are collected separately after judging, without showing "
                        "verdicts."
                    ),
                ),
                target,
            )
    for result in observations:
        if result["metric"] != "context_recall" or result["status"] != "valid":
            continue
        c = by_id[result["case_id"]]
        native_statements = [
            x["statement"]
            for e in result["intermediate"][-1]["events"]
            for x in e["output"].get("classifications", [])
        ]
        add(
            "reference_coverage",
            dict(
                question=c["question"],
                reference=c["reference"],
                supplied_context=c["contexts"],
                native_statements=native_statements,
                requested_grade=(
                    "complete=true/false: do these proposed native statements cover every material "
                    "reference fact/condition? Verdicts are hidden. Incomplete extraction must not "
                    "silently shrink recall denominator."
                ),
            ),
            dict(case_id=c["case_id"]),
        )
        for event in result["intermediate"][-1]["events"]:
            for claim in event["output"].get("classifications", []):
                statement = claim["statement"]
                add(
                    "recall_verdict",
                    dict(
                        question=c["question"],
                        reference=c["reference"],
                        supplied_context=c["contexts"],
                        statement=statement,
                        requested_grade=(
                            "attributed0/1; model verdict and reasoning deliberately hidden"
                        ),
                    ),
                    dict(case_id=c["case_id"], recall_key=recall_key(c, statement)),
                    recall_key(c, statement),
                )
    # Stable per-kind IDs even when a later post-judge claim packet is added.
    ordered = sorted(groups.values(), key=lambda g: digest([42, g["kind"], g["payload"]]))
    rows = []
    key = {}
    numbers = Counter()
    prefixes = dict(
        rubric="RUB",
        controls_cf="CF",
        context_precision="CP",
        reference_review="REF",
        relevance_optional="REL",
        recall_verdict="CR",
        reference_coverage="COV",
    )
    for group in ordered:
        kind = group["kind"]
        numbers[kind] += 1
        item_id = f"B2-{prefixes[kind]}-{numbers[kind]:03}"
        row = dict(
            item_id=item_id,
            kind=kind,
            config_hash=config_hash,
            payload=group["payload"],
            grade=None,
            reviewer=None,
            reviewed_at=None,
            human_confirmed=False,
        )
        row["item_sha256"] = digest(
            {k: row[k] for k in ("item_id", "kind", "config_hash", "payload")}
        )
        rows.append(row)
        key[item_id] = dict(targets=group["targets"], kind=kind)
    if (output / "manifest.json").exists():
        previous = json.loads((output / "manifest.json").read_text())
        if previous["config_hash"] != config_hash or previous["source_cases_sha256"] != digest(
            cases
        ):
            raise ValueError("Review config/source changed; use a new directory")
        if json.loads((output / "key.json").read_text()) != key:
            raise ValueError("Review key changed")
        for name, h in previous["files"].items():
            if sha(output / name) != h:
                raise ValueError("Review baseline changed; never overwrite human content")
        old = {r["item_id"]: r for r in load_packet_rows(output)}
        if old != {r["item_id"]: r for r in rows}:
            raise ValueError("Review payload/source changed")
        return previous
    if any(output.iterdir()):
        raise ValueError("Partial/nonempty review directory; preserve it and choose a new path")
    for kind in numbers:
        selected = sorted([r for r in rows if r["kind"] == kind], key=lambda r: r["item_id"])
        (output / f"{kind}.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in selected)
        )
        text = [
            f"# Blind DEV v2 — {kind}",
            "",
            (
                "AI-assisted draft; human confirmation required. Do not open key.json "
                "or judge scores before rating. All current labels are empty."
            ),
            "",
        ]
        for r in selected:
            text += [f"## {r['item_id']}", ""]
            for name, value in r["payload"].items():
                text += [f"### {name}", ""]
                if isinstance(value, list):
                    for i, part in enumerate(value, 1):
                        text += [f"**{i}.**", "~~~~text", str(part), "~~~~", ""]
                elif isinstance(value, dict):
                    text += [
                        "~~~~json",
                        json.dumps(value, ensure_ascii=False, indent=2),
                        "~~~~",
                        "",
                    ]
                else:
                    text += [str(value), ""]
            text += [
                "**Human grade:** ___; **Reviewer:** ___; **Reviewed at:** ___",
                "",
            ]
        (output / f"{kind}.md").write_text("\n".join(text))
    atomic_json(output / "key.json", key)
    manifest = dict(
        config_hash=config_hash,
        counts=dict(numbers),
        occurrences=dict(occurrences),
        all_human_fields_empty=True,
        source_cases_sha256=digest(cases),
        files={p.name: sha(p) for p in output.iterdir() if p.suffix in {".md", ".jsonl"}},
    )
    manifest["key_sha256"] = sha(output / "key.json")
    atomic_json(output / "manifest.json", manifest)
    return manifest


def load_packet_rows(directory):
    manifest = json.loads((directory / "manifest.json").read_text())
    return [
        r
        for name in sorted(manifest["files"])
        if name.endswith(".jsonl")
        for r in read_rows(directory / name)
    ]


def validate_review_directory(cases, config_hash, directory, observations=()):
    manifest = json.loads((directory / "manifest.json").read_text())
    if manifest["config_hash"] != config_hash or manifest["source_cases_sha256"] != digest(cases):
        raise ValueError("Review source/config mismatch")
    for name, h in manifest["files"].items():
        if Path(name).name != name or sha(directory / name) != h:
            raise ValueError("Review file changed")
    if sha(directory / "key.json") != manifest["key_sha256"]:
        raise ValueError("Review key changed")
    with tempfile.TemporaryDirectory(prefix="eka-review-verify-") as temp:
        expected = Path(temp)
        build_packets(cases, config_hash, expected, observations)
        if json.loads((expected / "key.json").read_text()) != json.loads(
            (directory / "key.json").read_text()
        ):
            raise ValueError("Review targets changed")
        if {r["item_id"]: r for r in load_packet_rows(expected)} != {
            r["item_id"]: r for r in load_packet_rows(directory)
        }:
            raise ValueError("Review payload mismatch")
    return manifest


def validate_annotations(baseline, annotated):
    originals = {r["item_id"]: r for r in baseline}
    seen = set()
    reviewed = []
    by_kind = Counter()
    for row in annotated:
        item_id = row["item_id"]
        if item_id in seen or item_id not in originals:
            raise ValueError("Duplicate/unknown human item")
        seen.add(item_id)
        original = originals[item_id]
        for field in ("kind", "config_hash", "payload", "item_sha256"):
            if row.get(field) != original[field]:
                raise ValueError("Human packet source payload changed")
        if row.get("grade") is None and not row.get("human_confirmed"):
            continue
        if (
            row.get("human_confirmed") is not True
            or not str(row.get("reviewer") or "").strip()
            or not row.get("reviewed_at")
        ):
            raise ValueError("Actual human confirmation/reviewer/time required")
        datetime.fromisoformat(row["reviewed_at"])
        grade = row["grade"]
        kind = row["kind"]
        required = {
            "controls_cf": ("C", "F"),
            "context_precision": ("useful",),
            "recall_verdict": ("attributed",),
            "relevance_optional": ("R",),
        }
        if kind in required:
            for field in required[kind]:
                limit = 1 if kind in {"context_precision", "recall_verdict"} else 2
                if type(grade.get(field)) is not int or not 0 <= grade[field] <= limit:
                    raise ValueError("Missing/invalid human criterion")
        elif kind == "rubric":
            if type(grade.get("approved")) is not bool:
                raise ValueError("Explicit approve/reject decision required")
        elif kind == "reference_review":
            if type(grade.get("reference_confirmed")) is not bool:
                raise ValueError("Explicit reference confirm/reject required")
        elif kind == "reference_coverage" and type(grade.get("complete")) is not bool:
            raise ValueError("Explicit native coverage confirm/reject required")
        reviewed.append(row)
        by_kind[kind] += 1
    return dict(
        planned_n=len(originals),
        fully_reviewed_n=len(reviewed),
        reviewed_by_kind=dict(by_kind),
        rows=reviewed,
        unreviewed_n=len(originals) - len(reviewed),
    )


def preserve_prior_annotations(before, after):
    index = {r["item_id"]: r for r in after}
    for row in before:
        if row.get("human_confirmed") is True and index.get(row["item_id"]) != row:
            raise ValueError("Pre-judge confirmed labels must be preserved exactly")
