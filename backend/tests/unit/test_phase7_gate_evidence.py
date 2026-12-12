"""Supplemental evidence must preserve full rankings and real stream timings."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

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
