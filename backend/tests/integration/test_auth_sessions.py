"""Real isolated PostgreSQL auth state and serialization (SEC03/04/34/50/63-65/77)."""

from __future__ import annotations

import hashlib
import os
import threading
import time
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from queue import Queue
from typing import Any
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, event, func, select, text
from sqlalchemy.orm import sessionmaker

from app.core.config import Settings
from app.core.errors import AuthRequiredError
from app.db.models import Base, Group, RefreshSession, User, UserGroup
from app.security.passwords import PasswordHasher
from app.security.tokens import AccessTokenCodec
from app.services.auth import AuthService, TokenPair, revoke_all_user_sessions

pytestmark = pytest.mark.integration_core

PASSWORD = "synthetic password 🔐"


@pytest.fixture()
def auth_env() -> Generator[dict[str, Any], None, None]:
    """No API dependency overrides, Redis, Milvus, or mutable public-schema data."""
    url = os.environ.get("DATABASE_URL", "")
    if not url or "CHANGE_ME" in url:
        url = "postgresql+psycopg://eka:eka_dev_password@127.0.0.1:5432/eka"
    settings = Settings(
        _env_file=None,
        app_env="test",
        database_url=url,
        jwt_secret="auth-integration-secret-" + "a" * 64,
        allow_dev_auth_bypass=False,
        llm_provider="fake",
        allow_external_llm=False,
    )
    schema = f"eka_auth_{uuid4().hex}"
    admin_engine = create_engine(url)
    with admin_engine.begin() as connection:
        connection.execute(text(f'CREATE SCHEMA "{schema}"'))
    engine = create_engine(url)

    @event.listens_for(engine, "connect")
    def set_search_path(dbapi_connection: Any, _record: Any) -> None:
        previous = dbapi_connection.autocommit
        dbapi_connection.autocommit = True
        try:
            with dbapi_connection.cursor() as cursor:
                cursor.execute(f'SET search_path TO "{schema}"')
        finally:
            dbapi_connection.autocommit = previous

    Base.metadata.create_all(engine)
    sf = sessionmaker(engine, autoflush=False, expire_on_commit=False)
    hasher = PasswordHasher(settings)
    encoded = hasher.hash(PASSWORD)
    user_id, disabled_id = uuid4(), uuid4()
    with sf() as session:
        all_group = Group(id=uuid4(), slug="all", name="All", is_system=True)
        hr = Group(id=uuid4(), slug="hr", name="HR", is_system=False)
        session.add_all([all_group, hr])
        session.add_all(
            [
                User(
                    id=user_id,
                    email="person@eka.local",
                    display_name="Person",
                    password_hash=encoded,
                    role="employee",
                    is_active=True,
                ),
                User(
                    id=disabled_id,
                    email="disabled@eka.local",
                    display_name="Disabled",
                    password_hash=encoded,
                    role="employee",
                    is_active=False,
                ),
            ]
        )
        session.flush()
        session.add(UserGroup(user_id=user_id, group_id=hr.id))
        session.commit()
    try:
        yield {
            "settings": settings,
            "sf": sf,
            "auth": AuthService(settings, password_hasher=hasher),
            "user_id": user_id,
            "disabled_id": disabled_id,
            "schema": schema,
        }
    finally:
        engine.dispose()
        with admin_engine.begin() as connection:
            connection.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        admin_engine.dispose()


def _login(env: dict[str, Any]) -> TokenPair:
    with env["sf"]() as session:
        return env["auth"].login(session, "Person@EKA.local", PASSWORD)


def _active(env: dict[str, Any], token: str) -> bool:
    with env["sf"]() as session:
        try:
            env["auth"].authenticate(session, token)
            return True
        except AuthRequiredError:
            return False


def test_login_commits_only_hash_and_safe_effective_profile(auth_env: dict[str, Any]) -> None:
    pair = _login(auth_env)
    assert len(pair.refresh_token) >= 43
    assert pair.expires_in == 900
    assert pair.user["email"] == "person@eka.local"
    assert [group["slug"] for group in pair.user["groups"]] == ["all", "hr"]
    assert set(pair.user) == {"id", "email", "display_name", "role", "groups"}
    assert pair.refresh_token not in repr(pair)
    assert pair.access_token not in repr(pair)
    with auth_env["sf"]() as session:
        row = session.scalar(select(RefreshSession))
        assert row.token_hash == hashlib.sha256(pair.refresh_token.encode()).hexdigest()
        assert row.family_id == pair.family_id
        assert row.expires_at == pair.refresh_expires_at
        assert timedelta(days=7, seconds=-3) <= row.expires_at - row.created_at <= timedelta(days=7)
        principal = auth_env["auth"].authenticate(session, pair.access_token)
        assert principal.session_family_id == str(pair.family_id)


def test_bad_logins_are_generic_and_create_no_sessions(auth_env: dict[str, Any]) -> None:
    messages = []
    for email, password in (
        ("unknown@eka.local", PASSWORD),
        ("person@eka.local", "wrong password"),
        ("disabled@eka.local", PASSWORD),
        ("person@eka.local", "🔐" * 129),
    ):
        with auth_env["sf"]() as session, pytest.raises(AuthRequiredError) as failure:
            auth_env["auth"].login(session, email, password)
        messages.append(str(failure.value))
    assert len(set(messages)) == 1
    with auth_env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(RefreshSession)) == 0


