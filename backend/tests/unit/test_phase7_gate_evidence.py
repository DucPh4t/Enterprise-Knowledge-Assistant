"""Supplemental evidence must preserve full rankings and real stream timings."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


def test_full_ranking_preserves_order_scores_and_source_identity():
    mod = importlib.import_module("evaluation.run_test_retrieval")
    hits = [
        SimpleNamespace(chunk_id=f"c{i}", version_id=f"v{i // 2}", score=i / 10) for i in range(8)
    ]
    assert hasattr(mod, "serialize_ranking"), "Full returned ranking exporter missing"
    ranked = mod.serialize_ranking(hits)
    assert len(ranked) == 8
    assert [r["chunk_id"] for r in ranked] == [h.chunk_id for h in hits]
    assert [r["rank"] for r in ranked] == list(range(1, 9))
    assert ranked[-1] == {"rank": 8, "chunk_id": "c7", "version_id": "v3", "score": 0.7}


def test_browser_probe_rejects_incomplete_or_misordered_measurements():
    assert importlib.util.find_spec("evaluation.browser_latency_probe"), "Probe missing"
    mod = importlib.import_module("evaluation.browser_latency_probe")
    valid = dict(
        time_to_first_progress_ms=10,
        time_to_first_visible_answer_ms=40,
        browser_total_ms=60,
        done=True,
        error=None,
    )
    assert mod.validate_observation(valid) == valid
    for changes in (
        {"done": False},
        {"error": "INTERRUPTED"},
        {"time_to_first_visible_answer_ms": None},
        {"time_to_first_progress_ms": 80},
    ):
        with pytest.raises(ValueError):
            mod.validate_observation({**valid, **changes})


def test_process_memory_counts_descendants_once():
    mod = importlib.import_module("evaluation.browser_latency_probe")
    assert hasattr(mod, "process_tree_memory"), "Cross-process memory evidence missing"
    rows = [(10, 1, 1024), (11, 10, 2048), (12, 11, 3072), (20, 1, 4096)]
    assert mod.process_tree_memory(rows, [10, 11]) == {"pids": [10, 11, 12], "rss_mb": 6.0}


def test_context_audit_accepts_only_documented_nul_normalization():
    assert importlib.util.find_spec("evaluation.audit_a07_evidence"), "Context audit missing"
    mod = importlib.import_module("evaluation.audit_a07_evidence")
    packets = [
        {
            "blind_id": "b",
            "turns": [
                {
                    "turn_index": 1,
                    "actual_supplied_context": [{"chunk_id": "c", "text": "policy\x00 text"}],
                }
            ],
        }
    ]
    report = mod.audit_context_normalization(packets, {"c": {"text": "policy\x00 text"}})
    assert report["direct_entries"] == 1 and report["nul_entries"] == 1
    assert report["differences"][0]["normalized_text"] == "policy text"
    assert report["differences"][0]["only_nul_removed"] is True
    with pytest.raises(ValueError, match="does not match frozen"):
        mod.audit_context_normalization(packets, {"c": {"text": "changed policy"}})


def test_browser_csv_keeps_failure_rows_before_successes():
    import csv
    import io

    mod = importlib.import_module("evaluation.browser_latency_probe")
    assert hasattr(mod, "empty_observation"), (
        "Failed first request must reserve every browser column"
    )
    failure = mod.empty_observation()
    success = dict(
        time_to_first_progress_ms=1,
        time_to_first_visible_answer_ms=2,
        browser_total_ms=3,
        done=True,
        error=None,
    )
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(failure))
    writer.writeheader()
    writer.writerows([failure, success])
    loaded = list(csv.DictReader(io.StringIO(stream.getvalue())))
    assert len(loaded) == 2 and loaded[0]["done"] == "False"
    assert loaded[1]["browser_total_ms"] == "3"


def test_ranking_audit_does_not_trust_output_answerability(tmp_path):
    import json

    mod = importlib.import_module("evaluation.audit_a07_evidence")
    questions = [dict(id=f"q{i}", answerable=i < 110) for i in range(150)]
    records = [
        dict(mode=m, question_id=q["id"], answerable=False, ranked_hits=[], top5_chunks=[], leaks=0)
        for m in ("R0", "R1", "R2", "R3", "R4", "R5")
        for q in questions
    ]
    (tmp_path / "manifest.json").write_text(
        json.dumps(dict(code_provenance={"git_dirty": False}, collection_verification={}))
    )
    (tmp_path / "retrieval.jsonl").write_text("\n".join(json.dumps(r) for r in records))
    (tmp_path / "summary.json").write_text("{}")
    with pytest.raises(ValueError, match="Frozen query metadata mismatch"):
        mod.audit_rankings(tmp_path, questions, {})


def test_latency_audit_keeps_real_failures_in_planned_denominator():
    mod = importlib.import_module("evaluation.audit_a07_evidence")
    assert hasattr(mod, "audit_latency_observations"), "Failed measurements must stay reportable"
    good = dict(
        phase="measured",
        status_ok="True",
        done="True",
        error="",
        time_to_first_progress_ms="1",
        time_to_first_visible_answer_ms="2",
        browser_total_ms="3",
    )
    bad = dict(
        phase="measured",
        status_ok="False",
        done="False",
        error="TimeoutError",
        failure_reason="TimeoutError",
        time_to_first_progress_ms="",
        time_to_first_visible_answer_ms="",
        browser_total_ms="",
    )
    counts = mod.audit_latency_observations([good, bad], {"failure_count": 1})
    assert counts == {
        "planned": 2,
        "successful": 1,
        "failed": 1,
        "measured_planned": 2,
        "measured_successful": 1,
        "measured_failed": 1,
    }


def test_pg_projection_verifies_actual_stored_text_not_only_canonical_hash():
    import hashlib

    mod = importlib.import_module("evaluation.audit_a07_evidence")
    assert hasattr(mod, "audit_pg_projection"), "Actual PG normalization proof missing"
    raw = "policy\x00 text"
    canonical_hash = hashlib.sha256(raw.encode()).hexdigest()
    frozen = {"c": {"text": raw, "text_hash": canonical_hash}}
    stored = [{"chunk_id": "c", "text": "policy text", "text_hash": canonical_hash}]
    proof = mod.audit_pg_projection(frozen, stored)
    assert proof["checked"] == 1 and proof["normalized_chunks"] == 1
    assert proof["changes"][0]["stored_text_sha256"] != canonical_hash
    with pytest.raises(ValueError, match="PG text differs"):
        mod.audit_pg_projection(frozen, [{**stored[0], "text": "different policy"}])
