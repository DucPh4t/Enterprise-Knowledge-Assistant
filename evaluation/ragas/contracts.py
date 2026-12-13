from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
METRICS = ("faithfulness", "context_recall", "correctness")
MODEL = "cx/gpt-6-luna"
PROVIDER = "9router/codex-oauth"
CAPS = {"requests": 720, "input_units": 8900000, "output_units": 1474560}
OFFICIAL = "docs/results/ragas"
SELECTION = OFFICIAL + "/dev/selection.json"
REPORT = OFFICIAL + "/dev/calibration-report.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def atomic_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w") as fh:
        json.dump(value, fh, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)


class GlobalStopError(RuntimeError):
    """Quota, identity, source-integrity or unknown-usage stop; never retry a metric."""
