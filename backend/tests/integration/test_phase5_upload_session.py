"""Recheck JWT session state after real upload/lifecycle lock waits."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from queue import Queue
from typing import Any
from uuid import UUID

import pytest
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.core.errors import AuthRequiredError, DomainError, ForbiddenError
from app.db.locks import acquire_storage_key_lock
from app.db.models import Document, DocumentVersion, Group, IngestionJob, User
from app.domain.rag import Principal
from app.services.auth import revoke_all_user_sessions
from app.services.authz import AuthorizationService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider
from tests.integration.test_auth_sessions import PASSWORD, _assert_blocked
from tests.integration.test_auth_sessions import auth_env as auth_env

pytestmark = pytest.mark.integration_core


def _stage(
    env: dict[str, Any], service: DocumentService, storage: LocalPrivateStorageProvider
) -> dict[str, Any]:
    with env["sf"]() as session:
        key = service.create_upload_lease(session, env["user_id"])
        session.commit()
    _, digest, size = storage.write_temp_bytes(
        key, b"# Synthetic upload\n\nPolicy text.", max_bytes=1024
    )
    return {
        "storage_key": key,
        "filename": "policy.md",
        "mime": "text/markdown",
        "size_bytes": size,
        "sha256": digest,
    }


def _prepare(
    env: dict[str, Any], tmp_path: Path, operation: str
) -> tuple[DocumentService, LocalPrivateStorageProvider, Principal, dict[str, Any], UUID | None]:
    authz = AuthorizationService()
    storage = LocalPrivateStorageProvider(tmp_path / "documents")
    service = DocumentService(authz=authz, storage=storage)
    with env["sf"]() as session:
        user = session.get(User, env["user_id"])
        user.role = "admin" if operation == "delete" else "manager"
        session.commit()
        cli = authz.resolve_principal(session, user.id)[0]
        group_id = session.scalar(select(Group.id).where(Group.slug == "hr"))
    doc_id = None
    if operation != "document":
        staged = _stage(env, service, storage)
        with env["sf"]() as session:
            result = service.finalize_new_document(
                session, principal=cli, title="Original title", group_ids=[group_id], **staged
            )
            session.commit()
            doc_id = result["document_id"]
            version = session.get(DocumentVersion, result["version_id"])
            version.status = "FAILED"
            job = session.get(IngestionJob, result["job_id"])
            job.status = "FAILED"
            job.is_retriable = True
            job.error_code = "MODEL_SERVICE_UNAVAILABLE"
            job.finished_at = session.scalar(select(func.clock_timestamp()))
            session.commit()
    args = _stage(env, service, storage) if operation in {"document", "version"} else {}
    args["group_id"] = group_id
    return service, storage, cli, args, doc_id


def _mutate(
    service: DocumentService,
    session: Session,
    principal: Principal,
    operation: str,
    args: dict[str, Any],
    doc_id: UUID | None,
) -> Any:
    upload = {key: value for key, value in args.items() if key != "group_id"}
    if operation == "document":
        return service.finalize_new_document(
            session, principal=principal, title="New title", group_ids=[args["group_id"]], **upload
        )
    assert doc_id is not None
    if operation == "version":
        return service.finalize_new_version(
            session, principal=principal, document_id=doc_id, **upload
        )
    if operation == "title":
        return service.update_title(
            session, principal=principal, document_id=doc_id, title="Changed"
        )
    if operation == "delete":
        return service.soft_delete_document(session, principal=principal, document_id=doc_id)
    job_id = session.scalar(select(IngestionJob.id).where(IngestionJob.retry_of_job_id.is_(None)))
    return service.retry_job(session, principal=principal, job_id=job_id)


@pytest.mark.parametrize("operation", ["document", "version", "title", "delete", "retry"])
@pytest.mark.parametrize("revocation", ["logout", "replay", "auth_version"])
def test_lifecycle_rechecks_session_after_blocked_lock_before_any_mutation(
    auth_env: dict[str, Any], tmp_path: Path, operation: str, revocation: str
) -> None:
    env = auth_env
    service, storage, _, args, doc_id = _prepare(env, tmp_path, operation)
    with env["sf"]() as session:
        pair = env["auth"].login(session, "person@eka.local", PASSWORD)
        principal = env["auth"].authenticate(session, pair.access_token)
        if revocation == "replay":
            env["auth"].refresh(session, pair.refresh_token)
    pids: Queue[int] = Queue()

    def mutate() -> Any:
        with env["sf"]() as session:
            pids.put(session.scalar(text("SELECT pg_backend_pid()")))
            try:
                result = _mutate(service, session, principal, operation, args, doc_id)
                session.commit()
                return result
            except DomainError as error:
                session.rollback()
                return error

    upload = operation in {"document", "version"}
    with env["sf"]() as blocker, ThreadPoolExecutor(max_workers=1) as pool:
        if upload:
            acquire_storage_key_lock(blocker, args["storage_key"])
        else:
            blocker.scalar(select(User).where(User.id == env["user_id"]).with_for_update())
        blocking_pid = blocker.scalar(text("SELECT pg_backend_pid()"))
        future = pool.submit(mutate)
        _assert_blocked(env, pids.get(timeout=5), blocking_pid)

        def revoke(session: Session) -> None:
            if revocation == "logout":
                env["auth"].logout(session, pair.refresh_token, None)
            elif revocation == "replay":
                with pytest.raises(AuthRequiredError):
                    env["auth"].refresh(session, pair.refresh_token)
            else:
                user = session.scalar(
                    select(User).where(User.id == env["user_id"]).with_for_update()
                )
                user.auth_version += 1
                revoke_all_user_sessions(session, user.id)
                session.commit()

        if upload:
            with env["sf"]() as revoker:
                revoke(revoker)
            blocker.commit()
        else:
            revoke(blocker)
        result = future.result(timeout=10)

    assert isinstance(result, AuthRequiredError), result
    assert result.status_code == 401
    with env["sf"]() as session:
        original_count = int(operation != "document")
        assert session.scalar(select(func.count()).select_from(Document)) == original_count
        assert session.scalar(select(func.count()).select_from(DocumentVersion)) == original_count
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == original_count
        if doc_id is not None:
            document = session.get(Document, doc_id)
            assert document.status == "active"
            assert document.title == "Original title"
    if upload:
        assert storage.temp_path(args["storage_key"]).is_file()
        assert not storage.final_path(args["storage_key"]).exists()


@pytest.mark.parametrize("operation", ["document", "version"])
def test_current_cli_principal_without_sid_can_finalize_manager_upload(
    auth_env: dict[str, Any], tmp_path: Path, operation: str
) -> None:
    service, storage, cli, args, doc_id = _prepare(auth_env, tmp_path, operation)
    assert cli.session_family_id is None
    with auth_env["sf"]() as session:
        result = _mutate(service, session, cli, operation, args, doc_id)
        session.commit()
        assert result["status"] == "QUEUED"
    assert storage.final_path(args["storage_key"]).is_file()


def test_current_employee_still_receives_forbidden_for_new_upload(
    auth_env: dict[str, Any], tmp_path: Path
) -> None:
    service, _, cli, args, _ = _prepare(auth_env, tmp_path, "document")
    with auth_env["sf"]() as session:
        user = session.get(User, auth_env["user_id"])
        user.role = "employee"
        session.commit()
        cli = AuthorizationService().resolve_principal(session, user.id)[0]
        with pytest.raises(ForbiddenError):
            _mutate(service, session, cli, "document", args, None)
