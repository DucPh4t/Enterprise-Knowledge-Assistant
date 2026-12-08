#!/usr/bin/env python3
"""Real BAAI/bge-m3 embedding + tokenizer smoke test (P1.04, A01-5)."""

from __future__ import annotations

import json
import resource
import sys
import time
from pathlib import Path

import numpy as np
import torch

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.ingestion.chunker import HfTokenizerProvider  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402


def main() -> int:
    t0 = time.perf_counter()
    tokenizer = HfTokenizerProvider("BAAI/bge-m3")
    t_tok = time.perf_counter() - t0

    t1 = time.perf_counter()
    provider = BgeM3EmbeddingProvider(
        model_name="BAAI/bge-m3",
        device="cpu",
        dtype="float32",
        batch_size=8,
    )
    t_load = time.perf_counter() - t1

    samples = [
        (
            "Nhân viên chính thức tại EKA Tech được hưởng 12 ngày nghỉ phép năm "
            "theo chính sách HR-LEAVE-007 có hiệu lực từ 2026-01-01."
        ),
        (
            "Full-time employees at EKA Tech receive 12 annual leave days under "
            "policy HR-LEAVE-007 effective January 1, 2026."
        ),
        (
            "Production Kubernetes rollbacks must verify database migration compatibility "
            "and execute helm rollback within 15 minutes during P1 incidents."
        ),
        (
            "Phụ cấp công tác nội địa được thanh toán theo định mức vé máy bay hạng phổ thông "
            "và mức lưu trú tối đa 1.800.000 VND mỗi đêm tại Hà Nội và TP.HCM."
        ),
        ("ă â ê ô ơ ư đ Ă Â Ê Ô Ơ Ư Đ — Kiểm tra dấu tiếng Việt đầy đủ trong BGE-M3."),
    ]
    query = "Chính sách nghỉ phép năm cho nhân viên chính thức là bao nhiêu ngày?"

    token_counts = [tokenizer.count_tokens(s) for s in samples]

    t2 = time.perf_counter()
    doc_vecs = np.asarray(provider.embed_documents(samples), dtype=np.float32)
    q_vec = np.asarray(provider.embed_query(query), dtype=np.float32)
    t_encode = time.perf_counter() - t2

    norms = np.linalg.norm(doc_vecs, axis=1)
    q_norm = float(np.linalg.norm(q_vec))
    sims = (doc_vecs @ q_vec).tolist()

    # macOS ru_maxrss is in bytes; Linux is in KiB
    maxrss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak_rss_mb = maxrss / (1024 * 1024) if sys.platform == "darwin" else maxrss / 1024

    report = {
        "model_name": provider.model_name,
        "model_revision": provider.model_revision,
        "device": "cpu",
        "mps_available": bool(torch.backends.mps.is_available()),
        "dtype": "float32",
        "dimension": provider.dimension,
        "doc_shape": list(doc_vecs.shape),
        "all_finite": bool(np.isfinite(doc_vecs).all() and np.isfinite(q_vec).all()),
        "doc_norms_min": round(float(norms.min()), 6),
        "doc_norms_max": round(float(norms.max()), 6),
        "query_norm": round(q_norm, 6),
        "sample_bge_token_counts": token_counts,
        "query_cosines": [round(float(x), 4) for x in sims],
        "vi_match_beats_unrelated": bool(sims[0] > sims[2] and sims[1] > sims[2]),
        "tokenizer_load_seconds": round(t_tok, 2),
        "model_load_seconds": round(t_load, 2),
        "encode_seconds": round(t_encode, 2),
        "peak_rss_mb": round(peak_rss_mb, 1),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    assert doc_vecs.shape == (len(samples), 1024)
    assert report["all_finite"]
    assert abs(report["doc_norms_min"] - 1.0) < 1e-3
    assert abs(report["doc_norms_max"] - 1.0) < 1e-3
    assert report["vi_match_beats_unrelated"]
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
