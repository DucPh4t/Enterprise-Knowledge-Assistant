#!/usr/bin/env python3
"""Probe Milvus analyzer behavior on Vietnamese accents/`đ→d`/codes/UTF-8 boundary (A03-9)."""

from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from pymilvus import MilvusClient  # noqa: E402

from app.retrieval.milvus_store import ANALYZER_ASCIIFOLDING, ANALYZER_STANDARD  # noqa: E402

SAMPLES = [
    "nghỉ phép",
    "nghi phep",
    "điều kiện",
    "dieu kien",
    "Đường đi đúng đắn",
    "duong di dung dan",
    "HR-LEAVE-007",
    "ENG-DEP-002 rollback 10 phút",
    "Nhân viên được hưởng phụ cấp ăn trưa 60.000 VND",
]


def main() -> int:
    client = MilvusClient(uri="http://127.0.0.1:19530")
    report: dict[str, dict[str, list[str]]] = {}
    for name, params in (
        ("standard+lowercase", ANALYZER_STANDARD),
        ("standard+lowercase+asciifolding", ANALYZER_ASCIIFOLDING),
    ):
        res = client.run_analyzer(SAMPLES, analyzer_params=params)
        per: dict[str, list[str]] = {}
        for text, out in zip(SAMPLES, res, strict=True):
            tokens = out.tokens if hasattr(out, "tokens") else out
            per[text] = [t["token"] if isinstance(t, dict) else str(t) for t in tokens]
        report[name] = per

    def folds(name: str, accented: str, plain: str) -> bool:
        return report[name][accented] == report[name][plain]

    summary = {}
    for name in report:
        summary[name] = {
            "nghỉ phép == nghi phep": folds(name, "nghỉ phép", "nghi phep"),
            "điều kiện == dieu kien": folds(name, "điều kiện", "dieu kien"),
            "đ/Đ -> d (Đường đi đúng đắn == duong di dung dan)": folds(
                name, "Đường đi đúng đắn", "duong di dung dan"
            ),
        }
    nfc_ok = all(unicodedata.is_normalized("NFC", s) for s in SAMPLES)
    out = {"samples_nfc": nfc_ok, "tokens": report, "summary": summary}
    dest = REPO_ROOT / ".local" / "analyzer_probe.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
