"""Offline contracts for supplemental Ragas evaluation; no application dependencies."""

from __future__ import annotations

import hashlib
import json
import math
import random
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any

METRICS = ("faithfulness", "factual_correctness")
ROOT = Path(__file__).resolve().parents[1]


def digest(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def read_rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def render_evidence(entry: dict[str, Any], label: str) -> str:
    """Mirror the pinned generator evidence block, tested against production formatter."""
    loc, parts = entry["locator"], []
    if loc.get("page") is not None:
        parts.append(f"page={loc['page']}")
    for start, end, single, plural in (
        ("paragraph_start", "paragraph_end", "para", "para"),
        ("line_start", "line_end", "line", "lines"),
    ):
        if loc.get(start) is not None:
            a, b = loc[start], loc.get(end)
            parts.append(f"{plural}={a}-{b}" if b is not None and b != a else f"{single}={a}")
    if loc.get("section"):
        parts.append(f"section={loc['section']}")
    location = ", ".join(parts) or "unknown"
    return (
        f"[{label}] title: {entry['title']} | fixture_id: {entry['fixture_id']} | "
        f"version: v{entry['version_number']} | effective_from: {entry['effective_from']} | "
        f"locator: {location}\n{entry['text']}"
    )


def load_test_human(root: Path = ROOT) -> dict[str, Any]:
    manifest = json.loads((root / "docs/results/phase7-artifacts-manifest.json").read_text())
    paths = [
        "runs/phase7_offline_analysis/blind_single_turn_rubric_v4.jsonl",
        "runs/phase7_human_review/blind_single_turn_rubric_v4_scored.jsonl",
        "runs/phase7_human_review/single_turn_v4_review_events.jsonl",
        "runs/phase7_offline_analysis/blind_single_turn_key_v4.json",
    ]
    for name in paths:
        if (
            hashlib.sha256((root / name).read_bytes()).hexdigest()
            != manifest["artifacts"][name]["sha256"]
        ):
            raise ValueError("Accepted TEST human/source artifact changed")
    human = {r["blind_id"]: r for r in read_rows(root / paths[1])}
    if len(human) != 120 or set(human) != {r["blind_id"] for r in read_rows(root / paths[0])}:
        raise ValueError("Accepted TEST human IDs differ")
    return human


def prepare_dev_plan(root: Path = ROOT) -> dict[str, Any]:
    bench = root / "data/benchmark"
    lock = json.loads((bench / "benchmark.lock.json").read_text())
    for name, rel in (
        ("dev_questions", "dev/questions.jsonl"),
        ("dev_gold_mapping", "dev/gold_mapping.jsonl"),
    ):
        if hashlib.sha256((bench / rel).read_bytes()).hexdigest() != lock["files"][name]:
            raise ValueError(f"Frozen DEV hash mismatch: {name}")
    questions = read_rows(bench / "dev/questions.jsonl")
    selected = []
    for category in ("exact_code", "semantic", "multi_evidence", "table_numeric"):
        selected.extend(
            [
                q
                for q in questions
                if q["evaluation_group"] == "ordinary_answerable" and q["category"] == category
            ][:2]
        )
    for group, n in (
        ("version_resolvable", 1),
        ("ordinary_unanswerable", 2),
        ("ambiguous_unresolved", 1),
    ):
        selected.extend([q for q in questions if q["evaluation_group"] == group][:n])
    assert len(selected) == 12 and all(q["split"] == "dev" for q in selected)
    return dict(
        schema_version=1,
        split="dev",
        modes=["R0", "R3"],
        planned_outputs=24,
        question_ids=[q["id"] for q in selected],
        question_hashes={q["id"]: digest(q) for q in selected},
        group_counts=dict(Counter(q["evaluation_group"] for q in selected)),
        benchmark_lock_sha256=hashlib.sha256(
            (bench / "benchmark.lock.json").read_bytes()
        ).hexdigest(),
        metrics=list(METRICS),
        selection="Frozen DEV metadata only; no TEST-based selection",
        human_review_status="NOT_STARTED",
        phase8_status="NOT_STARTED",
    )


def disposition(sample: dict[str, Any]) -> str:
    status, expected = sample["answer_status"], sample["expected_policy"]
    if status == "error":
        return "infra_failure"
    positive = expected in ("answer", "answer_current_version")
    if status == "insufficient_evidence":
        return "incorrect_abstention" if positive else "correct_abstention_na"
    if status != "answered":
        raise ValueError("Unknown answer_status")
    return "eligible" if positive else "false_answer_no_reference"


def aggregate(records: list[dict[str, Any]], human: dict[str, Any]) -> dict[str, Any]:
    result = {}
    for metric in METRICS:
        data = [r for r in records if r["metric"] == metric]
        eligible = [r for r in data if r["disposition"] == "eligible"]
        valid = [
            r
            for r in eligible
            if isinstance(r["score"], (float, int))
            and not isinstance(r["score"], bool)
            and math.isfinite(r["score"])
            and 0 <= r["score"] <= 1
        ]
        invalid = len(eligible) - len(valid)
        differences = []
        field = "faithfulness" if metric == "faithfulness" else "answer_correctness"
        for row in valid:
            score = human.get(row["sample_id"], {}).get(field)
            if type(score) is int and score in (0, 1, 2):
                differences.append(abs(row["score"] - score / 2))
        result[metric] = dict(
            planned_n=len(data),
            eligible_n=len(eligible),
            valid_n=len(valid),
            invalid_n=invalid,
            invalid_rate=invalid / len(eligible) if eligible else None,
            noncomparable_counts=dict(Counter(r["disposition"] for r in data if r not in eligible)),
            conditional_mean=sum(r["score"] for r in valid) / len(valid) if valid else None,
            human_comparable_n=len(differences),
            human_mae=sum(differences) / len(differences) if differences else None,
            status="UNRELIABLE"
            if not eligible or invalid / len(eligible) > 0.10
            else "READY_FOR_HUMAN_COMPARISON",
        )
    return result


def require_calibration(value: dict[str, Any], config_hash: str) -> None:
    if value.get("split") != "dev":
        raise ValueError("Calibration must use DEV outputs and DEV human scores")
    if value.get("judge_config_sha256") != config_hash:
        raise ValueError("Judge configuration differs from the calibrated judge")
    if not value.get("human_review_confirmed") or not str(value.get("reviewer", "")).strip():
        raise ValueError("Human must review and confirm the DEV calibration comparison")
    datetime.fromisoformat(value["reviewed_at"])
    for metric in METRICS:
        row = value.get("metrics", {}).get(metric, {})
        if row.get("status") == "UNRELIABLE" or not row.get("human_comparable_n"):
            raise ValueError(f"Missing or unreliable DEV calibration: {metric}")
    if not value.get("source_packet_sha256") or not value.get("human_scores_sha256"):
        raise ValueError("Calibration requires immutable DEV packet and human-score hashes")
    files = value.get("input_files", {})
    if set(files) != {"samples", "scores", "human", "key", "generation", "generation_summary"}:
        raise ValueError("DEV calibration source files must remain verifiable")
    paths = {}
    for name, source in files.items():
        path = (ROOT / source["path"]).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError("Calibration input must exist inside this checkout")
        if hashlib.sha256(path.read_bytes()).hexdigest() != source["sha256"]:
            raise ValueError("Calibration input changed")
        paths[name] = path
    validate_dev_capture(ROOT, paths["samples"], read_rows(paths["samples"]))
    computed = compare_calibration(
        read_rows(paths["samples"]),
        read_rows(paths["scores"]),
        read_rows(paths["human"]),
        json.loads(paths["key"].read_text()),
        config_hash,
    )
    for name in ("metrics", "source_packet_sha256", "human_scores_sha256"):
        if value[name] != computed[name]:
            raise ValueError(f"Calibration summary differs from verified inputs: {name}")


def test_samples(root: Path = ROOT) -> list[dict[str, Any]]:
    """Use the frozen ST packet, never reference evidence as supplied evidence."""
    packet = root / "runs/phase7_offline_analysis/blind_single_turn_rubric_v4.jsonl"
    key = {
        r["blind_id"]: r
        for r in json.loads((packet.parent / "blind_single_turn_key_v4.json").read_text())
    }
    return [
        dict(
            sample_id=r["blind_id"],
            mode=key[r["blind_id"]]["mode"],
            question_id=key[r["blind_id"]]["question_id"],
            split="test",
            question=r["question"],
            answer=r["model_answer"],
            reference=r["gold_answer"],
            answer_status=r["answer_status"],
            expected_policy=r["expected_policy"],
            contexts=[render_evidence(e, f"S{i}") for i, e in enumerate(r["supplied_evidence"], 1)],
            evidence_metadata=r["supplied_evidence"],
            source_packet_sha256=hashlib.sha256(packet.read_bytes()).hexdigest(),
        )
        for r in read_rows(packet)
    ]


def validate_dev_samples(root: Path, samples: list[dict[str, Any]]) -> None:
    plan = prepare_dev_plan(root)
    expected = {f"{m}:{q}" for m in plan["modes"] for q in plan["question_ids"]}
    if len(samples) != 24 or {s["sample_id"] for s in samples} != expected:
        raise ValueError("DEV outputs must match every declared pilot pair")
    questions = {q["id"]: q for q in read_rows(root / "data/benchmark/dev/questions.jsonl")}
    chunk_path = root / ".local/ingest_bge_full/chunks.jsonl"
    lock = json.loads((root / "data/benchmark/benchmark.lock.json").read_text())
    if hashlib.sha256(chunk_path.read_bytes()).hexdigest() != lock["chunks_mapping_sha256"]:
        raise ValueError("Frozen context mapping changed")
    chunks = {c["chunk_id"]: c for c in read_rows(chunk_path)}
    manifest_path = root / "data/synthetic/generated/manifest.jsonl"
    corpus = json.loads((root / "data/synthetic/corpus.lock.json").read_text())
    if hashlib.sha256(manifest_path.read_bytes()).hexdigest() != corpus["manifest_sha256"]:
        raise ValueError("Frozen source metadata changed")
    metadata = {m["version_id"]: m for m in read_rows(manifest_path)}
    for sample in samples:
        if sample.get("generator") != "deepseek" or sample.get("split") != "dev":
            raise ValueError(
                "Calibration requires actual DeepSeek DEV generation, not placeholders"
            )
        _, qid = sample["sample_id"].split(":", 1)
        q = questions[qid]
        for field, value in (
            ("question", q["question"]),
            ("reference", q["gold_answer"]),
            ("expected_policy", q["expected_policy"]),
            ("question_sha256", plan["question_hashes"][qid]),
        ):
            if sample.get(field) != value:
                raise ValueError(f"DEV sample differs from frozen question: {field}")
        ids = sample.get("supplied_chunk_ids", [])
        evidence = sample.get("evidence_metadata", [])
        for cid, entry in zip(ids, evidence, strict=True):
            chunk = chunks[cid]
            meta = metadata[chunk["version_id"]]
            for field, expected_value in (
                ("title", meta["title"]),
                ("fixture_id", meta["fixture_id"]),
                ("version_number", meta["version"]),
                ("effective_from", meta["effective_from"]),
                ("locator", chunk["locator"]),
            ):
                if entry.get(field) != expected_value:
                    raise ValueError(f"DEV evidence metadata changed: {field}")
        if len(evidence) != len(ids) or any(
            e["chunk_id"] != c or e["text"] != chunks[c]["text"]
            for c, e in zip(ids, evidence, strict=True)
        ):
            raise ValueError("DEV evidence metadata differs from frozen context IDs")
        if len(ids) != len(set(ids)) or sample.get("contexts") != [
            render_evidence(e, f"S{i}") for i, e in enumerate(evidence, 1)
        ]:
            raise ValueError("DEV context differs from actual frozen chunk IDs")


def validate_dev_capture(
    root: Path, sample_path: Path, samples: list[dict[str, Any]]
) -> dict[str, Path]:
    generation_path = sample_path.parent / "generation.jsonl"
    summary_path = sample_path.parent / "generation_summary.json"
    summary = json.loads(summary_path.read_text())
    if summary["llm_mode"] != "deepseek" or summary["split"] != "dev":
        raise ValueError("DEV generator provenance is not a real DeepSeek pilot")
    if summary["code_provenance"]["git_dirty"]:
        raise ValueError("DEV generation requires committed clean provenance")
    validate_dev_samples(root, samples)
    raw = read_rows(generation_path)
    generation = {f"{r['mode']}:{r['question_id']}": r for r in raw}
    if len(raw) != 24 or len(generation) != 24:
        raise ValueError("Captured generation must contain all 24 unique pilot outputs")
    source_sha = hashlib.sha256(generation_path.read_bytes()).hexdigest()
    for sample in samples:
        if sample["generation_output_sha256"] != source_sha:
            raise ValueError("Captured generation SHA changed")
        source = generation[sample["sample_id"]]
        for field in ("answer", "supplied_chunk_ids", "answer_status", "citations"):
            if sample[field] != source[field]:
                raise ValueError("DEV payload changed from captured generator output")
    return {"generation": generation_path, "generation_summary": summary_path}


def export_dev_packets(
    root: Path, output: Path, rows: list[dict[str, Any]], *, generator: str
) -> None:
    plan = prepare_dev_plan(root)
    expected = {f"{m}:{q}" for m in plan["modes"] for q in plan["question_ids"]}
    if len(rows) != 24 or {f"{r['mode']}:{r['question_id']}" for r in rows} != expected:
        raise ValueError("DEV pilot requires all declared R0/R3 pairs")
    chunks = {c["chunk_id"]: c for c in read_rows(root / ".local/ingest_bge_full/chunks.jsonl")}
    metadata = {
        m["version_id"]: m for m in read_rows(root / "data/synthetic/generated/manifest.jsonl")
    }
    generation_hash = hashlib.sha256((output / "generation.jsonl").read_bytes()).hexdigest()
    samples = []
    for row in rows:
        evidence = []
        for cid in row["supplied_chunk_ids"]:
            ch = chunks[cid]
            meta = metadata[ch["version_id"]]
            evidence.append(
                dict(
                    chunk_id=cid,
                    text=ch["text"],
                    locator=ch["locator"],
                    title=meta["title"],
                    fixture_id=meta["fixture_id"],
                    version_number=meta["version"],
                    effective_from=meta["effective_from"],
                )
            )
        samples.append(
            dict(
                sample_id=f"{row['mode']}:{row['question_id']}",
                split="dev",
                question=row["question"],
                answer=row["answer"],
                reference=row["gold_answer"],
                contexts=[render_evidence(e, f"S{i}") for i, e in enumerate(evidence, 1)],
                evidence_metadata=evidence,
                generation_output_sha256=generation_hash,
                supplied_chunk_ids=row["supplied_chunk_ids"],
                citations=row["citations"],
                answer_status=row["answer_status"],
                expected_policy=row["expected_policy"],
                generator=generator,
                question_sha256=plan["question_hashes"][row["question_id"]],
            )
        )
    (output / "ragas_samples.jsonl").write_text(
        "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in samples)
    )
    order = list(samples)
    random.Random(42).shuffle(order)  # noqa: S311 - deterministic blinding, not cryptography
    packet, key = [], []
    for i, sample in enumerate(order, 1):
        blind_id = f"BLIND-DEV-{i:03d}"
        packet.append(
            dict(
                blind_id=blind_id,
                source_sample_sha256=digest(sample),
                question=sample["question"],
                model_answer=sample["answer"],
                reference_answer=sample["reference"],
                supplied_context=sample["contexts"],
                citations=sample["citations"],
                expected_policy=sample["expected_policy"],
                answer_status=sample["answer_status"],
                answer_correctness=None,
                faithfulness=None,
                reviewer=None,
                reviewed_at=None,
                rules=(
                    "C=0/1/2; F=0/1/2, N/A only correct abstention. "
                    "Human C/F only; do not view mode key or judge scores."
                ),
            )
        )
        key.append(dict(blind_id=blind_id, sample_id=sample["sample_id"]))
    (output / "blind_dev_human.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in packet)
    )
    (output / "blind_dev_key.json").write_text(json.dumps(key, indent=2))


def compare_calibration(samples, records, human_rows, key_rows, config_hash):
    validate_dev_samples(ROOT, samples)
    by_id = {s["sample_id"]: s for s in samples}
    key = {r["blind_id"]: r["sample_id"] for r in key_rows}
    if (
        len(samples) != 24
        or len(human_rows) != 24
        or len(key) != 24
        or set(key.values()) != set(by_id)
    ):
        raise ValueError("Incomplete/non-bijective DEV calibration")
    if any(s["split"] != "dev" or s.get("generator") != "deepseek" for s in samples):
        raise ValueError(
            "Calibration requires actual DeepSeek DEV outputs, not TEST/gold/fake placeholders"
        )
    if len(records) != 48 or {(r["sample_id"], r["metric"]) for r in records} != {
        (sid, m) for sid in by_id for m in METRICS
    }:
        raise ValueError("Every planned sample/metric needs a completed or explicit invalid result")
    human = {}
    for record in records:
        if record["disposition"] != disposition(by_id[record["sample_id"]]):
            raise ValueError("Score eligibility differs from DEV source")
    for row in human_rows:
        sid = key[row["blind_id"]]
        sample = by_id[sid]
        if sid in human or row["source_sample_sha256"] != digest(sample):
            raise ValueError("Duplicate or changed human sample identity")
        for name, source in (
            ("question", "question"),
            ("model_answer", "answer"),
            ("reference_answer", "reference"),
            ("supplied_context", "contexts"),
            ("citations", "citations"),
            ("answer_status", "answer_status"),
            ("expected_policy", "expected_policy"),
        ):
            if row.get(name) != sample.get(source):
                raise ValueError(f"Human packet content changed: {name}")
        if not str(row.get("reviewer") or "").strip() or not row.get("reviewed_at"):
            raise ValueError("DEV scores must be actually reviewed by a human")
        datetime.fromisoformat(row["reviewed_at"])
        for field in ("answer_correctness", "faithfulness"):
            score = row[field]
            if (
                field == "faithfulness"
                and score == "N/A"
                and disposition(sample) == "correct_abstention_na"
            ):
                continue
            if type(score) is not int or score not in (0, 1, 2):
                raise ValueError("Invalid or unreviewed DEV human criterion")
        human[sid] = row
    return dict(
        split="dev",
        judge_config_sha256=config_hash,
        source_packet_sha256=digest(samples),
        human_scores_sha256=digest(human_rows),
        metrics=aggregate(records, human),
        status="READY_FOR_HUMAN_CALIBRATION_REVIEW",
        human_review_confirmed=False,
        reviewer=None,
        reviewed_at=None,
        interpretation=(
            "MAE is descriptive: normalized ordinal human C/F and Ragas claim scores "
            "are not identical measures. No SPEC MAE threshold invented."
        ),
    )
