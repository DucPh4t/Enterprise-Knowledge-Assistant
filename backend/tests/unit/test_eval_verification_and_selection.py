"""Unit tests for Milvus collection verification, analyzer isolation, and A03-12 selection."""

from __future__ import annotations

import hashlib
import json
from datetime import date
from typing import Any
from uuid import uuid4

import pytest

from app.domain.rag import AuthoritativeChunk
from app.retrieval.milvus_store import (
    ANALYZER_ASCIIFOLDING,
    ANALYZER_STANDARD,
    MilvusConfig,
    MilvusStore,
    combined_index_config_hash,
    eval_collection_name,
)


class _FakeMilvusClient:
    def __init__(
        self,
        rows: list[dict[str, Any]],
        *,
        analyzer: dict[str, Any] | None = None,
        dense_dim: int = 1024,
        dense_index_type: str = "FLAT",
    ) -> None:
        self._rows = rows
        self._analyzer = analyzer or ANALYZER_ASCIIFOLDING
        self._dense_dim = dense_dim
        self._dense_index_type = dense_index_type

    def describe_collection(self, collection_name: str) -> dict[str, Any]:
        return {
            "fields": [
                {"name": "vector_id", "params": {"max_length": 36}},
                {"name": "chunk_id", "params": {"max_length": 36}},
                {"name": "index_generation_id", "params": {"max_length": 36}},
                {"name": "document_id", "params": {"max_length": 36}},
                {"name": "version_id", "params": {"max_length": 36}},
                {
                    "name": "text",
                    "params": {
                        "max_length": 16384,
                        "enable_analyzer": "true",
                        "analyzer_params": json.dumps(self._analyzer),
                    },
                },
                {"name": "dense", "params": {"dim": self._dense_dim}},
                {"name": "sparse", "params": {}},
            ]
        }

    def describe_index(self, collection_name: str, index_name: str) -> dict[str, Any]:
        mapping = {
            "dense": {"index_type": self._dense_index_type, "metric_type": "COSINE"},
            "sparse": {"index_type": "SPARSE_INVERTED_INDEX", "metric_type": "BM25"},
            "index_generation_id": {"index_type": "INVERTED"},
            "version_id": {"index_type": "INVERTED"},
        }
        return mapping[index_name]

    def flush(self, collection_name: str, *, timeout: float | None = None) -> None:
        return None

    def get_collection_stats(
        self, collection_name: str, *, timeout: float | None = None
    ) -> dict[str, Any]:
        return {"row_count": len(self._rows)}

    def load_collection(self, collection_name: str, *, timeout: float | None = None) -> None:
        return None

    def query(
        self,
        *,
        collection_name: str,
        filter: str,
        output_fields: list[str],
        limit: int,
    ) -> list[dict[str, Any]]:
        return self._rows[:limit]


def _make_chunk(text: str) -> AuthoritativeChunk:
    return AuthoritativeChunk(
        chunk_id=uuid4(),
        document_id=uuid4(),
        version_id=uuid4(),
        generation_id=uuid4(),
        title="Synthetic Test Policy",
        fixture_id="SYN-001",
        version_number=1,
        ordinal=0,
        effective_from=date(2026, 1, 1),
        language="en",
        text=text,
        text_hash=hashlib.sha256(text.encode("utf-8")).hexdigest(),
        locator={"page": 1, "section": "1. Test"},
        group_slugs=("all",),
        token_count=5,
    )


def _store_with_rows(
    rows: list[dict[str, Any]],
    *,
    requested_analyzer: dict[str, Any] | None = None,
    actual_analyzer: dict[str, Any] | None = None,
    dense_dim: int = 1024,
    dense_index_type: str = "FLAT",
) -> MilvusStore:
    store = MilvusStore.__new__(MilvusStore)
    store._cfg = MilvusConfig(
        collection="eka_eval_test",
        analyzer_params=requested_analyzer or ANALYZER_ASCIIFOLDING,
    )
    store._client = _FakeMilvusClient(
        rows,
        analyzer=actual_analyzer or ANALYZER_ASCIIFOLDING,
        dense_dim=dense_dim,
        dense_index_type=dense_index_type,
    )
    return store


def test_different_analyzers_produce_distinct_collection_names() -> None:
    corpus_hash = "04d446a510fe3e2b066eace2d90e3c42"
    base_idx_hash = "e0a9cb66a49b11223344"
    name_std = eval_collection_name(
        corpus_hash, combined_index_config_hash(base_idx_hash, ANALYZER_STANDARD)
    )
    name_ascii = eval_collection_name(
        corpus_hash, combined_index_config_hash(base_idx_hash, ANALYZER_ASCIIFOLDING)
    )
    assert name_std != name_ascii


def test_verify_collection_chunks_accepts_exact_snapshot() -> None:
    c1 = _make_chunk("Alpha policy text")
    c2 = _make_chunk("Beta policy text")
    rows = [
        {
            "chunk_id": str(c.chunk_id),
            "version_id": str(c.version_id),
            "index_generation_id": str(c.generation_id),
            "document_id": str(c.document_id),
            "text": c.text,
        }
        for c in (c1, c2)
    ]
    res = _store_with_rows(rows).verify_collection_chunks([c1, c2])
    assert res["verified_chunks"] == 2
    assert res["verified_versions"] == 2
    assert res["verified_generations"] == 2
    assert res["actual_analyzer"] == ANALYZER_ASCIIFOLDING


def test_verify_collection_chunks_rejects_analyzer_schema_index_and_hash_mismatches() -> None:
    c1 = _make_chunk("Alpha policy text")
    c2 = _make_chunk("Beta policy text")
    valid_row = {
        "chunk_id": str(c1.chunk_id),
        "version_id": str(c1.version_id),
        "index_generation_id": str(c1.generation_id),
        "document_id": str(c1.document_id),
        "text": c1.text,
    }

    with pytest.raises(ValueError, match="analyzer mismatch"):
        _store_with_rows(
            [valid_row],
            requested_analyzer=ANALYZER_ASCIIFOLDING,
            actual_analyzer=ANALYZER_STANDARD,
        ).verify_collection_chunks([c1])

    with pytest.raises(ValueError, match="dense dim"):
        _store_with_rows([valid_row], dense_dim=768).verify_collection_chunks([c1])

    with pytest.raises(ValueError, match="index dense type"):
        _store_with_rows([valid_row], dense_index_type="HNSW").verify_collection_chunks([c1])

    with pytest.raises(ValueError, match="count"):
        _store_with_rows([valid_row]).verify_collection_chunks([c1, c2])

    wrong_id_row = dict(valid_row, chunk_id=str(uuid4()))
    with pytest.raises(ValueError, match="chunk ID mismatch"):
        _store_with_rows([wrong_id_row]).verify_collection_chunks([c1])

    tampered_text_row = dict(valid_row, text="Tampered policy text")
    with pytest.raises(ValueError, match="hash mismatch"):
        _store_with_rows([tampered_text_row]).verify_collection_chunks([c1])
