"""Current implementation fingerprint is distinct from historical execution provenance."""

from __future__ import annotations

import json

from .acceptance import verify_selection
from .contracts import CAPS, METRICS, MODEL, PROVIDER, ROOT, SELECTION, sha
from .data import digest
from .gateway import BASE_URL
from .inputs import inventory, load_test


def build_protocol(root, selection_path=None):
    selection = json.loads((selection_path or root / SELECTION).read_text())
    accepted = verify_selection(root, selection)
    cases = load_test(root)
    counts = inventory(cases)
    if counts["initial_requests"] != 360 or counts["max_requests"] != 720:
        raise RuntimeError("Official workload changed")
    source_hash = digest([digest(cases), accepted["dev_protocol_hash"]])
    config = {
        "schema_version": 2,
        "split": "test",
        "model": MODEL,
        "gateway": BASE_URL,
        "provider": PROVIDER,
        "metrics": list(METRICS),
        "caps": CAPS,
        "source_hash": source_hash,
        "source_cases_sha256": digest(cases),
        "selection_hash": digest(selection),
        "calibration": accepted,
        "temperature": 0,
        "top_p": 0.1,
        "seed": 42,
        "max_tokens": 2048,
        "sdk_retries": 0,
        "instructor_retries": 0,
        "metric_attempts": 2,
        "embedding_api": "NOT_USED",
        "generation": "FROZEN_ONLY",
        "code": {
            str(p.relative_to(ROOT)): sha(p)
            for p in [
                ROOT / "evaluation/run_ragas.py",
                *sorted((ROOT / "evaluation/ragas").glob("*.py")),
            ]
        },
        "migration_notice": (
            "Current cleanup fingerprint; never rewrite original executed "
            "protocol/hash or resume its closed scope as new code"
        ),
    }
    return cases, {"config": config, "config_hash": digest(config), "inventory": counts}
