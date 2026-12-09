"""A04-10: real timeout/crash children persist nonretriable failed jobs.

SIGKILL here verifies worker handling of PARSE_FAILED; actual Linux memory
exhaustion producing that code is covered by test_parser_isolation_acceptance.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import cast
from uuid import UUID

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.db.models import Chunk, Document, DocumentVersion, IndexGeneration, IngestionJob
from app.workers.worker import IngestionWorker
from tests.integration.test_phase4_pg_milvus import (
    _upload_md,
    phase4_env,  # noqa: F401
)
from tests.parser_acceptance import _assert_child_gone, observe_parser_child

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


@pytest.mark.parametrize("error_code", ["PARSE_TIMEOUT", "PARSE_FAILED"])
def test_worker_real_parser_failure_persists_failed_job_without_publication(
    phase4_env: dict[str, object],  # noqa: F811
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    error_code: str,
) -> None:
    client = cast(TestClient, phase4_env["client"])
    worker = cast(IngestionWorker, phase4_env["worker"])
    sf = cast(sessionmaker[Session], phase4_env["sf"])
    ids = cast(dict[str, UUID], phase4_env["ids"])
    monkeypatch.setattr(
        worker, "_settings", worker._settings.model_copy(update={"parse_timeout_seconds": 2})
    )
    uploaded = _upload_md(
        client,
        ids["admin"],
        "Real parser timeout",
        [ids["g_all"]],
        "# Valid input\n\nTimeout containment acceptance.",
    )
    version_id, job_id = UUID(uploaded["version_id"]), UUID(uploaded["job_id"])
    with observe_parser_child(
        tmp_path, hang=error_code == "PARSE_TIMEOUT", crash=error_code == "PARSE_FAILED"
    ) as observation:
        assert worker.run_once() is True
        child = _assert_child_gone(observation)

    with sf() as session:
        job = session.get(IngestionJob, job_id)
        version = session.get(DocumentVersion, version_id)
        document = session.get(Document, UUID(uploaded["document_id"]))
        generation = session.scalar(select(IndexGeneration).where(IndexGeneration.job_id == job_id))
        assert job is not None and job.status == "FAILED"
        assert job.error_code == error_code and job.is_retriable is False
        assert job.finished_at is not None
        assert job.lease_token is None and job.lease_expires_at is None
        assert version is not None and version.status == "FAILED"
        assert version.active_index_generation_id is None
        assert document is not None and document.active_version_id is None
        assert generation is not None and generation.status == "ABANDONED"
        assert session.scalar(select(Chunk.id).where(Chunk.version_id == version_id)) is None

    retried = client.post(
        f"/api/v1/jobs/{job_id}/retry", headers={"X-Dev-User-Id": str(ids["admin"])}
    )
    assert retried.status_code == 409
    assert retried.json()["error"]["code"] == "JOB_NOT_RETRIABLE"

    recovered = _upload_md(
        client,
        ids["admin"],
        "Worker recovery",
        [ids["g_all"]],
        "# Worker recovery\n\nA subsequent healthy document must publish successfully.",
    )
    assert worker.run_once() is True
    with sf() as session:
        healthy = session.get(DocumentVersion, UUID(recovered["version_id"]))
        assert healthy is not None and healthy.status == "READY"

    if output := os.environ.get("EKA_PARSER_WORKER_EVIDENCE_PATH"):
        evidence_path = Path(output)
        results = json.loads(evidence_path.read_text()) if evidence_path.exists() else {}
        results[error_code] = {
            "status": "PASS",
            "job_status": "FAILED",
            "error_code": error_code,
            "is_retriable": False,
            "version_status": "FAILED",
            "generation_status": "ABANDONED",
            "published_chunks": 0,
            "retry_http_status": 409,
            "worker_recovery": "READY",
            "child": child,
        }
        evidence_path.write_text(
            json.dumps(
                results,
                indent=2,
            )
            + "\n"
        )
