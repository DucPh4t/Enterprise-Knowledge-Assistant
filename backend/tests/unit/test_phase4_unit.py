"""Unit tests for Phase 4 model-service priority lanes, dev auth, storage, and HTTP."""

from __future__ import annotations

import asyncio
import threading
import time
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock
from uuid import uuid4

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.core.config import Settings
from app.core.errors import AuthRequiredError, PayloadTooLargeError
from app.db.models import User
from app.main import create_app
from app.model_service_main import PriorityInferenceScheduler
from app.retrieval.milvus_store import generation_vector_id
from app.services.authz import AuthorizationService
from app.storage.local import LocalPrivateStorageProvider


def test_resolved_dev_principal_preserves_current_database_auth_version() -> None:
    session = MagicMock()
    user = User(id=uuid4(), role="employee", is_active=True, auth_version=7)
    session.get.return_value = user
    session.scalars.return_value.all.return_value = ["hr"]
    settings = Settings(app_env="test", allow_dev_auth_bypass=True, allow_external_llm=False)

    principal = AuthorizationService().resolve_dev_principal(session, settings, user.id)

    assert principal.auth_version == 7
    assert principal.group_slugs == ("all", "hr")


def test_dev_auth_bypass_blocked_in_production_and_when_disabled() -> None:
    authz = AuthorizationService()
    session = MagicMock()
    uid = uuid4()

    with pytest.raises(ValidationError):
        Settings(app_env="production", allow_dev_auth_bypass=True)

    prod_ns = SimpleNamespace(app_env="production", allow_dev_auth_bypass=True)
    with pytest.raises(AuthRequiredError):
        authz.resolve_dev_principal(session, prod_ns, uid)  # type: ignore[arg-type]

    staging_ns = SimpleNamespace(app_env="staging", allow_dev_auth_bypass=True)
    with pytest.raises(AuthRequiredError):
        authz.resolve_dev_principal(session, staging_ns, uid)  # type: ignore[arg-type]

    disabled_settings = Settings(app_env="development", allow_dev_auth_bypass=False)
    with pytest.raises(AuthRequiredError):
        authz.resolve_dev_principal(session, disabled_settings, uid)


def test_http_routes_reject_missing_dev_auth_outside_dev_mode() -> None:
    settings = Settings(
        app_env="development",
        allow_dev_auth_bypass=False,
        allow_external_llm=False,
    )
    app = create_app(settings)
    client = TestClient(app)

    resp = client.get("/api/v1/documents", headers={"X-Dev-User-Id": str(uuid4())})
    assert resp.status_code == 401
    body = resp.json()
    assert body["error"]["code"] == "AUTH_REQUIRED"
    assert body["error"]["request_id"]


def test_local_private_storage_roundtrip_and_integrity(tmp_path: Path) -> None:
    storage = LocalPrivateStorageProvider(tmp_path)
    key = uuid4()
    payload = b"hello eka phase 4"

    tmp_file, sha256, size = storage.write_temp_bytes(key, payload, max_bytes=1024)
    assert tmp_file.exists()
    assert size == len(payload)

    final_file = storage.promote_temp_to_final(key)
    assert final_file.exists()
    assert not tmp_file.exists()
    assert storage.read_final_bytes(key, expected_sha256=sha256) == payload

    with pytest.raises(PayloadTooLargeError):
        storage.write_temp_bytes(uuid4(), b"x" * 100, max_bytes=10)

    assert storage.delete_if_exists(key) is True
    assert not final_file.exists()


def test_model_service_priority_queue_dequeues_interactive_before_ingest() -> None:
    async def _run() -> None:
        sched = PriorityInferenceScheduler(
            max_concurrency=1, max_queue_size=8, max_wait_seconds=5.0
        )
        await sched.acquire("ingest")

        order: list[str] = []

        async def waiter(name: str, lane: str) -> None:
            await sched.acquire(lane)  # type: ignore[arg-type]
            order.append(name)
            await sched.release()

        t1 = asyncio.create_task(waiter("ingest-1", "ingest"))
        await asyncio.sleep(0.01)
        t2 = asyncio.create_task(waiter("ingest-2", "ingest"))
        await asyncio.sleep(0.01)
        t3 = asyncio.create_task(waiter("interactive-1", "interactive"))
        await asyncio.sleep(0.01)

        await sched.release()
        await asyncio.gather(t1, t2, t3)
        assert order == ["interactive-1", "ingest-1", "ingest-2"]

    asyncio.run(_run())


def test_model_service_priority_queue_rejects_when_full() -> None:
    async def _run() -> None:
        sched = PriorityInferenceScheduler(
            max_concurrency=1, max_queue_size=1, max_wait_seconds=5.0
        )
        await sched.acquire("ingest")

        t_queued = asyncio.create_task(sched.acquire("ingest"))
        await asyncio.sleep(0.01)

        with pytest.raises(HTTPException) as exc_info:
            await sched.acquire("interactive")
        assert exc_info.value.status_code == 503

        await sched.release()
        await t_queued
        await sched.release()

    asyncio.run(_run())


def test_model_service_physical_slot_retained_on_caller_cancellation() -> None:
    async def _run() -> None:
        sched = PriorityInferenceScheduler(
            max_concurrency=1, max_queue_size=4, max_wait_seconds=5.0
        )
        started = threading.Event()
        allow_finish = threading.Event()
        lock = threading.Lock()
        active_now = 0
        max_observed = 0

        def slow_inference() -> str:
            nonlocal active_now, max_observed
            with lock:
                active_now += 1
                max_observed = max(max_observed, active_now)
            started.set()
            allow_finish.wait(timeout=2.0)
            with lock:
                active_now -= 1
            return "ok"

        def second_inference() -> str:
            nonlocal active_now, max_observed
            with lock:
                active_now += 1
                max_observed = max(max_observed, active_now)
            time.sleep(0.02)
            with lock:
                active_now -= 1
            return "second"

        t1 = asyncio.create_task(sched.run("ingest", slow_inference))
        while not started.is_set():
            await asyncio.sleep(0.005)

        # Cancel HTTP caller while slow_inference is still running in threadpool
        t1.cancel()
        with pytest.raises(asyncio.CancelledError):
            await t1

        # Start second task; it MUST wait until slow_inference finishes and releases slot
        t2 = asyncio.create_task(sched.run("interactive", second_inference))
        await asyncio.sleep(0.05)
        assert not t2.done()
        allow_finish.set()
        assert await t2 == "second"
        assert max_observed == 1

    asyncio.run(_run())


def test_milvus_generation_vector_id_isolation() -> None:
    gen1 = uuid4()
    gen2 = uuid4()
    cid = uuid4()
    assert generation_vector_id(gen1, cid) == generation_vector_id(gen1, cid)
    assert generation_vector_id(gen1, cid) != generation_vector_id(gen2, cid)
    assert generation_vector_id(gen1, cid) != str(cid)
