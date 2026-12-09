"""Real PostgreSQL admin authorization, revocation and serialized last-admin races."""

from __future__ import annotations

import base64
import importlib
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
from sqlalchemy import create_engine, delete, event, func, select, text
from sqlalchemy.orm import sessionmaker

from app.core.config import Settings
from app.core.errors import DomainError
from app.db.locks import acquire_admin_membership_lock
from app.db.models import (
    AuditEvent,
    Base,
    Document,
    DocumentACL,
    Group,
    RefreshSession,
    User,
    UserGroup,
)
from app.services.authz import AuthorizationService

pytestmark = pytest.mark.integration_core


@pytest.fixture()
def admin_env() -> Generator[dict[str, Any], None, None]:
    database_url = os.environ.get("DATABASE_URL", "")
    if not database_url or "CHANGE_ME" in database_url:
        database_url = "postgresql+psycopg://eka:eka_dev_password@127.0.0.1:5432/eka"
    schema = f"eka_admin_it_{uuid4().hex[:12]}"
    settings = Settings(
        app_env="test",
        database_url=database_url,
        allow_dev_auth_bypass=True,
        allow_external_llm=False,
        llm_provider="fake",
        jwt_secret="test-" + "a" * 64,
    )
    root_engine = create_engine(database_url)
    with root_engine.begin() as conn:
        conn.execute(text(f'CREATE SCHEMA "{schema}"'))
    engine = create_engine(database_url, pool_size=5)

    @event.listens_for(engine, "connect")
    def set_schema(dbapi_conn: Any, _record: Any) -> None:
        previous = dbapi_conn.autocommit
        dbapi_conn.autocommit = True
        try:
            with dbapi_conn.cursor() as cursor:
                cursor.execute(f'SET search_path TO "{schema}"')
        finally:
            dbapi_conn.autocommit = previous

    Base.metadata.create_all(engine)
    sf = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    ids = {key: uuid4() for key in ("admin", "admin2", "manager", "employee", "all", "hr", "fin")}
    with sf() as session:
        for slug in ("all", "hr", "fin"):
            session.add(Group(id=ids[slug], slug=slug, name=slug, is_system=slug == "all"))
        for name, role in (
            ("admin", "admin"),
            ("admin2", "admin"),
            ("manager", "manager"),
            ("employee", "employee"),
        ):
            session.add(
                User(
                    id=ids[name],
                    email=f"{name}@example.local",
                    display_name=name,
                    password_hash="disabled-test-login",
                    role=role,
                    is_active=True,
                    auth_version=1,
                    created_at=datetime(2026, 1, 1, tzinfo=UTC),
                )
            )
        session.flush()
        session.add_all(
            [
                UserGroup(user_id=ids["manager"], group_id=ids["hr"]),
                UserGroup(user_id=ids["employee"], group_id=ids["hr"]),
            ]
        )
        session.commit()
    try:
        yield {
            "sf": sf,
            "ids": ids,
            "settings": settings,
            "schema": schema,
            "authz": AuthorizationService(),
        }
    finally:
        engine.dispose()
        with root_engine.begin() as conn:
            conn.execute(text(f'DROP SCHEMA "{schema}" CASCADE'))
        root_engine.dispose()


def _service(env: dict[str, Any]) -> Any:
    return importlib.import_module("app.services.admin").AdminService(
        settings=env["settings"], authz=env["authz"]
    )


def _principal(env: dict[str, Any], name: str = "admin") -> Any:
    with env["sf"]() as session:
        return env["authz"].resolve_principal(session, env["ids"][name])[0]


def _blocked(env: dict[str, Any], blocked_pid: int, holder_pid: int) -> None:
    deadline = time.monotonic() + 5
    with env["sf"]() as session:
        while time.monotonic() < deadline:
            if holder_pid in session.scalar(
                text("SELECT pg_blocking_pids(:p)"), {"p": blocked_pid}
            ):
                return
            threading.Event().wait(0.01)
    pytest.fail("Competing admin mutation never waited on the real PostgreSQL lock")


