from __future__ import annotations

import json
import re
from pathlib import Path

from evaluation.ragas_contract import (
    digest,
    disposition,
    read_rows,
    render_evidence,
    validate_dev_capture,
)
from evaluation.research_ragas_v2 import enrich

from .contracts import METRICS, sha


def _authority(root):
    manifest = read_rows(root / "data/synthetic/generated/manifest.jsonl")
    chunks = read_rows(root / ".local/ingest_bge_full/chunks.jsonl")
    meta = {m["version_id"]: m for m in manifest}
    lookup = {}
    for ch in chunks:
        m = meta[ch["version_id"]]
        entry = dict(
            chunk_id=ch["chunk_id"],
            text=ch["text"],
            locator=ch["locator"],
            title=m["title"],
            fixture_id=m["fixture_id"],
            version_number=m["version"],
            effective_from=m["effective_from"],
        )
        lookup[render_evidence(entry, "S1").split("] ", 1)[1]] = (entry, m)
    return manifest, lookup


def _allowed(m, q, principal, manifest):
    as_of = q["evaluation_as_of"]
    candidates = [
        x for x in manifest if x["document_id"] == m["document_id"] and x["effective_from"] <= as_of
    ]
    active = max(candidates, key=lambda x: (x["effective_from"], x["version"]), default=None)
    if not active or active["version_id"] != m["version_id"]:
        raise ValueError("Inactive/effective version in evaluator evidence")
    if principal.get("role") != "admin" and not set(principal["group_slugs"]) & set(
        m["group_slugs"]
    ):
        raise ValueError("ACL denies evaluator evidence")


def authorized_contexts(root: Path, q, contexts, principal=None):
    manifest, lookup = _authority(root)
    if principal is None:
        principal = json.loads((root / "data/benchmark/principals.json").read_text())[
            q["principal_fixture"]
        ]
    evidence = []
    for context in contexts:
        canonical = re.sub(r"^\[S\d+\] ", "", context)
        if canonical not in lookup:
            raise ValueError("Context text/metadata not an exact frozen chunk")
        entry, meta = lookup[canonical]
        _allowed(meta, q, principal, manifest)
        evidence.append(entry)
    return evidence


def load_dev(root: Path, control_path: Path | None = None):
    lock = json.loads((root / "data/benchmark/benchmark.lock.json").read_text())
    if sha(root / "data/benchmark/principals.json") != lock["files"]["principals"]:
        raise ValueError("Frozen principals changed")
    run = root / "runs/phase7_ragas_dev_generation_v1"
    raw = read_rows(run / "ragas_samples.jsonl")
    validate_dev_capture(root, run / "ragas_samples.jsonl", raw)
    questions = {r["id"]: r for r in read_rows(root / "data/benchmark/dev/questions.jsonl")}
    mapping = {
        m["question_id"]: m for m in read_rows(root / "data/benchmark/dev/gold_mapping.jsonl")
    }
    natural = enrich(raw, questions)
    parent = {r["sample_id"]: r for r in natural}
    controls = read_rows(control_path or root / "docs/results/ragas/v2/controls.proposed.jsonl")
    if (
        len(controls) != 24
        or {c["sample_id"] for c in controls} != {f"CTRL-{i:03}" for i in range(1, 25)}
        or any(c.get("cohort") != "synthetic_control" for c in controls)
    ):
        raise ValueError("Exactly24 unique control proposals required")
    manifest, _ = _authority(root)
    cases = []
    for row in natural + controls:
        control = row["cohort"] == "synthetic_control"
        source = parent.get(row.get("parent_sample_id")) if control else row
        if source is None or (control and row["parent_sample_sha256"] != digest(source)):
            raise ValueError("Control parent identity/hash mismatch")
        q = questions[source["sample_id"].split(":")[-1]]
        for field, expected in [
            ("question", q["question"]),
            ("reference", q["gold_answer"]),
            ("expected_policy", q["expected_policy"]),
            ("reference_contexts", source["reference_contexts"]),
        ]:
            if row[field] != expected:
                raise ValueError(f"Frozen reference/input changed: {field}")
        if control:
            ctx_source = parent.get(row["control_context_source_sample_id"])
            if ctx_source is None or row["control_context_source_sample_sha256"] != digest(
                ctx_source
            ):
                raise ValueError("Control context provenance mismatch")
            expected = [ctx_source["contexts"][i] for i in row["control_context_source_indices"]]
            if row["contexts"] != expected:
                raise ValueError("Control context content/order mismatch")
        principals = json.loads((root / "data/benchmark/principals.json").read_text())
        principal = principals[q["principal_fixture"]]
        ctx_meta = authorized_contexts(root, q, row["contexts"], principal)
        references = []
        for e in q["gold_evidence"]:
            m = next(
                m
                for m in manifest
                if m["fixture_id"] == e["fixture_id"] and m["version"] == e["version"]
            )
            _allowed(m, q, principal, manifest)
            references.append(
                json.dumps(
                    {
                        **e,
                        "title": m["title"],
                        "effective_from": m["effective_from"],
                        "source_content_sha256": m["sha256"],
                    },
                    ensure_ascii=False,
                    sort_keys=True,
                )
            )
        cases.append(
            dict(
                case_id=row["sample_id"],
                cohort=row["cohort"],
                question=row["question"],
                answer=row["answer"],
                reference=row["reference"],
                answer_status=row["answer_status"],
                expected_policy=row["expected_policy"],
                contexts=row["contexts"],
                evidence_metadata=ctx_meta,
                reference_contexts=references,
                language=q["language"],
                family=q["fact_family"],
                strata=q["strata"],
                principal=principal,
                evaluation_as_of=q["evaluation_as_of"],
                source_sha256=digest(row),
                evidence_units=mapping.get(q["id"], {"evidence_units": []})["evidence_units"],
                context_chunk_ids=[e["chunk_id"] for e in ctx_meta],
                dev_partition="development"
                if q["fact_family"]
                in {"eng-staging-reset", "eng-git-pr-size", "eng-api-pagination"}
                else "verification_exposed_dev",
                parent_id=row.get("parent_sample_id"),
                mutation=row.get("mutation"),
            )
        )
    return cases


def eligibility(case, metric):
    if metric not in METRICS:
        raise ValueError("Unknown/disabled metric")
    if case["answer_status"] == "error":
        return dict(eligible=False, reason="infra_failure")
    if metric == "correctness":
        return dict(eligible=True, reason=None)
    if metric.startswith("context_"):
        if case["cohort"] == "synthetic_control" and not str(case.get("mutation")).startswith(
            "context_"
        ):
            return dict(eligible=False, reason="same_context_reuse_parent")
        return dict(
            eligible=bool(case["reference"]),
            reason=None if case["reference"] else "no_reference_abstention",
        )
    d = disposition(case)
    return dict(eligible=d == "eligible", reason=None if d == "eligible" else d)
