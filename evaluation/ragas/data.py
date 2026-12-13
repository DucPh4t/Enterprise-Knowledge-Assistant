from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from .contracts import ROOT
from .sources import raw_bytes, read_json, source


def digest(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def read_rows(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in raw_bytes(path).decode().splitlines() if line.strip()]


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
    captured = [
        source(root, n)
        for n in (
            "original-test-packet.jsonl.gz",
            "original-human-test.jsonl.gz",
            "original-human-test-events.jsonl.gz",
            "original-test-key.json.gz",
        )
    ]
    for name, capture in zip(paths, captured, strict=True):
        if hashlib.sha256(raw_bytes(capture)).hexdigest() != manifest["artifacts"][name]["sha256"]:
            raise ValueError("Accepted TEST human/source artifact changed")
    human = {r["blind_id"]: r for r in read_rows(captured[1])}
    if len(human) != 120 or set(human) != {r["blind_id"] for r in read_rows(captured[0])}:
        raise ValueError("Accepted TEST human IDs differ")
    return human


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


def test_samples(root: Path = ROOT) -> list[dict[str, Any]]:
    """Use the frozen ST packet, never reference evidence as supplied evidence."""
    packet = source(root, "original-test-packet.jsonl.gz")
    key = {r["blind_id"]: r for r in read_json(source(root, "original-test-key.json.gz"))}
    return [
        {
            "sample_id": r["blind_id"],
            "mode": key[r["blind_id"]]["mode"],
            "question_id": key[r["blind_id"]]["question_id"],
            "split": "test",
            "question": r["question"],
            "answer": r["model_answer"],
            "reference": r["gold_answer"],
            "answer_status": r["answer_status"],
            "expected_policy": r["expected_policy"],
            "contexts": [
                render_evidence(e, f"S{i}") for i, e in enumerate(r["supplied_evidence"], 1)
            ],
            "evidence_metadata": r["supplied_evidence"],
            "source_packet_sha256": hashlib.sha256(raw_bytes(packet)).hexdigest(),
        }
        for r in read_rows(packet)
    ]
