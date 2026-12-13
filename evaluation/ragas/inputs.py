from __future__ import annotations

import json
import re
from pathlib import Path

from .contracts import METRICS, OFFICIAL, GlobalStopError, sha
from .data import digest, disposition, read_rows, render_evidence, test_samples
from .sources import raw_bytes, source, verify_official_files


def _authority(root):
    manifest = read_rows(source(root, "corpus-manifest.jsonl.gz"))
    chunks = read_rows(source(root, "chunks.jsonl.gz"))
    meta = {m["version_id"]: m for m in manifest}
    lookup = {}
    for ch in chunks:
        m = meta[ch["version_id"]]
        entry = {
            "chunk_id": ch["chunk_id"],
            "text": ch["text"],
            "locator": ch["locator"],
            "title": m["title"],
            "fixture_id": m["fixture_id"],
            "version_number": m["version"],
            "effective_from": m["effective_from"],
        }
        lookup[render_evidence(entry, "S1").split("] ", 1)[1]] = (entry, m)
    return (manifest, lookup)


def _allowed(m, q, principal, manifest):
    as_of = q["evaluation_as_of"]
    candidates = [
        x for x in manifest if x["document_id"] == m["document_id"] and x["effective_from"] <= as_of
    ]
    active = max(candidates, key=lambda x: (x["effective_from"], x["version"]), default=None)
    if not active or active["version_id"] != m["version_id"]:
        raise ValueError("Inactive/effective version in evaluator evidence")
    if principal.get("role") != "admin" and (
        not set(principal["group_slugs"]) & set(m["group_slugs"])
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
        canonical = re.sub("^\\[S\\d+\\] ", "", context)
        if canonical not in lookup:
            raise ValueError("Context text/metadata not an exact frozen chunk")
        entry, meta = lookup[canonical]
        _allowed(meta, q, principal, manifest)
        evidence.append(entry)
    return evidence


def eligibility(case, metric):
    if metric not in METRICS:
        raise ValueError("Unknown/disabled metric")
    if case["answer_status"] == "error":
        return {"eligible": False, "reason": "infra_failure"}
    if metric == "correctness":
        return {"eligible": True, "reason": None}
    if metric.startswith("context_"):
        if case["cohort"] == "synthetic_control" and (
            not str(case.get("mutation")).startswith("context_")
        ):
            return {"eligible": False, "reason": "same_context_reuse_parent"}
        return {
            "eligible": bool(case["reference"]),
            "reason": None if case["reference"] else "no_reference_abstention",
        }
    d = disposition(case)
    return {"eligible": d == "eligible", "reason": None if d == "eligible" else d}


def validate_capture(root, row, question, original):
    # original is the hash-verified packet binding, never provider output.
    if row != original:
        raise GlobalStopError("Frozen TEST captured answer/context/order changed")
    if (
        question["split"] != "test"
        or row["question"] != question["question"]
        or row["reference"] != question["gold_answer"]
        or row["expected_policy"] != question["expected_policy"]
        or row["answer_status"] not in ("answered", "insufficient_evidence", "error")
    ):
        raise GlobalStopError("Frozen TEST question/reference/policy mismatch")
    principals = json.loads((root / "data/benchmark/principals.json").read_text())
    principal = principals[question["principal_fixture"]]
    authorized = authorized_contexts(root, question, row["contexts"], principal)
    if [e["chunk_id"] for e in authorized] != [e["chunk_id"] for e in row["evidence_metadata"]]:
        raise GlobalStopError("Captured context identities/order differ")
    for i, entry in enumerate(row["evidence_metadata"], 1):
        if render_evidence(entry, f"S{i}") != row["contexts"][i - 1]:
            raise GlobalStopError("Captured evidence metadata/version mismatch")
    return principal


def load_test(root):
    verify_official_files(root)
    lock = json.loads((root / "data/benchmark/benchmark.lock.json").read_text())
    for key, rel in (
        ("principals", "principals.json"),
        ("test_questions", "test/questions.jsonl"),
        ("test_gold_mapping", "test/gold_mapping.jsonl"),
        ("test_generation_subset", "test/generation_subset.json"),
    ):
        if sha(root / "data/benchmark" / rel) != lock["files"][key]:
            raise GlobalStopError("Frozen TEST lock mismatch")
    if (
        __import__("hashlib").sha256(raw_bytes(source(root, "chunks.jsonl.gz"))).hexdigest()
        != lock["chunks_mapping_sha256"]
    ):
        raise GlobalStopError("Frozen chunk mapping changed")
    corpus = json.loads((root / "data/synthetic/corpus.lock.json").read_text())
    if (
        __import__("hashlib")
        .sha256(raw_bytes(source(root, "corpus-manifest.jsonl.gz")))
        .hexdigest()
        != corpus["manifest_sha256"]
    ):
        raise GlobalStopError("Frozen document manifest changed")
    accepted = json.loads((root / "docs/results/phase7-artifacts-manifest.json").read_text())[
        "artifacts"
    ]
    captures = (
        (
            "runs/phase7_offline_analysis/blind_single_turn_rubric_v4.jsonl",
            "original-test-packet.jsonl.gz",
        ),
        ("runs/phase7_offline_analysis/blind_single_turn_key_v4.json", "original-test-key.json.gz"),
        ("runs/phase7_test_generation/generation.jsonl", "original-generation.jsonl.gz"),
    )
    for name, captured in captures:
        if (
            __import__("hashlib").sha256(raw_bytes(source(root, captured))).hexdigest()
            != accepted[name]["sha256"]
        ):
            raise GlobalStopError("Accepted TEST capture changed")
    questions = {q["id"]: q for q in read_rows(root / "data/benchmark/test/questions.jsonl")}
    mapping = {
        m["question_id"]: m for m in read_rows(root / "data/benchmark/test/gold_mapping.jsonl")
    }
    subset = json.loads((root / "data/benchmark/test/generation_subset.json").read_text())[
        "question_ids"
    ]
    rows = test_samples(root)
    expected = {(m, q) for m in ("R0", "R3") for q in subset}
    if (
        len(rows) != 120
        or len({r["sample_id"] for r in rows}) != 120
        or {(r["mode"], r["question_id"]) for r in rows} != expected
    ):
        raise GlobalStopError("Exactly120 frozen R0/R3 outputs required")
    captures = {
        (r["mode"], r["question_id"]): r
        for r in read_rows(source(root, "original-generation.jsonl.gz"))
    }
    manifest = read_rows(source(root, "corpus-manifest.jsonl.gz"))
    cases = []
    for row in rows:
        q = questions[row["question_id"]]
        principal = validate_capture(root, row, q, row)
        generated = captures[row["mode"], row["question_id"]]
        if (
            generated["answer"] != row["answer"]
            or generated["answer_status"] != row["answer_status"]
            or generated["supplied_chunk_ids"] != [e["chunk_id"] for e in row["evidence_metadata"]]
        ):
            raise GlobalStopError("TEST answer/context differs from original generation")
        refs = []
        for evidence in q["gold_evidence"]:
            meta = next(
                m
                for m in manifest
                if m["fixture_id"] == evidence["fixture_id"] and m["version"] == evidence["version"]
            )
            _allowed(meta, q, principal, manifest)
            refs.append(
                json.dumps(
                    {
                        **evidence,
                        "title": meta["title"],
                        "effective_from": meta["effective_from"],
                        "source_content_sha256": meta["sha256"],
                    },
                    ensure_ascii=False,
                    sort_keys=True,
                )
            )
        cases.append(
            {
                "case_id": row["sample_id"],
                "cohort": "natural_generation",
                "split": "test",
                "mode": row["mode"],
                "question_id": q["id"],
                "question": q["question"],
                "answer": row["answer"],
                "reference": row["reference"],
                "answer_status": row["answer_status"],
                "expected_policy": q["expected_policy"],
                "contexts": row["contexts"],
                "evidence_metadata": row["evidence_metadata"],
                "reference_contexts": refs,
                "language": q["language"],
                "family": q["fact_family"],
                "strata": q["strata"],
                "principal": principal,
                "evaluation_as_of": q["evaluation_as_of"],
                "source_sha256": digest([row, q, principal, refs]),
                "evidence_units": mapping.get(q["id"], {}).get("evidence_units", []),
                "context_chunk_ids": [e["chunk_id"] for e in row["evidence_metadata"]],
                "parent_id": None,
                "mutation": None,
                "dev_partition": "test_sealed_outputs",
            }
        )
    return cases


def inventory(cases):
    per = {}
    initial = 0
    for metric in METRICS:
        eligible = [c for c in cases if eligibility(c, metric)["eligible"]]
        calls = len(eligible) * (2 if metric == "faithfulness" else 1)
        initial += calls
        per[metric] = {
            "planned_n": len(cases),
            "eligible_n": len(eligible),
            "noncomparable_n": len(cases) - len(eligible),
            "eligible_by_mode": dict(
                __import__("collections").Counter(c["mode"] for c in eligible)
            ),
            "initial_requests": calls,
        }
    return {
        "planned_outputs": len(cases),
        "metrics": per,
        "initial_requests": initial,
        "max_requests": 2 * initial,
        "source_cases_sha256": digest(cases),
        "scoring_performed": False,
    }


def load_dev(root):
    cases = json.loads((root / OFFICIAL / "dev/cases.json").read_text())
    recorded = json.loads((root / OFFICIAL / "dev/execution-protocol.json").read_text())
    if len(cases) != 48 or digest(cases) != recorded["config"]["source_cases_sha256"]:
        raise GlobalStopError("Frozen DEV source snapshot changed")
    return cases