def test_admin_creates_argon2_user_and_only_explicit_memberships(admin_env: dict[str, Any]) -> None:
    env, password = admin_env, "A Unicode mật khẩu 123"
    svc, actor = _service(env), _principal(env)
    with env["sf"]() as session:
        user = svc.create_user(
            session,
            principal=actor,
            email="  NEW@EXAMPLE.LOCAL ",
            display_name="New user",
            password=password,
            role="manager",
            group_ids=[env["ids"]["hr"]],
        )
        session.commit()
        assert user.email == "new@example.local"
        assert user.password_hash.startswith("$argon2id$")
        assert password not in user.password_hash
        assert list(
            session.scalars(select(UserGroup.group_id).where(UserGroup.user_id == user.id))
        ) == [env["ids"]["hr"]]
        audit = session.scalar(select(AuditEvent).where(AuditEvent.target_id == user.id))
        assert audit is not None
        assert password not in str(audit.metadata_safe)
        assert user.email not in str(audit.metadata_safe)


@pytest.mark.parametrize("changes", [{"role": "manager"}, {"is_active": False}, {"group_ids": []}])
def test_auth_changes_revoke_all_families_atomically(
    admin_env: dict[str, Any], changes: dict[str, Any]
) -> None:
    env, now = admin_env, datetime.now(UTC)
    svc, actor = _service(env), _principal(env)
    previous = _principal(env, "employee")
    with env["sf"]() as session:
        for index in range(3):
            session.add(
                RefreshSession(
                    id=uuid4(),
                    user_id=env["ids"]["employee"],
                    token_hash=f"{index + 1:064x}",
                    family_id=uuid4(),
                    expires_at=now + timedelta(days=1),
                )
            )
        session.commit()
        svc.update_user(session, principal=actor, user_id=env["ids"]["employee"], **changes)
        session.commit()
    with env["sf"]() as session:
        assert session.get(User, env["ids"]["employee"]).auth_version == 2
        assert (
            session.scalar(
                select(func.count())
                .select_from(RefreshSession)
                .where(RefreshSession.revoked_at.is_(None))
            )
            == 0
        )
        with pytest.raises(DomainError) as error:
            env["authz"].validate_principal(session, previous)
        assert error.value.status_code == 401


@pytest.mark.parametrize("first", [{"is_active": False}, {"role": "manager"}])
@pytest.mark.parametrize("second", [{"is_active": False}, {"role": "employee"}])
def test_last_two_admin_disable_and_demote_are_serialized(
    admin_env: dict[str, Any], first: dict[str, Any], second: dict[str, Any]
) -> None:
    env = admin_env
    svc, actor1, actor2 = _service(env), _principal(env), _principal(env, "admin2")
    backend: Queue[int] = Queue()

    def competitor() -> DomainError | None:
        with env["sf"]() as session:
            backend.put(session.scalar(text("SELECT pg_backend_pid()")))
            try:
                svc.update_user(session, principal=actor2, user_id=env["ids"]["admin2"], **second)
                session.commit()
            except DomainError as error:
                session.rollback()
                return error
        return None

    with env["sf"]() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        acquire_admin_membership_lock(holder)
        holder_pid = holder.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(competitor)
        try:
            _blocked(env, backend.get(timeout=5), holder_pid)
            svc.update_user(holder, principal=actor1, user_id=env["ids"]["admin"], **first)
            holder.commit()
        finally:
            holder.rollback()
        result = future.result(timeout=10)
    assert isinstance(result, DomainError)
    assert (result.status_code, result.code.value) == (409, "LAST_ACTIVE_ADMIN")
    with env["sf"]() as session:
        assert (
            session.scalar(
                select(func.count())
                .select_from(User)
                .where(User.role == "admin", User.is_active.is_(True))
            )
            == 1
        )


