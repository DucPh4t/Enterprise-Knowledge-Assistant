"""Read-only audit of captured results. Never executes an archived evaluator or calls a model."""

from __future__ import annotations

import json

from .acceptance import verify_selection
from .analysis import compare_human, paired_comparison
from .calibration import validate_observations
from .contracts import METRICS, MODEL, OFFICIAL, GlobalStopError
from .data import digest, load_test_human, read_rows
from .execution import summarize, verify_trace_ledger
from .history import history_manifest
from .inputs import load_test
from .prompts import metric_prompts
from .sources import raw_bytes, read_json, source, verify_official_files


def audit_official(root):
    acceptance = verify_selection(root)
    base = root / OFFICIAL
    decision = json.loads((base / "acceptance.json").read_text())
    if (
        decision.get("T8") != "HUMAN_CONFIRMED"
        or decision.get("status") != "HUMAN_ACCEPTED"
        or decision.get("official_judge") != MODEL
        or decision.get("official_secondary_metrics") != list(METRICS)
    ):
        raise GlobalStopError("Final human acceptance missing/changed")
    cases = load_test(root)

    def captured(name):
        return source(root, "official-test-" + name + ".json.gz")

    old = read_json(captured("protocol"))
    prepared = old["protocol"]
    cfg = prepared["config_hash"]
    if (
        cfg != decision["original_execution_fingerprint"]
        or digest(cases) != prepared["config"]["source_cases_sha256"]
    ):
        raise GlobalStopError("Original execution identity changed")
    original = history_manifest(root)["files"]
    for rel, h in prepared["config"]["code"].items():
        if original.get(rel) != h:
            raise GlobalStopError("Original executed source not recovered in immutable archive")
    approval = json.loads((base / "test/execution-approval.json").read_text())
    if (
        old["approval_sha256"] != digest(approval)
        or approval.get("kind") != "test"
        or not all(
            approval.get(f) is True for f in ("approved", "readiness_approved", "egress_approved")
        )
    ):
        raise GlobalStopError("Actual execution approval binding missing")
    checkpoint = read_json(captured("checkpoint"))
    results = read_json(captured("results"))
    if (
        checkpoint.get("pending_calls")
        or len(results) != 360
        or {(r["case_id"], r["metric"]) for r in results}
        != {(c["case_id"], m) for c in cases for m in METRICS}
    ):
        raise GlobalStopError("Incomplete official TEST")

    def key(r):
        return (r["case_id"], r["metric"])

    if sorted(results, key=key) != sorted(checkpoint["results"].values(), key=key):
        raise GlobalStopError("Checkpoint/results differ")
    validate_observations(cases, results)
    from types import SimpleNamespace

    quota_data = read_json(captured("quota"))
    quota = SimpleNamespace(
        attempts=quota_data["attempts"],
        input_units=quota_data["input_units"],
        output_units=quota_data["output_units"],
    )
    traces = read_rows(source(root, "official-test-traces.jsonl.gz"))
    verify_trace_ledger(None, quota, traces=traces)
    if (
        quota_data["config_hash"] != cfg
        or quota_data.get("fatal_reason")
        or quota_data["bound_run_id"] != "phase7_ragas_test_luna_001"
        or len(quota.attempts) > 720
        or quota.input_units > 8900000
        or quota.output_units > 1474560
    ):
        raise GlobalStopError("Exceeded/changed approved quota scope")
    seal = read_json(captured("checkpoint-integrity"))
    import hashlib

    if (
        seal["checkpoint_sha256"] != hashlib.sha256(raw_bytes(captured("checkpoint"))).hexdigest()
        or seal["trace_sha256"]
        != hashlib.sha256(raw_bytes(source(root, "official-test-traces.jsonl.gz"))).hexdigest()
    ):
        raise GlobalStopError("Captured checkpoint/trace seal mismatch")
    summary = summarize(cases, results)
    if summary != json.loads((base / "test/metrics.json").read_text()):
        raise GlobalStopError("Official score summary changed")
    if compare_human(cases, results, load_test_human(root)) != json.loads(
        (base / "test/human-comparison.json").read_text()
    ):
        raise GlobalStopError("Human comparison differs")
    if paired_comparison(cases, results) != json.loads(
        (base / "test/paired-comparison.json").read_text()
    ):
        raise GlobalStopError("Paired analysis differs")
    by = {(r["case_id"], r["metric"]): r for r in results}
    cursor = 0
    from ragas.metrics.collections.faithfulness.util import (
        NLIStatementInput,
        NLIStatementPrompt,
    )

    for case in cases:
        for metric in METRICS:
            result = by[case["case_id"], metric]
            for attempt in result["intermediate"]:
                prompts = metric_prompts(case, metric)
                if metric == "faithfulness" and attempt["events"]:
                    prompts[1] = NLIStatementPrompt().to_string(
                        NLIStatementInput(
                            context="\n".join(case["contexts"]),
                            statements=attempt["events"][0]["output"]["statements"],
                        )
                    )
                for i, event in enumerate(attempt["events"]):
                    trace = traces[cursor]
                    cursor += 1
                    if [
                        m["content"] for m in trace["request"]["messages"] if m["role"] == "user"
                    ] != [prompts[i]] or json.loads(
                        trace["response"]["choices"][0]["message"]["content"]
                    ) != event["output"]:
                        raise GlobalStopError("Native prompt/output migration mismatch")
    if cursor != len(traces):
        raise GlobalStopError("Trace coverage mismatch")
    manifest = verify_official_files(root)
    originals = {
        row["original_path"]: row["uncompressed_sha256"]
        for row in manifest["files"].values()
        if row.get("original_path")
    }
    raw_base = "runs/phase7_ragas_test/phase7_ragas_test_luna_001/"
    for name, h in read_json(captured("raw-manifest"))["files"].items():
        if originals.get(raw_base + name) != h:
            raise GlobalStopError("Official raw capture provenance mismatch: " + name)
    return {
        "status": "PASS",
        "T8": "HUMAN_CONFIRMED",
        "calibration": acceptance["status"],
        "original_execution_fingerprint": cfg,
        "test": {
            "observations": len(results),
            "valid": sum(r["status"] == "valid" for r in results),
            "noncomparable": sum(r["status"] == "noncomparable" for r in results),
            "invalid": sum(r["status"] == "invalid" for r in results),
            "requests": len(traces),
            "retries": sum(r.get("attempts", 0) > 1 for r in results),
            "source_prompt_bindings": cursor,
        },
        "retention": {
            "official_files_verified": len(manifest["files"]),
            "historical_archive_required": False,
            "historical_archive_verified": False,
        },
        "api_calls_made": 0,
    }
