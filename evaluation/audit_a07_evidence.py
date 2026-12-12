"""Read-only A07 evidence audit. Does not ingest, infer, tune, grade or edit source artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend"))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def audit_pg_projection(frozen: dict[str, Any], stored: list[dict[str, Any]]) -> dict[str, Any]:
    assert len(stored) == len(frozen) and {r["chunk_id"] for r in stored} == set(frozen)
    changes = []
    for record in stored:
        original = frozen[record["chunk_id"]]
        if record["text"] != original["text"].replace("\x00", ""):
            raise ValueError("PG text differs from the documented frozen-text projection")
        assert record["text_hash"] == original["text_hash"]
        if record["text"] != original["text"]:
            changes.append(
                dict(
                    chunk_id=record["chunk_id"],
                    canonical_text_sha256=sha(original["text"].encode()),
                    stored_text_sha256=sha(record["text"].encode()),
                )
            )
    return dict(
        checked=len(stored),
        normalized_chunks=len(changes),
        changes=changes,
        hash_scope="Seeded text_hash retains frozen canonical lineage; stored text SHA is separate",
    )


def audit_context_normalization(
    packets: list[dict[str, Any]], chunks: dict[str, Any]
) -> dict[str, Any]:
    differences = []
    total = 0
    for packet in packets:
        for turn in packet["turns"]:
            for entry in turn["actual_supplied_context"]:
                total += 1
                text = entry["text"]
                if text != chunks[entry["chunk_id"]]["text"]:
                    raise ValueError("Packet context does not match frozen chunk text")
                if "\x00" not in text:
                    continue
                normalized = text.replace("\x00", "")
                differences.append(
                    dict(
                        blind_id=packet["blind_id"],
                        turn_index=turn["turn_index"],
                        chunk_id=entry["chunk_id"],
                        nul_offsets=[i for i, c in enumerate(text) if c == "\x00"],
                        frozen_text_sha256=sha(text.encode()),
                        normalized_text_sha256=sha(normalized.encode()),
                        frozen_text=text,
                        normalized_text=normalized,
                        only_nul_removed=True,
                        non_nul_character_sequence_unchanged=True,
                    )
                )
    return dict(
        direct_entries=total,
        nul_entries=len(differences),
        differences=differences,
        scoring_action="Original packets and confirmed scores preserved; no automated regrading",
    )


def audit_rankings(
    directory: Path, questions: list[dict[str, Any]], gold: dict[str, Any]
) -> dict[str, Any]:
    from evaluation.run_retrieval import _metrics

    manifest = json.loads((directory / "manifest.json").read_text())
    if manifest["code_provenance"]["git_dirty"]:
        raise ValueError("Supplemental retrieval must have clean provenance")
    records = rows(directory / "retrieval.jsonl")
    expected = {(m, q["id"]) for m in ("R0", "R1", "R2", "R3", "R4", "R5") for q in questions}
    assert len(records) == len(expected) == 900
    assert {(r["mode"], r["question_id"]) for r in records} == expected
    by_id = {q["id"]: q for q in questions}
    n_checked = 0
    for record in records:
        question = by_id[record["question_id"]]
        for field in (
            "answerable",
            "evaluation_group",
            "expected_policy",
            "language",
            "category",
            "fact_family",
            "strata",
        ):
            if record.get(field) != question.get(field):
                raise ValueError(f"Frozen query metadata mismatch: {record['question_id']} {field}")
        hits = record["ranked_hits"]
        ranked = [h["chunk_id"] for h in hits]
        assert len(ranked) == len(set(ranked))
        assert [h["rank"] for h in hits] == list(range(1, len(hits) + 1))
        assert all(math.isfinite(h["score"]) for h in hits)
        assert ranked[:5] == record["top5_chunks"] and record["leaks"] == 0
        if not question["answerable"]:
            continue
        g = gold[record["question_id"]]
        rel = set(g["all_relevant_chunk_ids"])
        relevant_versions = {u["version_id"] for u in g["evidence_units"]} | {
            alt["version_id"]
            for u in g["evidence_units"]
            for alt in u.get("alternative_sources", [])
        }
        source_ranking = list(dict.fromkeys(h["version_id"] for h in hits))
        for key, values in (
            ("chunk_metrics", _metrics(ranked, rel)),
            ("src_metrics", _metrics(source_ranking, relevant_versions)),
        ):
            for metric, actual in values.items():
                assert math.isclose(actual, record[key][metric], abs_tol=1e-12)
        covered = sum(
            any(set(s).issubset(ranked[:5]) for s in u["sufficient_chunk_sets"])
            for u in g["evidence_units"]
        )
        assert record["evidence_coverage@5"] == covered / len(g["evidence_units"])
        n_checked += 1
    assert n_checked == 660
    return dict(
        records=900,
        positive_metric_recomputations=n_checked,
        source_ranking="Deduplicated from every returned hit, not chunk top five",
        code_provenance=manifest["code_provenance"],
        collection_verification=manifest["collection_verification"],
        summary=json.loads((directory / "summary.json").read_text()),
    )


def audit_latency_observations(
    observations: list[dict[str, Any]], summary: dict[str, Any]
) -> dict[str, int]:
    successful = 0
    measured = [r for r in observations if r["phase"] == "measured"]
    for row in observations:
        if row["status_ok"] != "True":
            assert row["failure_reason"] and row["done"] == "False"
            continue
        assert row["done"] == "True" and not row["error"]
        times = [
            float(row[k])
            for k in (
                "time_to_first_progress_ms",
                "time_to_first_visible_answer_ms",
                "browser_total_ms",
            )
        ]
        assert all(math.isfinite(t) for t in times) and 0 <= times[0] <= times[1] <= times[2]
        successful += 1
    assert len(observations) - successful == summary["failure_count"]
    measured_successful = sum(r["status_ok"] == "True" for r in measured)
    return dict(
        planned=len(observations),
        successful=successful,
        failed=len(observations) - successful,
        measured_planned=len(measured),
        measured_successful=measured_successful,
        measured_failed=len(measured) - measured_successful,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--retrieval", default="runs/phase7_a07_retrieval_provenance_v2")
    parser.add_argument("--latency", default="runs/phase7_a07_browser_latency_v4")
    parser.add_argument("--output", default="docs/results/phase7-a07-supplement.json")
    parser.add_argument(
        "--allow-pending",
        action="store_true",
        help="Exploratory audit only; no gate completion claim",
    )
    args = parser.parse_args()
    from evaluation.run_test_retrieval import LOCKED_CONFIG, verify_test_benchmark_lock

    checks = verify_test_benchmark_lock()
    bench = ROOT / "data/benchmark"
    lock = json.loads((bench / "benchmark.lock.json").read_text())
    corpus = json.loads((ROOT / "data/synthetic/corpus.lock.json").read_text())
    assert lock["corpus_freeze_hash"] == corpus["corpus_freeze_hash"]
    assert (
        sha((ROOT / ".local/ingest_bge_full/chunks.jsonl").read_bytes())
        == lock["chunks_mapping_sha256"]
    )
    assert (
        sha((ROOT / "data/synthetic/generated/manifest.jsonl").read_bytes())
        == corpus["manifest_sha256"]
    )
    selection_path = ROOT / ".local/phase3_dev_retrieval.json"
    selection = json.loads(selection_path.read_text())["selected_overall"]
    assert selection["config"] == LOCKED_CONFIG
    assert selection["analyzer"] == "standard+lowercase+asciifolding"
    questions = rows(bench / "test/questions.jsonl")
    subset = json.loads((bench / "test/generation_subset.json").read_text())
    selected = [q for q in questions if q["id"] in subset["question_ids"]]
    assert len(selected) == 60
    subset_counts = dict(Counter(q["evaluation_group"] for q in selected))
    assert subset_counts == subset["group_counts"]
    subset_strata = dict(Counter(s for q in selected for s in q["strata"]))
    assert dict(Counter(q["evaluation_group"] for q in questions)) == lock["counts"]["test_groups"]
    categories = dict(Counter(q["category"] for q in questions if q["answerable"]))
    assert categories == lock["counts"]["test_positive_categories"]
    for category, minimum in (
        ("exact_code", 20),
        ("semantic", 30),
        ("multi_evidence", 20),
        ("table_numeric", 15),
    ):
        assert categories[category] >= minimum
    for tag, minimum in (
        ("cross_lingual_vi_to_en", 3),
        ("cross_lingual_en_to_vi", 3),
        ("vi_unaccented", 5),
        ("near_miss_unanswerable", 6),
    ):
        assert subset_strata.get(tag, 0) >= minimum
    chunks = {r["chunk_id"]: r for r in rows(ROOT / ".local/ingest_bge_full/chunks.jsonl")}
    gold = {r["question_id"]: r for r in rows(bench / "test/gold_mapping.jsonl")}
    assert set(gold) == {q["id"] for q in questions if q["answerable"]}
    assert len(gold) == 110
    for g in gold.values():
        assert g["evidence_units"]
        for unit in g["evidence_units"]:
            assert unit["sufficient_chunk_sets"]
            for sufficient in unit["sufficient_chunk_sets"]:
                assert sufficient and set(sufficient).issubset(chunks)
    packet = rows(ROOT / "runs/phase7_v2_multi_turn_prod/blind_multi_turn_rubric_v4.jsonl")
    context = audit_context_normalization(packet, chunks)
    original = json.loads((ROOT / "docs/results/phase7-artifacts-manifest.json").read_text())
    unchanged = {}
    for path, expected in original["artifacts"].items():
        if path.endswith("budget_ledger.json"):
            continue  # Append-only cost ledger will record the explicitly requested supplement.
        actual = sha((ROOT / path).read_bytes())
        assert actual == expected["sha256"], f"Original artifact changed: {path}"
        unchanged[path] = actual
    report = dict(
        spec="V1.6 sections 11-13, unchanged",
        locked_config=LOCKED_CONFIG,
        phase3_selection_sha256=sha(selection_path.read_bytes()),
        corpus_freeze_hash=corpus["corpus_freeze_hash"],
        frozen_chunk_mapping_sha256=lock["chunks_mapping_sha256"],
        positive_categories=categories,
        test_lock_checks=checks,
        generation_group_counts=subset_counts,
        generation_overlapping_strata=subset_strata,
        mapped_positives=110,
        immutable_artifact_checks=unchanged,
        context_normalization=context,
        original_human_result=json.loads(
            (ROOT / "docs/results/phase7-human-summary.json").read_text()
        ),
    )
    retrieval = ROOT / args.retrieval
    if (retrieval / "manifest.json").exists():
        report["retrieval"] = audit_rankings(retrieval, questions, gold)
    else:
        assert args.allow_pending, "Supplemental retrieval not finished"
        report["retrieval"] = {"status": "PENDING"}
    latency = ROOT / args.latency
    if (latency / "security_latency_summary.json").exists():
        summary = json.loads((latency / "security_latency_summary.json").read_text())
        observations = list(csv.DictReader((latency / "latency.csv").open()))
        assert summary["code_provenance"]["git_dirty"] is False
        assert summary["warmup_queries"] == 5 and summary["measured_queries"] == 30
        assert summary["concurrency"] == 1 and summary["low_memory_429_capacity_verified"]
        assert summary["pg_normalization_verification"]["checked"] == len(chunks) == 723
        assert summary["pg_normalization_verification"]["normalized_chunks"] == sum(
            "\x00" in ch["text"] for ch in chunks.values()
        )
        assert len(observations) == 35
        report["latency_denominators"] = audit_latency_observations(observations, summary)
        report["latency"] = summary
    else:
        assert args.allow_pending, "Supplemental latency not finished"
        report["latency"] = {"status": "PENDING"}
    (ROOT / args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(
        f"Audit exported: {args.output}; unchanged originals={len(unchanged)}, "
        f"NUL entries={context['nul_entries']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