def test_waiting_admin_is_rechecked_after_disable(admin_env: dict[str, Any]) -> None:
    env, backend = admin_env, Queue()
    svc, actor, stale_actor = _service(env), _principal(env), _principal(env, "admin2")

    def competitor() -> DomainError | None:
        with env["sf"]() as session:
            backend.put(session.scalar(text("SELECT pg_backend_pid()")))
            try:
                svc.create_group(session, principal=stale_actor, slug="blocked-team", name="Team")
                session.commit()
            except DomainError as error:
                session.rollback()
                return error
        return None

    with env["sf"]() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        acquire_admin_membership_lock(holder)
        holder_pid = holder.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(competitor)
        try:
            _blocked(env, backend.get(timeout=5), holder_pid)
            svc.update_user(holder, principal=actor, user_id=env["ids"]["admin2"], is_active=False)
            holder.commit()
        finally:
            holder.rollback()
        result = future.result(timeout=10)
    assert isinstance(result, DomainError)
    assert result.status_code == 401
    with env["sf"]() as session:
        assert session.scalar(select(Group).where(Group.slug == "blocked-team")) is None


def test_group_visibility_and_stable_user_cursor(admin_env: dict[str, Any]) -> None:
    env, svc = admin_env, _service(admin_env)
    for role, expected in (
        ("admin", ["all", "fin", "hr"]),
        ("manager", ["all", "hr"]),
        ("employee", ["hr"]),
    ):
        actor = _principal(env, role)
        with env["sf"]() as session:
            first, cursor = svc.list_groups(session, principal=actor, limit=1)
            slugs = [group.slug for group in first]
            while cursor is not None:
                page, cursor = svc.list_groups(session, principal=actor, limit=1, cursor=cursor)
                slugs.extend(group.slug for group in page)
            assert slugs == expected
    actor = _principal(env)
    with env["sf"]() as session:
        first, cursor = svc.list_users(session, principal=actor, limit=2)
        second, last = svc.list_users(session, principal=actor, limit=2, cursor=cursor)
        assert [user.id for user in first + second] == sorted(
            [env["ids"][key] for key in ("admin", "admin2", "manager", "employee")],
            reverse=True,
        )
        assert cursor and last is None
        for invalid in ("garbage", "e30=", "WyJ4Il0="):
            with pytest.raises(DomainError) as error:
                svc.list_users(session, principal=actor, cursor=invalid)
            assert error.value.status_code == 422


def test_acl_change_removes_owner_access_and_rejects_system_all(admin_env: dict[str, Any]) -> None:
    env, svc = admin_env, _service(admin_env)
    actor, owner = _principal(env), _principal(env, "manager")
    doc_id = uuid4()
    with env["sf"]() as session:
        session.add(
            Document(id=doc_id, title="Private", owner_id=env["ids"]["manager"], status="active")
        )
        session.flush()
        session.add(DocumentACL(document_id=doc_id, group_id=env["ids"]["hr"]))
        session.commit()
        assert env["authz"].can_manage_document(session, owner, doc_id)
        svc.set_document_acl(
            session, principal=actor, document_id=doc_id, group_ids=[env["ids"]["fin"]]
        )
        session.commit()
        assert not env["authz"].can_manage_document(session, owner, doc_id)
        assert not env["authz"].can_read_document(session, owner, doc_id)
    for groups in ([], [env["ids"]["all"]], [uuid4()], [env["ids"]["hr"]] * 2):
        with env["sf"]() as session, pytest.raises(DomainError) as error:
            svc.set_document_acl(session, principal=actor, document_id=doc_id, group_ids=groups)
        assert error.value.status_code == 422
    with env["sf"]() as session:
        audit = session.scalar(select(AuditEvent).where(AuditEvent.target_id == doc_id))
        assert audit is not None and audit.action == "document.acl_updated"
        assert "Private" not in str(audit.metadata_safe)


def test_bootstrap_is_idempotent_and_does_not_reset_existing_user(
    admin_env: dict[str, Any],
) -> None:
    env, svc = admin_env, _service(admin_env)
    with env["sf"]() as session:
        existing = session.get(User, env["ids"]["employee"])
        before = (existing.password_hash, existing.role, existing.auth_version)
        result = svc.bootstrap_admin(
            session, email=existing.email, display_name="Override", password="new password 123"
        )
        session.commit()
        assert result.id == existing.id
        assert (result.password_hash, result.role, result.auth_version) == before
        new = svc.bootstrap_admin(
            session,
            email="bootstrap@example.local",
            display_name="Bootstrap",
            password="new password 123",
        )
        session.commit()
        assert new.role == "admin" and new.password_hash.startswith("$argon2id$")


