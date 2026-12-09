"""JWT HTTP document management metadata, current ACL and cursor contracts."""

from __future__ import annotations

from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient

from app.db.models import (
    Document,
    DocumentACL,
    DocumentVersion,
    IndexGeneration,
    IngestionJob,
    User,
)
from app.main import create_app
from app.security.passwords import PasswordHasher
from app.services.auth import AuthService
from tests.integration.test_phase5_admin import admin_env as admin_env

pytestmark = pytest.mark.integration_core


class _AllowLimits:
    def check(self, *_args: Any) -> None:
        pass


@pytest.fixture()
def metadata_env(admin_env: dict[str, Any]) -> Generator[dict[str, Any], None, None]:
    env = admin_env
    password_hash = PasswordHasher(env["settings"]).hash("document test password 123")
    with env["sf"]() as session:
        for name in ("admin", "admin2", "manager", "employee"):
            user = session.get(User, env["ids"][name])
            user.password_hash = password_hash
            if name == "admin2":
                user.role = "manager"
        session.commit()
    auth = AuthService(env["settings"])
    headers = {}
    for name in ("admin", "admin2", "manager", "employee"):
        with env["sf"]() as session:
            pair = auth.login(session, f"{name}@example.local", "document test password 123")
            headers[name] = {"Authorization": "Bearer " + pair.access_token}
    app = create_app(env["settings"])
    app.state.session_factory = env["sf"]
    app.state.auth_service = auth
    app.state.rate_limiter = _AllowLimits()
    with TestClient(app) as client:
        yield {**env, "client": client, "headers": headers}


def _document(
    env: dict[str, Any],
    *,
    title: str = "Policy",
    latest_status: str = "FAILED",
    active_ready: bool = True,
    uploader: str = "manager",
    retriable: bool = True,
    job_status: str = "FAILED",
) -> tuple[UUID, UUID, UUID]:
    doc_id, latest_id, job_id = uuid4(), uuid4(), uuid4()
    now = datetime(2026, 1, 1, tzinfo=UTC)
    with env["sf"]() as session:
        document = Document(
            id=doc_id, title=title, owner_id=env["ids"]["manager"], status="active", created_at=now
        )
        session.add(document)
        session.flush()
        if active_ready:
            version_id, ready_job_id, generation_id = uuid4(), uuid4(), uuid4()
            ready = DocumentVersion(
                id=version_id,
                document_id=doc_id,
                uploaded_by=env["ids"]["manager"],
                version_number=1,
                storage_key=uuid4(),
                filename="active.md",
                mime="text/markdown",
                size_bytes=10,
                sha256="1" * 64,
                status="UPLOADED",
                effective_from=date(2026, 1, 1),
            )
            session.add(ready)
            session.flush()
            session.add(
                IngestionJob(
                    id=ready_job_id,
                    version_id=version_id,
                    status="SUCCEEDED",
                    attempt=1,
                    is_retriable=False,
                    finished_at=now,
                )
            )
            session.flush()
            session.add(
                IndexGeneration(
                    id=generation_id,
                    version_id=version_id,
                    job_id=ready_job_id,
                    lease_token=uuid4(),
                    embedding_revision="test",
                    status="PUBLISHED",
                )
            )
            session.flush()
            ready.status, ready.active_index_generation_id = "READY", generation_id
            document.active_version_id = ready.id
            session.flush()
        session.add(
            DocumentVersion(
                id=latest_id,
                document_id=doc_id,
                uploaded_by=env["ids"][uploader],
                version_number=2 if active_ready else 1,
                storage_key=uuid4(),
                filename="pending.md",
                mime="text/markdown",
                size_bytes=20,
                sha256="2" * 64,
                status=latest_status,
                effective_from=date(2026, 1, 2),
            )
        )
        session.flush()
        session.add(
            IngestionJob(
                id=job_id,
                version_id=latest_id,
                status=job_status,
                attempt=1,
                is_retriable=retriable,
                finished_at=now if job_status in {"FAILED", "SUCCEEDED"} else None,
            )
        )
        session.add(DocumentACL(document_id=doc_id, group_id=env["ids"]["hr"]))
        session.commit()
    return doc_id, latest_id, job_id


def test_latest_job_metadata_is_only_for_owner_or_admin(metadata_env: dict[str, Any]) -> None:
    env = metadata_env
    # Give the other manager ordinary HR read access, without document ownership.
    from app.db.models import UserGroup

    with env["sf"]() as session:
        session.add(UserGroup(user_id=env["ids"]["admin2"], group_id=env["ids"]["hr"]))
        session.commit()
    doc_id, latest_id, job_id = _document(env)
    for role in ("admin", "manager", "employee", "admin2"):
        detail = env["client"].get(f"/api/v1/documents/{doc_id}", headers=env["headers"][role])
        assert detail.status_code == 200, detail.text
        body = detail.json()
        listing = env["client"].get("/api/v1/documents", headers=env["headers"][role])
        assert listing.status_code == 200, listing.text
        listed = next(row for row in listing.json()["items"] if row["id"] == str(doc_id))
        for row in (body, listed):
            if role in {"admin", "manager"}:
                assert row.get("latest_version_id") == str(latest_id)
                assert row.get("latest_version_status") == "FAILED"
                assert row.get("latest_job_id") == str(job_id)
                assert row.get("can_retry") is True
            else:
                assert row.get("latest_version_id") is None
                assert row.get("latest_version_status") is None
                assert row.get("latest_job_id") is None
                assert row.get("can_retry") is False
                assert row["latest_version"]["status"] == "READY"


