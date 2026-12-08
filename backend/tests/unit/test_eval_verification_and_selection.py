"""Unit tests for Milvus collection fingerprint verification and fair A03-12 selection."""

from __future__ import annotations

import hashlib
from datetime import date
from typing import Any
from uuid import uuid4

import pytest

from app.domain.rag import AuthoritativeChunk
from app.retrieval.milvus_store import MilvusConfig, MilvusStore


class _FakeMilvusClient:
    def __init__(self, rows: list[dict[str, Any]]) -> None:
        self._rows = rows

    def flush(self, collection_name: str) -> None:
        return None

    def get_collection_stats(self, collection_name: str) -> dict[str, Any]:
        return {"row_count": len(self._rows)}

    def load_collection(self, collection_name: str) -> None:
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


def _store_with_rows(rows: list[dict[str, Any]]) -> MilvusStore:
    store = MilvusStore.__new__(MilvusStore)
    store._cfg = MilvusConfig(collection="eka_eval_test")
    store._client = _FakeMilvusClient(rows)
    return store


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


def test_verify_collection_chunks_rejects_count_id_and_hash_mismatches() -> None:
    c1 = _make_chunk("Alpha policy text")
    c2 = _make_chunk("Beta policy text")
    valid_row = {
        "chunk_id": str(c1.chunk_id),
        "version_id": str(c1.version_id),
        "index_generation_id": str(c1.generation_id),
        "document_id": str(c1.document_id),
        "text": c1.text,
    }

    with pytest.raises(ValueError, match="count"):
        _store_with_rows([valid_row]).verify_collection_chunks([c1, c2])

    wrong_id_row = dict(valid_row, chunk_id=str(uuid4()))
    with pytest.raises(ValueError, match="chunk ID mismatch"):
        _store_with_rows([wrong_id_row]).verify_collection_chunks([c1])

    tampered_text_row = dict(valid_row, text="Tampered policy text")
    with pytest.raises(ValueError, match="hash mismatch"):
        _store_with_rows([tampered_text_row]).verify_collection_chunks([c1])
