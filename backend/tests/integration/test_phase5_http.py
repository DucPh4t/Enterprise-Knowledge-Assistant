"""Real JWT/cookie/Origin HTTP and Redis fail-closed integration."""

from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.db.models import User
from app.main import create_app
from app.security.passwords import PasswordHasher
from app.services.auth import AuthService
from tests.integration.test_phase5_admin import admin_env as admin_env

pytestmark = pytest.mark.integration_core


class AllowLimits:
    def check(self, *args):
        pass


def test_real_http_login_refresh_replay_logout_and_no_dev_bypass(admin_env: dict[str, Any]):
    env = admin_env
    with env["sf"]() as s:
        user = s.get(User, env["ids"]["employee"])
        user.password_hash = PasswordHasher(env["settings"]).hash("correct password 123")
        s.commit()
    app = create_app(env["settings"])
    app.state.session_factory = env["sf"]
    app.state.rate_limiter = AllowLimits()
    app.state.auth_service = AuthService(settings=env["settings"])
    c = TestClient(app)
    origin = {"Origin": "http://localhost:5173"}
    assert (
        c.get("/api/v1/auth/me", headers={"X-Dev-User-Id": str(env["ids"]["employee"])}).status_code
        == 401
    )
    assert c.post("/api/v1/auth/login", json={}).status_code == 403
    login = c.post(
        "/api/v1/auth/login",
        headers=origin,
        json={"email": "employee@example.local", "password": "correct password 123"},
    )
    assert login.status_code == 200, login.text
    cookie = c.cookies.get("eka_refresh")
    assert (
        "HttpOnly" in login.headers["set-cookie"]
        and "Path=/api/v1/auth" in login.headers["set-cookie"]
    )
    bearer = {"Authorization": "Bearer " + login.json()["access_token"]}
    assert c.get("/api/v1/auth/me", headers=bearer).status_code == 200
    assert c.post("/api/v1/auth/refresh", headers=origin).status_code == 200
    assert c.get("/api/v1/auth/me", headers=bearer).status_code == 200
    c.cookies.clear()
    c.cookies.set("eka_refresh", cookie, path="/api/v1/auth")
    assert c.post("/api/v1/auth/refresh", headers=origin).status_code == 401
    assert c.get("/api/v1/auth/me", headers=bearer).status_code == 401
    assert c.post("/api/v1/auth/logout", headers=origin).status_code == 204
    assert c.post("/api/v1/auth/logout", headers=origin).status_code == 204


def test_login_redis_failure_is_503_and_bad_origin_precedes_payload(admin_env: dict[str, Any]):
    from app.security.http import RateLimiter

    class BrokenRedis:
        def eval(self, *args):
            raise ConnectionError("unavailable")

    app = create_app(admin_env["settings"])
    app.state.session_factory = admin_env["sf"]
    app.state.rate_limiter = RateLimiter(BrokenRedis())
    c = TestClient(app)
    assert (
        c.post("/api/v1/auth/login", headers={"Origin": "https://evil.test"}, json={}).status_code
        == 403
    )
    r = c.post(
        "/api/v1/auth/login",
        headers={"Origin": "http://localhost:5173"},
        json={"email": "employee@example.local", "password": "valid password 123"},
    )
    assert r.status_code == 503, r.text


def test_real_redis_atomic_concurrent_limits_and_expiry():
    from concurrent.futures import ThreadPoolExecutor
    from uuid import uuid4

    import redis

    from app.core.errors import RateLimitError
    from app.security.http import RateLimiter

    client = redis.Redis.from_url("redis://127.0.0.1:6379/0", socket_timeout=3)
    namespace = "eka:test:ratelimit:" + uuid4().hex
    limiter = RateLimiter(client, namespace=namespace)

    def call(_):
        try:
            limiter.check("login-ip", "127.0.0.1", 5)
            return True
        except RateLimitError as error:
            assert 1 <= int(error.headers["Retry-After"]) <= 60
            return False

    try:
        with ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(call, range(10)))
        assert results.count(True) == 5
        keys = list(client.scan_iter(namespace + ":*"))
        assert len(keys) == 1 and 1 <= client.ttl(keys[0]) <= 60
    finally:
        keys = list(client.scan_iter(namespace + ":*"))
        if keys:
            client.delete(*keys)
        client.close()


def test_cookie_secure_outside_local_http_and_sqli_login_is_generic(admin_env: dict[str, Any]):
    from datetime import UTC, datetime, timedelta
    from types import SimpleNamespace

    from fastapi import Request, Response

    from app.api.v1.auth import _cookie

    pair = SimpleNamespace(
        refresh_expires_at=datetime.now(UTC) + timedelta(days=1),
        refresh_token="opaque-fixture",
        access_token="jwt-fixture",
        expires_in=900,
        user={},
    )
    for host, scheme, secure in [
        ("localhost", "http", False),
        ("localhost", "https", True),
        ("api.example.test", "http", True),
    ]:
        response = Response()
        request = Request(
            {"type": "http", "scheme": scheme, "server": (host, 80), "path": "/", "headers": []}
        )
        _cookie(response, pair, admin_env["settings"], request)
        assert ("Secure" in response.headers["set-cookie"]) is secure
    app = create_app(admin_env["settings"])
    app.state.session_factory = admin_env["sf"]
    app.state.rate_limiter = AllowLimits()
    response = TestClient(app).post(
        "/api/v1/auth/login",
        headers={"Origin": "http://localhost:5173"},
        json={"email": "' OR 1=1 --", "password": "correct password 123"},
    )
    assert response.status_code == 401
    assert "password" not in response.text.lower()


@pytest.mark.parametrize(
    ("policy", "password"),
    [({"password_min_length": 16}, "a" * 12), ({"password_max_length": 16}, "a" * 17)],
)
def test_admin_password_policy_returns_422_without_creating_user(admin_env, policy, password):
    from sqlalchemy import func, select

    from app.api.deps import get_current_principal

    env = admin_env
    settings = env["settings"].model_copy(update=policy)
    app = create_app(settings)
    app.state.session_factory = env["sf"]
    with env["sf"]() as session:
        principal = env["authz"].resolve_principal(session, env["ids"]["admin"])[0]
    # Isolate configured password validation with the real admin route and PG
    # transaction. JWT authentication itself is covered by the other HTTP cases.
    app.dependency_overrides[get_current_principal] = lambda: principal
    response = TestClient(app, raise_server_exceptions=False).post(
        "/api/v1/admin/users",
        json={
            "email": "new@example.local",
            "display_name": "New employee",
            "password": password,
            "role": "employee",
        },
    )
    assert response.status_code == 422, response.text
    assert response.json()["error"]["code"] == "VALIDATION_ERROR"
    assert password not in response.text
    with env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(User)) == 4