def test_rotation_keeps_absolute_expiry_and_old_access_valid(auth_env: dict[str, Any]) -> None:
    original = _login(auth_env)
    with auth_env["sf"]() as session:
        successor = auth_env["auth"].refresh(session, original.refresh_token)
    assert successor.refresh_token != original.refresh_token
    assert successor.family_id == original.family_id
    assert successor.refresh_expires_at == original.refresh_expires_at
    assert _active(auth_env, original.access_token)
    assert _active(auth_env, successor.access_token)
    with auth_env["sf"]() as session:
        rows = session.scalars(select(RefreshSession).order_by(RefreshSession.created_at)).all()
        assert len(rows) == 2
        assert rows[0].revoked_at is not None
        assert rows[0].replaced_by == rows[1].id
        assert rows[1].revoked_at is None


def test_lost_response_replay_commits_revocation_even_when_caller_rolls_back(
    auth_env: dict[str, Any],
) -> None:
    original = _login(auth_env)
    with auth_env["sf"]() as session:
        successor = auth_env["auth"].refresh(session, original.refresh_token)
    with auth_env["sf"]() as session:
        with pytest.raises(AuthRequiredError):
            auth_env["auth"].refresh(session, original.refresh_token)
        session.rollback()
    assert not _active(auth_env, original.access_token)
    assert not _active(auth_env, successor.access_token)
    with auth_env["sf"]() as session:
        assert all(row.revoked_at is not None for row in session.scalars(select(RefreshSession)))
        with pytest.raises(AuthRequiredError):
            auth_env["auth"].refresh(session, successor.refresh_token)


def test_expired_or_unknown_refresh_does_not_create_successor(auth_env: dict[str, Any]) -> None:
    pair = _login(auth_env)
    with auth_env["sf"]() as session:
        row = session.scalar(select(RefreshSession))
        row.expires_at = datetime.now(UTC) - timedelta(seconds=1)
        session.commit()
    for raw in (pair.refresh_token, "unknown-token"):
        with auth_env["sf"]() as session, pytest.raises(AuthRequiredError):
            auth_env["auth"].refresh(session, raw)
    assert not _active(auth_env, pair.access_token)
    with auth_env["sf"]() as session:
        assert session.scalar(select(func.count()).select_from(RefreshSession)) == 1


@pytest.mark.parametrize("mutation", ["disabled", "auth_version"])
def test_current_user_state_fences_old_access_and_refresh(
    auth_env: dict[str, Any], mutation: str
) -> None:
    pair = _login(auth_env)
    with auth_env["sf"]() as session:
        user = session.get(User, auth_env["user_id"])
        if mutation == "disabled":
            user.is_active = False
        user.auth_version += 1
        revoke_all_user_sessions(session, user.id)
        session.commit()
    assert not _active(auth_env, pair.access_token)
    with auth_env["sf"]() as session, pytest.raises(AuthRequiredError):
        auth_env["auth"].refresh(session, pair.refresh_token)


def test_logout_uses_refresh_despite_expired_bearer_and_is_idempotent(
    auth_env: dict[str, Any],
) -> None:
    pair = _login(auth_env)
    expired = AccessTokenCodec(auth_env["settings"]).encode(
        auth_env["user_id"], pair.family_id, 1, datetime.now(UTC) - timedelta(hours=1)
    )
    with auth_env["sf"]() as session:
        auth_env["auth"].logout(session, None, expired)
    assert _active(auth_env, pair.access_token)
    for _ in range(2):
        with auth_env["sf"]() as session:
            auth_env["auth"].logout(session, pair.refresh_token, expired)
    assert not _active(auth_env, pair.access_token)


@pytest.mark.parametrize("rotated_cookie", [True, False])
def test_logout_cookie_priority_only_when_cookie_authorizes_family(
    auth_env: dict[str, Any], rotated_cookie: bool
) -> None:
    family_a, family_b = _login(auth_env), _login(auth_env)
    with auth_env["sf"]() as session:
        if rotated_cookie:
            auth_env["auth"].refresh(session, family_a.refresh_token)
        else:
            row = session.scalar(
                select(RefreshSession).where(RefreshSession.family_id == family_a.family_id)
            )
            row.expires_at = datetime.now(UTC) - timedelta(seconds=1)
            session.commit()
    with auth_env["sf"]() as session:
        auth_env["auth"].logout(session, family_a.refresh_token, family_b.access_token)
    assert _active(auth_env, family_b.access_token) is rotated_cookie
    with auth_env["sf"]() as session:
        rows = session.scalars(
            select(RefreshSession).where(RefreshSession.family_id == family_a.family_id)
        ).all()
        assert all(row.revoked_at is not None for row in rows) is rotated_cookie


