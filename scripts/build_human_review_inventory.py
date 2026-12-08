#!/usr/bin/env python3
"""Build complete Phase 1 + Phase 2 Human Review inventory (corpus, QA, multi-turn, equiv)."""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = REPO_ROOT / "data" / "synthetic" / "sources"
BENCH_DIR = REPO_ROOT / "data" / "benchmark"
REVIEW_LOG_PATH = BENCH_DIR / "review_log.jsonl"
INVENTORY_PATH = BENCH_DIR / "human_review_inventory.json"

_FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def _sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _sha256_json(obj: Any) -> str:
    canonical = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> int:
    reviewed_ok: set[tuple[str, str, str]] = set()
    for entry in _load_jsonl(REVIEW_LOG_PATH):
        if (
            entry.get("decision") == "accept"
            and entry.get("reviewer")
            and entry.get("reviewed_at")
        ):
            reviewed_ok.add(
                (
                    str(entry["item_type"]),
                    str(entry["item_id"]),
                    str(entry["content_sha256"]),
                )
            )

    items: list[dict[str, Any]] = []

    # 1. Corpus canonical sources (52)
    for path in sorted(SOURCES_DIR.rglob("*.md")):
        raw = path.read_bytes()
        sha = _sha256_bytes(raw)
        txt = unicodedata.normalize("NFC", raw.decode("utf-8"))
        m = _FM_RE.match(txt)
        meta = yaml.safe_load(m.group(1)) if m else {}
        fid = str(meta["fixture_id"])
        ver = int(meta["version"])
        item_id = f"{fid}_v{ver}"
        items.append(
            {
                "item_id": item_id,
                "item_type": "corpus_doc",
                "content_sha256": sha,
                "source_path": path.relative_to(REPO_ROOT).as_posix(),
                "acl": list(meta.get("group_slugs", [])),
                "effective_from": str(meta.get("effective_from")),
                "version": ver,
                "language": str(meta.get("language")),
                "format": str(meta.get("target_format")),
                "review_status": (
                    "accept" if ("corpus_doc", item_id, sha) in reviewed_ok else "pending"
                ),
            }
        )

    # 2. Single-turn questions (50 dev + 150 test)
    for split, rel in (("dev", "dev/questions.jsonl"), ("test", "test/questions.jsonl")):
        for row in _load_jsonl(BENCH_DIR / rel):
            qid = str(row["id"])
            sha = _sha256_json(row)
            deps = sorted(
                {
                    f"{ev['fixture_id']}_v{ev['version']}"
                    for ev in (row.get("gold_evidence") or [])
                }
            )
            items.append(
                {
                    "item_id": qid,
                    "item_type": f"benchmark_question_{split}",
                    "content_sha256": sha,
                    "split": split,
                    "evaluation_group": str(row["evaluation_group"]),
                    "expected_policy": str(row["expected_policy"]),
                    "fact_family": str(row["fact_family"]),
                    "principal_fixture": str(row["principal_fixture"]),
                    "dependencies": deps,
                    "review_status": (
                        "accept"
                        if ("benchmark_question", qid, sha) in reviewed_ok
                        else "pending"
                    ),
                }
            )

    # 3. Multi-turn conversations (5 dev + 15 test)
    for split, rel in (
        ("dev", "multi_turn/dev/conversations.jsonl"),
        ("test", "multi_turn/test/conversations.jsonl"),
    ):
        for conv in _load_jsonl(BENCH_DIR / rel):
            cid = str(conv["conversation_id"])
            sha = _sha256_json(conv)
            deps = sorted(
                {
                    f"{ev['fixture_id']}_v{ev['version']}"
                    for t in conv.get("turns", [])
                    for ev in (t.get("gold_evidence") or [])
                }
            )
            items.append(
                {
                    "item_id": cid,
                    "item_type": f"multi_turn_conversation_{split}",
                    "content_sha256": sha,
                    "split": split,
                    "pattern": str(conv["pattern"]),
                    "fact_families": list(conv.get("fact_families", [])),
                    "principal_fixture": str(conv["principal_fixture"]),
                    "turn_count": len(conv.get("turns", [])),
                    "dependencies": deps,
                    "review_status": (
                        "accept"
                        if ("multi_turn_conversation", cid, sha) in reviewed_ok
                        else "pending"
                    ),
                }
            )

    # 4. Equivalent sufficient evidence units (7)
    for eq in _load_jsonl(BENCH_DIR / "equivalent_evidence.jsonl"):
        eid = f"{eq['question_id']}:{eq['evidence_id']}"
        sha = _sha256_json(eq)
        deps = sorted(
            {f"{s['fixture_id']}_v{s['version']}" for s in eq.get("equivalent_supports", [])}
        )
        items.append(
            {
                "item_id": eid,
                "item_type": "equivalent_evidence_unit",
                "content_sha256": sha,
                "split": str(eq["split"]),
                "dependencies": deps,
                "review_status": (
                    "accept"
                    if ("equivalent_evidence_unit", eid, sha) in reviewed_ok
                    else "pending"
                ),
            }
        )

    counts_by_type: dict[str, dict[str, int]] = {}
    for it in items:
        t = str(it["item_type"])
        bucket = counts_by_type.setdefault(t, {"total": 0, "pending": 0, "accept": 0})
        bucket["total"] += 1
        if it["review_status"] == "accept":
            bucket["accept"] += 1
        else:
            bucket["pending"] += 1

    payload = {
        "schema_version": "1.0",
        "total_items": len(items),
        "total_pending": sum(1 for it in items if it["review_status"] != "accept"),
        "counts_by_type": counts_by_type,
        "items": items,
    }
    INVENTORY_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "total_items": payload["total_items"],
                "total_pending": payload["total_pending"],
                "counts_by_type": counts_by_type,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
