"""Unit tests for Phase 4 model-service priority lanes, dev auth, storage, and HTTP."""

from __future__ import annotations

import asyncio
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
from app.main import create_app
from app.model_service_main import PriorityInferenceScheduler
from app.services.authz import AuthorizationService
from app.storage.local import LocalPrivateStorageProvider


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