def _assert_blocked(env: dict[str, Any], waiting_pid: int, blocking_pid: int) -> None:
    deadline = time.monotonic() + 3
    with env["sf"]() as monitor:
        while time.monotonic() < deadline:
            blocked = monitor.scalar(
                text(
                    "WITH RECURSIVE waits(pid) AS ("
                    "SELECT unnest(pg_blocking_pids(:waiting)) UNION "
                    "SELECT unnest(pg_blocking_pids(waits.pid)) FROM waits) "
                    "SELECT EXISTS(SELECT 1 FROM waits WHERE pid = :blocking)"
                ),
                {"waiting": waiting_pid, "blocking": blocking_pid},
            )
            if blocked:
                return
            time.sleep(0.01)
    pytest.fail("Expected real PostgreSQL user-row lock contention was not observed")


def test_concurrent_refresh_has_one_successor_then_committed_replay_revocation(
    auth_env: dict[str, Any],
) -> None:
    pair = _login(auth_env)
    pids: Queue[int] = Queue()
    barrier = threading.Barrier(3)

    def rotate() -> TokenPair | AuthRequiredError:
        with auth_env["sf"]() as session:
            pids.put(session.scalar(text("SELECT pg_backend_pid()")))
            barrier.wait(timeout=5)
            try:
                return auth_env["auth"].refresh(session, pair.refresh_token)
            except AuthRequiredError as error:
                session.rollback()
                return error

    with auth_env["sf"]() as blocker, ThreadPoolExecutor(max_workers=2) as pool:
        blocker.scalar(select(User).where(User.id == auth_env["user_id"]).with_for_update())
        blocker_pid = blocker.scalar(text("SELECT pg_backend_pid()"))
        futures = [pool.submit(rotate), pool.submit(rotate)]
        barrier.wait(timeout=5)
        waiting_pids = [pids.get(timeout=5), pids.get(timeout=5)]
        for pid in waiting_pids:
            _assert_blocked(auth_env, pid, blocker_pid)
        blocker.commit()
        results = [future.result(timeout=10) for future in futures]
    assert sum(isinstance(result, TokenPair) for result in results) == 1
    assert sum(isinstance(result, AuthRequiredError) for result in results) == 1
    assert not _active(auth_env, pair.access_token)
    with auth_env["sf"]() as session:
        rows = session.scalars(select(RefreshSession)).all()
        assert len(rows) == 2
        assert all(row.revoked_at is not None for row in rows)


@pytest.mark.parametrize("operation", ["logout", "disable"])
def test_refresh_waiting_for_logout_or_disable_cannot_resurrect_session(
    auth_env: dict[str, Any], operation: str
) -> None:
    pair = _login(auth_env)
    pids: Queue[int] = Queue()

    def rotate() -> None:
        with auth_env["sf"]() as session:
            pids.put(session.scalar(text("SELECT pg_backend_pid()")))
            with pytest.raises(AuthRequiredError):
                auth_env["auth"].refresh(session, pair.refresh_token)

    with auth_env["sf"]() as blocker, ThreadPoolExecutor(max_workers=1) as pool:
        user = blocker.scalar(select(User).where(User.id == auth_env["user_id"]).with_for_update())
        blocker_pid = blocker.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(rotate)
        _assert_blocked(auth_env, pids.get(timeout=5), blocker_pid)
        if operation == "logout":
            auth_env["auth"].logout(blocker, pair.refresh_token, None)
        else:
            user.is_active = False
            user.auth_version += 1
            revoke_all_user_sessions(blocker, user.id)
            blocker.commit()
        future.result(timeout=10)
    assert not _active(auth_env, pair.access_token)
    with auth_env["sf"]() as session:
        rows = session.scalars(select(RefreshSession)).all()
        assert len(rows) == 1
        assert all(row.revoked_at is not None for row in rows)


@pytest.mark.parametrize("operation", ["logout", "disable"])
def test_logout_or_disable_waiting_for_rotation_revokes_the_new_successor(
    auth_env: dict[str, Any], operation: str
) -> None:
    pair = _login(auth_env)
    pids: Queue[int] = Queue()

    def revoke() -> None:
        with auth_env["sf"]() as session:
            pids.put(session.scalar(text("SELECT pg_backend_pid()")))
            if operation == "logout":
                auth_env["auth"].logout(session, pair.refresh_token, None)
            else:
                user = session.scalar(
                    select(User).where(User.id == auth_env["user_id"]).with_for_update()
                )
                user.is_active = False
                user.auth_version += 1
                revoke_all_user_sessions(session, user.id)
                session.commit()

    with auth_env["sf"]() as blocker, ThreadPoolExecutor(max_workers=1) as pool:
        blocker.scalar(select(User).where(User.id == auth_env["user_id"]).with_for_update())
        blocker_pid = blocker.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(revoke)
        _assert_blocked(auth_env, pids.get(timeout=5), blocker_pid)
        successor = auth_env["auth"].refresh(blocker, pair.refresh_token)
        future.result(timeout=10)
    assert not _active(auth_env, successor.access_token)
    with auth_env["sf"]() as session:
        rows = session.scalars(select(RefreshSession)).all()
        assert len(rows) == 2
        assert all(row.revoked_at is not None for row in rows)
