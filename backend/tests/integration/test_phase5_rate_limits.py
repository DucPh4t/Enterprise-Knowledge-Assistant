"""HTTP rate limits use independent identities and fence database mutations."""

from __future__ import annotations

import json
from collections.abc import Generator
from pathlib import Path
from typing import Any
from uuid import uuid4

import pytest
import redis
from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.db.models import Document, IngestionJob, Message, RefreshSession, User
from app.main import create_app
from app.providers.llm import FakeLLMProvider
from app.retrieval.pg_repository import PgChunkRepository
from app.security.http import RateLimiter
from app.security.passwords import PasswordHasher
from app.services.auth import AuthService
from app.services.chat import ChatService
from tests.integration.test_phase5_admin import admin_env as admin_env

pytestmark = pytest.mark.integration_core
PASSWORD = "HTTP rate password 123"
ORIGIN = {"Origin": "http://localhost:5173"}


@pytest.fixture()
def rate_env(admin_env: dict[str, Any], tmp_path: Path) -> Generator[dict[str, Any], None, None]:
    env = admin_env
    settings = env["settings"].model_copy(
        update={
            "login_rate_per_min": 2,
            "refresh_rate_per_min": 2,
            "upload_rate_per_min": 2,
            "chat_rate_per_min": 2,
            "storage_root": str(tmp_path / "storage"),
        }
    )
    encoded = PasswordHasher(settings).hash(PASSWORD)
    with env["sf"]() as session:
        for user in session.scalars(select(User)):
            user.password_hash = encoded
        session.commit()
    client = redis.Redis.from_url(settings.redis_url, socket_timeout=3)
    namespace = "eka:test:phase5:http:" + uuid4().hex
    app = create_app(settings)
    app.state.session_factory = env["sf"]
    app.state.rate_limiter = RateLimiter(client, namespace=namespace)
    app.state.auth_service = AuthService(settings)
    try:
        yield {**env, "app": app, "settings": settings}
    finally:
        keys = list(client.scan_iter(namespace + ":*"))
        if keys:
            client.delete(*keys)
        client.close()


def _client(env: dict[str, Any], ip: int) -> TestClient:
    return TestClient(env["app"], client=(f"198.51.100.{ip}", 50000))


def _login(client: TestClient, name: str = "employee") -> Any:
    return client.post(
        "/api/v1/auth/login",
        headers=ORIGIN,
        json={"email": f"{name}@example.local", "password": PASSWORD},
    )


def _limited(response: Any) -> None:
    assert response.status_code == 429, response.text
    assert response.json()["error"]["code"] == "RATE_LIMITED"
    assert 1 <= int(response.headers["Retry-After"]) <= 60


@pytest.mark.parametrize("identity", ["account", "ip"])
def test_login_account_and_ip_limits_are_independent(rate_env: dict[str, Any], identity: str):
    env = rate_env
    for index, name in enumerate(("employee", "manager", "admin")):
        client = _client(env, index + 1 if identity == "account" else 1)
        response = _login(client, "employee" if identity == "account" else name)
        if index < 2:
            assert response.status_code == 200, response.text
        else:
            _limited(response)
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(RefreshSession)) == 2


@pytest.mark.parametrize("trusted", ["", "10.0.0.1"])
def test_spoofed_forwarded_ip_cannot_bypass_login_limit(rate_env: dict[str, Any], trusted: str):
    from app.cli.serve import create_server

    env = rate_env
    settings = env["settings"].model_copy(update={"trusted_proxies": trusted})
    server = create_server(settings)
    app = server.config.app
    app.state.session_factory = env["sf"]
    app.state.auth_service = env["app"].state.auth_service
    app.state.rate_limiter = env["app"].state.rate_limiter
    server.config.load()
    client = TestClient(server.config.loaded_app, client=("127.0.0.1", 50000))
    for index, name in enumerate(("employee", "manager", "admin")):
        response = client.post(
            "/api/v1/auth/login",
            headers={**ORIGIN, "X-Forwarded-For": f"198.51.100.{index + 1}"},
            json={"email": f"{name}@example.local", "password": PASSWORD},
        )
        if index < 2:
            assert response.status_code == 200, response.text
        else:
            _limited(response)
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(RefreshSession)) == 2


def test_refresh_family_limit_survives_successor_cookie_and_ip_change(rate_env: dict[str, Any]):
    env = rate_env
    client = _client(env, 1)
    login = _login(client)
    assert login.status_code == 200, login.text
    raw = client.cookies.get("eka_refresh")
    latest_access = None
    for index in range(3):
        client = _client(env, index + 2)
        client.cookies.set("eka_refresh", raw, domain="testserver.local", path="/api/v1/auth")
        response = client.post("/api/v1/auth/refresh", headers=ORIGIN)
        if index < 2:
            assert response.status_code == 200, response.text
            successor = client.cookies.get("eka_refresh")
            assert successor != raw
            raw = successor
            latest_access = response.json()["access_token"]
        else:
            _limited(response)
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(RefreshSession)) == 3
        assert (
            session.scalar(
                select(func.count())
                .select_from(RefreshSession)
                .where(RefreshSession.revoked_at.is_(None))
            )
            == 1
        )
        assert env["app"].state.auth_service.authenticate(session, latest_access)


def test_upload_user_limit_blocks_excess_jobs_across_ips(rate_env: dict[str, Any]):
    env = rate_env
    response = _login(_client(env, 1), "manager")
    assert response.status_code == 200, response.text
    bearer = {"Authorization": "Bearer " + response.json()["access_token"]}
    for index in range(3):
        response = _client(env, index + 2).post(
            "/api/v1/documents",
            headers=bearer,
            files={"file": ("policy.md", b"# Policy\n\nSynthetic public policy.", "text/markdown")},
            data={
                "metadata": json.dumps({"title": "Policy", "group_ids": [str(env["ids"]["hr"])]})
            },
        )
        if index < 2:
            assert response.status_code == 202, response.text
        else:
            _limited(response)
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(Document)) == 2
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == 2


def test_chat_user_limit_blocks_excess_reservation_across_ips(rate_env: dict[str, Any]):
    env = rate_env
    # With no READY documents the real chat pipeline abstains before retrieval.
    env["app"].state.chat_service = ChatService(
        session_factory=env["sf"],
        authz=env["authz"],
        chunk_repo=PgChunkRepository(env["sf"]),
        retriever=None,
        llm_provider=FakeLLMProvider(),
        settings=env["settings"],
    )
    client = _client(env, 1)
    response = _login(client)
    assert response.status_code == 200, response.text
    bearer = {"Authorization": "Bearer " + response.json()["access_token"]}
    response = client.post("/api/v1/conversations", headers=bearer, json={})
    assert response.status_code == 201, response.text
    cid = response.json()["id"]
    for index in range(3):
        response = _client(env, index + 2).post(
            f"/api/v1/conversations/{cid}/messages",
            headers=bearer,
            json={"question": "Which policy applies?", "client_request_id": str(uuid4())},
        )
        if index < 2:
            assert response.status_code == 200, response.text
            assert response.json()["answer_status"] == "insufficient_evidence"
        else:
            _limited(response)
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(Message)) == 4
    assert env["app"].state.chat_service._llm.call_count == 0