@pytest.mark.parametrize(
    ("uploader", "retriable", "version_status", "job_status", "owner_retry", "admin_retry"),
    [
        ("admin", True, "FAILED", "FAILED", False, True),
        ("manager", False, "FAILED", "FAILED", False, False),
        ("manager", True, "UPLOADED", "QUEUED", False, False),
    ],
)
def test_retry_projection_requires_failed_retriable_latest_upload(
    metadata_env: dict[str, Any],
    uploader: str,
    retriable: bool,
    version_status: str,
    job_status: str,
    owner_retry: bool,
    admin_retry: bool,
) -> None:
    env = metadata_env
    doc_id, _, _ = _document(
        env,
        uploader=uploader,
        retriable=retriable,
        latest_status=version_status,
        job_status=job_status,
        active_ready=False,
    )
    for role, expected in (("manager", owner_retry), ("admin", admin_retry)):
        response = env["client"].get(f"/api/v1/documents/{doc_id}", headers=env["headers"][role])
        assert response.status_code == 200, response.text
        assert response.json().get("can_retry") is expected
    assert (
        env["client"]
        .get(f"/api/v1/documents/{doc_id}", headers=env["headers"]["employee"])
        .status_code
        == 404
    )


def test_owner_losing_acl_has_no_pending_metadata_or_job_access(
    metadata_env: dict[str, Any],
) -> None:
    env = metadata_env
    doc_id, _, job_id = _document(env, active_ready=False)
    response = env["client"].put(
        f"/api/v1/documents/{doc_id}/acl",
        headers=env["headers"]["admin"],
        json={"group_ids": [str(env["ids"]["fin"])]},
    )
    assert response.status_code == 200, response.text
    for path in (f"/api/v1/documents/{doc_id}", f"/api/v1/jobs/{job_id}"):
        assert env["client"].get(path, headers=env["headers"]["manager"]).status_code == 404
    listing = env["client"].get("/api/v1/documents", headers=env["headers"]["manager"])
    assert listing.status_code == 200 and listing.json()["items"] == []


def test_metadata_uses_newest_job_instead_of_older_retriable_failure(
    metadata_env: dict[str, Any],
) -> None:
    env = metadata_env
    doc_id, version_id, old_job_id = _document(env, active_ready=False)
    newest_job_id = uuid4()
    with env["sf"]() as session:
        older = session.get(IngestionJob, old_job_id)
        session.add(
            IngestionJob(
                id=newest_job_id,
                version_id=version_id,
                status="FAILED",
                attempt=1,
                is_retriable=False,
                retry_of_job_id=old_job_id,
                created_at=older.created_at + timedelta(seconds=1),
                finished_at=older.created_at + timedelta(seconds=2),
            )
        )
        session.commit()
    response = env["client"].get(f"/api/v1/documents/{doc_id}", headers=env["headers"]["manager"])
    assert response.status_code == 200, response.text
    assert response.json()["latest_job_id"] == str(newest_job_id)
    assert response.json()["can_retry"] is False


def test_document_cursor_and_query_are_stable_and_validated(metadata_env: dict[str, Any]) -> None:
    env = metadata_env
    expected = []
    for title in ("Leave policy A", "Leave policy B", "Leave policy C", "Unrelated"):
        doc_id, _, _ = _document(env, title=title, active_ready=False)
        if title.startswith("Leave"):
            expected.append(str(doc_id))
    headers = env["headers"]["manager"]
    response = env["client"].get("/api/v1/documents?q=Leave&limit=2", headers=headers)
    assert response.status_code == 200, response.text
    first = response.json()
    assert first["total"] == 3
    assert first.get("next_cursor")
    response = env["client"].get(
        "/api/v1/documents",
        headers=headers,
        params={"q": "Leave", "limit": 2, "cursor": first["next_cursor"]},
    )
    assert response.status_code == 200, response.text
    second = response.json()
    assert [row["id"] for row in first["items"] + second["items"]] == sorted(expected, reverse=True)
    assert second["next_cursor"] is None
    for params in ({"cursor": "garbage"}, {"q": "x" * 201}):
        assert (
            env["client"].get("/api/v1/documents", headers=headers, params=params).status_code
            == 422
        )
