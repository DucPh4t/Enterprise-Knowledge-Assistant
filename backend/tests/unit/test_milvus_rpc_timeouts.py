"""Milvus runtime RPCs must receive their configured deadline explicitly."""

from datetime import date
from unittest.mock import MagicMock
from uuid import uuid4

import numpy as np
import pytest

from app.domain.rag import AuthoritativeChunk
from app.ingestion.models import Locator
from app.retrieval.milvus_store import MilvusConfig, MilvusStore


@pytest.mark.parametrize("operation", ["insert", "delete", "load", "count", "initialize"])
def test_runtime_milvus_rpcs_receive_configured_timeout(
    monkeypatch: pytest.MonkeyPatch, operation: str
) -> None:
    # The constructor's timeout only bounds connection setup in PyMilvus.
    # Removing an explicit RPC timeout must fail even while setup keeps one.
    client = MagicMock()
    client.has_collection.return_value = False
    client.upsert.return_value = {"upsert_count": 1}
    client.get_collection_stats.return_value = {"row_count": 1}
    monkeypatch.setattr("app.retrieval.milvus_store.MilvusClient", lambda **kwargs: client)
    store = MilvusStore(MilvusConfig(collection="timeout_probe", timeout_seconds=7.25))
    generation_id = uuid4()

    if operation == "insert":
        chunk = AuthoritativeChunk(
            chunk_id=uuid4(),
            document_id=uuid4(),
            version_id=uuid4(),
            generation_id=generation_id,
            fixture_id="timeout-probe",
            title="Policy",
            version_number=1,
            effective_from=date(2026, 1, 1),
            language="en",
            group_slugs=["all"],
            ordinal=0,
            text="A policy passage.",
            text_hash="0" * 64,
            locator=Locator(page=1),
        )
        assert store.insert_chunks([chunk], np.ones((1, 1024), dtype=np.float32)) == 1
        methods = ["upsert", "flush"]
    elif operation == "delete":
        store.delete_by_generation([generation_id])
        methods = ["delete"]
    elif operation == "load":
        store.load()
        methods = ["load_collection"]
    elif operation == "count":
        assert store.count() == 1
        methods = ["flush", "get_collection_stats"]
    else:
        assert store.ensure_collection()
        methods = ["has_collection", "create_collection"]

    for method in methods:
        rpc = getattr(client, method)
        assert rpc.call_count == 1
        assert rpc.call_args.kwargs.get("timeout") == 7.25, method
