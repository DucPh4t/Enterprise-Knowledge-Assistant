"""Upload deadline fences against real PostgreSQL rows and private filesystem."""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from typing import Any, cast
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import func, select
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings
from app.db.models import Document, DocumentVersion, IngestionJob
from app.main import create_app
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider
from tests.integration.test_phase4_pg_milvus import (
    _upload_md,
    phase4_env,  # noqa: F401
)

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


@pytest.mark.parametrize("new_version", [False, True])
@pytest.mark.parametrize("expire_during", ["authorization", "after_finalization"])
def test_expired_upload_cannot_publish_metadata_or_promote_after_wait(
    phase4_env: dict[str, object],  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
    new_version: bool,
    expire_during: str,
) -> None:
    env = phase4_env
    ids = cast(dict[str, UUID], env["ids"])
    sf = cast(sessionmaker[Session], env["sf"])
    storage = cast(LocalPrivateStorageProvider, env["storage"])
    service = cast(DocumentService, env["doc_service"])
    authz = service._authz
    path = "/api/v1/documents"
    if new_version:
        original = _upload_md(
            cast(TestClient, env["client"]),
            ids["admin"],
            "Original",
            [ids["g_all"]],
            "# Original\n\nOriginal markdown policy.",
        )
        path += f"/{original['document_id']}/versions"
        # A failed version permits the replacement without ingestion/model work.
        with sf() as session:
            version = session.get(DocumentVersion, UUID(original["version_id"]))
            job = session.get(IngestionJob, UUID(original["job_id"]))
            assert version is not None and job is not None
            version.status = "FAILED"
            job.status = "FAILED"
            job.finished_at = session.scalar(select(func.clock_timestamp()))
            session.commit()

    with sf() as session:
        before_counts = [
            session.scalar(select(func.count()).select_from(model))
            for model in (Document, DocumentVersion, IngestionJob)
        ]
    before_files = set(storage.root.iterdir())

    if expire_during == "authorization":
        owner: Any = authz
        method = "can_manage_document" if new_version else "validate_upload_groups"
    else:
        owner = service
        method = "finalize_new_version" if new_version else "finalize_new_document"
    original_method: Callable[..., Any] = getattr(owner, method)

    def delayed(*args: Any, **kwargs: Any) -> Any:
        result = original_method(*args, **kwargs)
        time.sleep(1.05)
        return result

    monkeypatch.setattr(owner, method, delayed)
    settings = cast(Settings, env["settings"]).model_copy(update={"upload_timeout_seconds": 1})
    app = create_app(settings)
    from app.api.deps import get_current_principal

    app.dependency_overrides[get_current_principal] = cast(
        TestClient, env["client"]
    ).app.dependency_overrides[get_current_principal]
    app.state.session_factory = sf
    app.state.storage_provider = storage
    app.state.authz_service = authz
    app.state.document_service = service
    metadata = {} if new_version else {"title": "Late upload", "group_ids": [str(ids["g_all"])]}
    response = TestClient(app).post(
        path,
        headers={"X-Dev-User-Id": str(ids["admin"])},
        files={"file": ("policy.md", b"# Policy\n\nDeadline test.", "text/markdown")},
        data={"metadata": json.dumps(metadata)},
    )

    assert response.status_code == 409
    assert response.json()["error"]["code"] == "RESOURCE_BUSY"
    with sf() as session:
        assert [
            session.scalar(select(func.count()).select_from(model))
            for model in (Document, DocumentVersion, IngestionJob)
        ] == before_counts
    assert list((storage.root / "_tmp").iterdir()) == []
    if expire_during == "authorization":
        assert set(storage.root.iterdir()) == before_files
    # A rollback after promotion can leave an unreferenced orphan for the existing
    # advisory-lock reconciler; it must never create a committed document/version.
