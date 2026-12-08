"""Real-Milvus integration tests (P3.06). Skipped automatically if Milvus is unreachable."""

from __future__ import annotations

import socket
import uuid
from datetime import date
from uuid import UUID, uuid5

import numpy as np
import pytest

from app.core.errors import ServiceUnavailableError
from app.domain.rag import AuthoritativeChunk, RetrievalConfig, RetrievalScope
from app.ingestion.models import Locator
from app.retrieval.hybrid import MilvusRetriever
from app.retrieval.milvus_store import (
    ANALYZER_ASCIIFOLDING,
    DENSE_DIM,
    MilvusConfig,
    MilvusStore,
)

pytestmark = pytest.mark.milvus

NS = UUID("7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01")
URI = "http://127.0.0.1:19530"


def _milvus_up() -> bool:
    try:
        with socket.create_connection(("127.0.0.1", 19530), timeout=1):
            return True
    except OSError:
        return False


if not _milvus_up():
    pytest.skip("Milvus not running on 127.0.0.1:19530", allow_module_level=True)


def _unit(seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    v = rng.normal(size=DENSE_DIM).astype(np.float32)
    return v / np.linalg.norm(v)


def _chunk(name: str, text: str, gen: UUID, ver: UUID) -> AuthoritativeChunk:
    return AuthoritativeChunk(
        chunk_id=uuid5(NS, name),
        document_id=uuid5(NS, "doc-" + str(ver)),
        version_id=ver,
        generation_id=gen,
        fixture_id=name,
        title=name,
        version_number=1,
        effective_from=date(2026, 1, 1),
        language="vi",
        group_slugs=["all"],
        ordinal=0,
        text=text,
        text_hash="0" * 64,
        locator=Locator(page=1),
    )


@pytest.fixture
def store():
    name = f"eka_test_{uuid.uuid4().hex[:10]}"
    s = MilvusStore(MilvusConfig(uri=URI, collection=name, analyzer_params=ANALYZER_ASCIIFOLDING))
    assert s.ensure_collection() is True
    yield s
    s.client.drop_collection(name)


def test_a03_1_a03_8_idempotent_init_exact_count_no_drop(store: MilvusStore) -> None:
    ver, gen = uuid5(NS, "v1"), uuid5(NS, "g1")
    chunks = [_chunk(f"c{i}", f"văn bản số {i}", gen, ver) for i in range(5)]
    vecs = np.stack([_unit(i) for i in range(5)])
    assert store.insert_chunks(chunks, vecs) == 5
    assert store.count() == 5
    assert store.ensure_collection() is False  # idempotent, no drop
    assert store.count() == 5  # data intact (A03-8)
    store.load()


def test_a03_4_a03_6_per_branch_allowlist_and_deletion(store: MilvusStore) -> None:
    v_ok, g_ok = uuid5(NS, "v-ok"), uuid5(NS, "g-ok")
    v_bad, g_bad = uuid5(NS, "v-bad"), uuid5(NS, "g-bad")
    target = _unit(1)
    ok = _chunk("ok", "chính sách nghỉ phép năm HR-LEAVE-007", g_ok, v_ok)
    bad = _chunk("bad", "chính sách nghỉ phép năm HR-LEAVE-007 mật", g_bad, v_bad)
    store.insert_chunks([ok, bad], np.stack([target * 0.9 + _unit(2) * 0.1, target]))
    store.load()

    # bad chunk is the top dense hit AND top BM25-ish hit but must be excluded from both branches
    qvec = [float(x) for x in target]
    d = store.search_dense(qvec, [g_ok], 10)
    b = store.search_bm25("HR-LEAVE-007 nghỉ phép", [g_ok], 10)
    assert {h.chunk_id for h in d} == {ok.chunk_id}
    assert {h.chunk_id for h in b} == {ok.chunk_id}
    assert store.search_dense(qvec, [], 10) == []  # empty allowlist -> no query

    both = store.search_dense(qvec, [g_ok, g_bad], 10)
    assert both[0].chunk_id == bad.chunk_id  # sanity: it IS top when allowed

    # delete/supersede by generation: gone from both channels
    store.delete_by_generation([g_bad])
    store.client.flush(store.collection)
    assert all(h.chunk_id != bad.chunk_id for h in store.search_dense(qvec, [g_ok, g_bad], 10))
    assert all(
        h.chunk_id != bad.chunk_id for h in store.search_bm25("nghỉ phép", [g_ok, g_bad], 10)
    )


def test_a03_9_utf8_cap_and_accent_behavior_documented(store: MilvusStore) -> None:
    ver, gen = uuid5(NS, "v"), uuid5(NS, "g")
    too_big = _chunk("big", "đ" * 8200, gen, ver)  # 2 bytes each -> 16400 bytes > 16384
    with pytest.raises(ValueError, match="UTF-8 bytes"):
        store.insert_chunks([too_big], np.stack([_unit(0)]))

    chunks = [
        _chunk("acc", "điều kiện nghỉ phép năm", gen, ver),
        _chunk("noise", "quy trình triển khai production", gen, ver),
    ]
    store.insert_chunks(chunks, np.stack([_unit(3), _unit(4)]))
    store.load()
    # asciifolding analyzer: unaccented query must match accented document
    plain = store.search_bm25("dieu kien nghi phep", [gen], 5)
    assert plain and plain[0].chunk_id == uuid5(NS, "acc")
    # exact code token
    code = _chunk("code", "Mã chính sách HR-LEAVE-007 hiệu lực", gen, ver)
    store.insert_chunks([code], np.stack([_unit(5)]))
    store.load()
    assert store.search_bm25("HR-LEAVE-007", [gen], 3)[0].chunk_id == code.chunk_id


def test_a03_7_milvus_outage_fails_closed() -> None:
    bad = MilvusStore.__new__(MilvusStore)  # bypass connect to simulate dead backend
    from pymilvus import MilvusClient

    bad._cfg = MilvusConfig(uri="http://127.0.0.1:1", collection="nope")  # type: ignore[attr-defined]
    bad._client = MilvusClient.__new__(MilvusClient)  # type: ignore[attr-defined]
    with pytest.raises(ServiceUnavailableError) as exc:
        bad.search_dense([0.0] * DENSE_DIM, [uuid5(NS, "g")], 5)
    assert exc.value.status_code == 503

    retr = MilvusRetriever(store=bad, repository=None, embedder=None)  # type: ignore[arg-type]
    scope = RetrievalScope(
        allowed_version_ids=frozenset({uuid5(NS, "v")}),
        version_to_generation={uuid5(NS, "v"): uuid5(NS, "g")},
    )
    with pytest.raises(ServiceUnavailableError):
        retr.search("q", scope, RetrievalConfig(mode="R1"))