def test_non_admin_mutations_reject_before_acl_validation(admin_env: dict[str, Any]) -> None:
    env, svc = admin_env, _service(admin_env)
    actor = _principal(env, "employee")
    with env["sf"]() as session, pytest.raises(DomainError) as error:
        svc.set_document_acl(session, principal=actor, document_id=uuid4(), group_ids=[])
    assert error.value.status_code == 403


def test_bootstrap_cli_reads_env_and_preserves_created_account(
    admin_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    cli = importlib.import_module("app.cli.bootstrap_admin")
    env, password = admin_env, "CLI private password 123"
    monkeypatch.setattr(cli, "get_settings", lambda: env["settings"])
    monkeypatch.setattr(cli, "create_session_factory", lambda _settings: env["sf"])
    monkeypatch.setenv("BOOTSTRAP_ADMIN_EMAIL", "CLI@EXAMPLE.LOCAL")
    monkeypatch.setenv("BOOTSTRAP_ADMIN_NAME", "CLI admin")
    monkeypatch.setenv("BOOTSTRAP_ADMIN_PASSWORD", password)
    assert cli.main([]) == 0
    with env["sf"]() as session:
        original = session.scalar(select(User).where(User.email == "cli@example.local"))
        user_id, original_hash = original.id, original.password_hash
        assert original.role == "admin"
    monkeypatch.setenv("BOOTSTRAP_ADMIN_PASSWORD", "Different password 456")
    assert cli.main([]) == 0
    with env["sf"]() as session:
        assert session.get(User, user_id).password_hash == original_hash
    output = capsys.readouterr()
    assert password not in output.out + output.err
    assert original_hash not in output.out + output.err


def test_existing_account_bootstrap_repairs_missing_system_group(admin_env: dict[str, Any]) -> None:
    env, svc = admin_env, _service(admin_env)
    with env["sf"]() as session:
        session.execute(delete(Group).where(Group.slug == "all"))
        session.commit()
        user = svc.bootstrap_admin(
            session,
            email="employee@example.local",
            display_name="Ignored",
            password="ignored password 123",
        )
        session.commit()
        assert user.role == "employee"
        system_group = session.scalar(select(Group).where(Group.slug == "all"))
        assert system_group is not None and system_group.is_system


def test_bootstrap_uses_same_admin_lock_and_never_resets_racing_account(
    admin_env: dict[str, Any],
) -> None:
    env, svc, backend = admin_env, _service(admin_env), Queue()

    def competitor() -> tuple[object, str]:
        with env["sf"]() as session:
            backend.put(session.scalar(text("SELECT pg_backend_pid()")))
            user = svc.bootstrap_admin(
                session,
                email="race@example.local",
                display_name="Second",
                password="second password 123",
            )
            session.commit()
            return user.id, user.password_hash

    with env["sf"]() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        acquire_admin_membership_lock(holder)
        holder_pid = holder.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(competitor)
        try:
            _blocked(env, backend.get(timeout=5), holder_pid)
            first = svc.bootstrap_admin(
                holder,
                email="race@example.local",
                display_name="First",
                password="first password 123",
            )
            holder.commit()
        finally:
            holder.rollback()
        assert future.result(timeout=10) == (first.id, first.password_hash)


def test_malformed_nested_cursor_is_validation_error(admin_env: dict[str, Any]) -> None:
    env, svc, actor = admin_env, _service(admin_env), _principal(admin_env)
    cursor = base64.urlsafe_b64encode(("[" * 750 + "]" * 750).encode()).decode()
    with env["sf"]() as session, pytest.raises(DomainError) as error:
        svc.list_users(session, principal=actor, cursor=cursor)
    assert error.value.status_code == 422
