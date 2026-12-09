"""Real PostgreSQL + Redis + Milvus integration tests for Phase 4 (A04-1..A04-24)."""

from __future__ import annotations

import contextlib
import hashlib
import json
import os
import time
from collections.abc import Generator
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Annotated, Any
from uuid import UUID, uuid4

import numpy as np
import pytest
from fastapi import Depends, Request
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event, select, text, update
from sqlalchemy.orm import Session, sessionmaker

from app.api.deps import get_current_principal, get_db_session
from app.core.config import Settings
from app.core.errors import ConflictError, DomainError
from app.db.models import (
    Base,
    Chunk,
    Document,
    DocumentVersion,
    Group,
    IndexGeneration,
    IngestionJob,
    Message,
    UploadLease,
    User,
    UserGroup,
)
from app.domain.rag import AuthoritativeChunk, Principal
from app.ingestion.chunker import WhitespaceTokenizer
from app.ingestion.models import Locator, ParsedBlock, ParsedDocument
from app.main import create_app
from app.providers.embedding import FakeEmbeddingProvider
from app.providers.llm import FakeLLMProvider
from app.providers.reranker import FakeReranker
from app.retrieval.hybrid import MilvusRetriever
from app.retrieval.milvus_store import MilvusConfig, MilvusStore, generation_vector_id
from app.retrieval.pg_repository import PgChunkRepository
from app.services.authz import AuthorizationService
from app.services.chat import ChatService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider
from app.workers.reconciler import Reconciler
from app.workers.worker import IngestionWorker, claim_next_job, heartbeat_job

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]

DEFAULT_DB_URL = "postgresql+psycopg://eka:eka_dev_password@127.0.0.1:5432/eka"


def _db_url() -> str:
    env_url = os.environ.get("DATABASE_URL", "")
    if env_url and "CHANGE_ME" not in env_url:
        return env_url
    return DEFAULT_DB_URL


@pytest.fixture()
def phase4_env(tmp_path: Path) -> Generator[dict[str, object], None, None]:
    schema_name = f"eka_it_{uuid4().hex[:12]}"
    collection_name = f"eka_it_{uuid4().hex[:12]}"
    settings = Settings(
        app_env="test",
        allow_dev_auth_bypass=True,
        allow_external_llm=False,
        llm_provider="fake",
        database_url=_db_url(),
        milvus_uri=os.environ.get("MILVUS_URI", "http://127.0.0.1:19530"),
        milvus_collection=collection_name,
        redis_url=os.environ.get("REDIS_URL", "redis://127.0.0.1:6379/0"),
        storage_root=str(tmp_path / "storage"),
        min_chunk_tokens=4,
    )
    admin_engine = create_engine(settings.database_url.get_secret_value(), pool_pre_ping=True)
    with admin_engine.begin() as conn:
        conn.execute(text(f'CREATE SCHEMA "{schema_name}"'))

    test_engine = create_engine(settings.database_url.get_secret_value(), pool_pre_ping=True)

    @event.listens_for(test_engine, "connect")
    def _set_search_path(dbapi_conn: Any, _conn_record: Any) -> None:
        # Session rollback must never undo the schema boundary on a newly opened
        # concurrent connection and silently return later operations to public.
        previous_autocommit = dbapi_conn.autocommit
        dbapi_conn.autocommit = True
        try:
            with dbapi_conn.cursor() as cur:
                cur.execute(f'SET search_path TO "{schema_name}"')
        finally:
            dbapi_conn.autocommit = previous_autocommit

    Base.metadata.create_all(test_engine)
    sf = sessionmaker(bind=test_engine, autoflush=False, expire_on_commit=False)
    storage = LocalPrivateStorageProvider(Path(settings.storage_root))
    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=collection_name,
            consistency_level="Strong",
        )
    )
    milvus.ensure_collection()
    milvus.load()

    embedder = FakeEmbeddingProvider()
    reranker = FakeReranker()
    chunk_repo = PgChunkRepository(sf)
    retriever = MilvusRetriever(
        store=milvus,
        repository=chunk_repo,
        embedder=embedder,  # type: ignore[arg-type]
        reranker=reranker,
    )
    authz = AuthorizationService()
    doc_service = DocumentService(authz=authz, storage=storage)
    chat_service = ChatService(
        session_factory=sf,
        authz=authz,
        chunk_repo=chunk_repo,
        retriever=retriever,
        llm_provider=FakeLLMProvider(),
        reranker=reranker,
        settings=settings,
    )
    worker = IngestionWorker(
        session_factory=sf,
        storage=storage,
        milvus=milvus,
        embedder=embedder,  # type: ignore[arg-type]
        tokenizer=WhitespaceTokenizer(),
        settings=settings,
    )
    reconciler = Reconciler(
        session_factory=sf,
        storage=storage,
        milvus=milvus,
        settings=settings,
    )

    app = create_app(settings)
    app.state.session_factory = sf
    app.state.storage_provider = storage
    app.state.authz_service = authz
    app.state.document_service = doc_service
    app.state.chunk_repo = chunk_repo
    app.state.retriever = retriever
    app.state.chat_service = chat_service

    # Phase 4 regression fixtures use a test-only dependency adapter. Ordinary
    # application routes no longer accept X-Dev-User-Id in Phase 5.
    def fixture_principal(
        request: Request, session: Annotated[Session, Depends(get_db_session)]
    ) -> Principal:
        return authz.resolve_dev_principal(
            session, settings, UUID(request.headers["X-Dev-User-Id"])
        )

    app.dependency_overrides[get_current_principal] = fixture_principal
    client = TestClient(app)

    # Seed isolated users and groups inside the isolated schema
    suffix = uuid4().hex[:8]
    with sf() as s:
        g_all = Group(id=uuid4(), slug="all", name="All Employees", is_system=True)
        g_hr = Group(id=uuid4(), slug=f"hr-{suffix}", name=f"HR {suffix}")
        g_fin = Group(id=uuid4(), slug=f"fin-{suffix}", name=f"Finance {suffix}")
        s.add_all([g_all, g_hr, g_fin])

        u_admin = User(
            id=uuid4(),
            email=f"admin-{suffix}@eka.local",
            display_name="Admin Test",
            password_hash="disabled",
            role="admin",
            is_active=True,
        )
        u_mgr_hr = User(
            id=uuid4(),
            email=f"mgr-hr-{suffix}@eka.local",
            display_name="HR Manager",
            password_hash="disabled",
            role="manager",
            is_active=True,
        )
        u_emp_hr = User(
            id=uuid4(),
            email=f"emp-hr-{suffix}@eka.local",
            display_name="HR Employee",
            password_hash="disabled",
            role="employee",
            is_active=True,
        )
        u_emp_fin = User(
            id=uuid4(),
            email=f"emp-fin-{suffix}@eka.local",
            display_name="Fin Employee",
            password_hash="disabled",
            role="employee",
            is_active=True,
        )
        s.add_all([u_admin, u_mgr_hr, u_emp_hr, u_emp_fin])
        s.flush()
        s.add_all(
            [
                UserGroup(user_id=u_mgr_hr.id, group_id=g_hr.id),
                UserGroup(user_id=u_emp_hr.id, group_id=g_hr.id),
                UserGroup(user_id=u_emp_fin.id, group_id=g_fin.id),
            ]
        )
        s.commit()

        ids = {
            "g_all": g_all.id,
            "g_hr": g_hr.id,
            "g_fin": g_fin.id,
            "admin": u_admin.id,
            "mgr_hr": u_mgr_hr.id,
            "emp_hr": u_emp_hr.id,
            "emp_fin": u_emp_fin.id,
        }

    try:
        yield {
            "settings": settings,
            "sf": sf,
            "storage": storage,
            "milvus": milvus,
            "doc_service": doc_service,
            "chat_service": chat_service,
            "worker": worker,
            "reconciler": reconciler,
            "client": client,
            "ids": ids,
        }
    finally:
        with contextlib.suppress(Exception):
            test_engine.dispose()
        with contextlib.suppress(Exception):
            with admin_engine.begin() as conn:
                conn.execute(text(f'DROP SCHEMA IF EXISTS "{schema_name}" CASCADE'))
            admin_engine.dispose()
        with contextlib.suppress(Exception):
            milvus.client.drop_collection(collection_name)


def _upload_md(
    client: TestClient,
    user_id: UUID,
    title: str,
    group_ids: list[UUID],
    content: str,
    filename: str = "policy.md",
) -> dict[str, str]:
    meta = json.dumps({"title": title, "group_ids": [str(g) for g in group_ids]})
    resp = client.post(
        "/api/v1/documents",
        headers={"X-Dev-User-Id": str(user_id)},
        files={"file": (filename, content.encode("utf-8"), "text/markdown")},
        data={"metadata": meta},
    )
    assert resp.status_code == 202, resp.text
    return resp.json()  # type: ignore[no-any-return]


def test_health_ready_offline_and_liveness(phase4_env: dict[str, object]) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    r_live = client.get("/api/v1/health/live")
    assert r_live.status_code == 200
    assert r_live.json() == {"status": "ok"}

    r_ready = client.get("/api/v1/health/ready")
    assert r_ready.status_code == 200
    assert r_ready.json() == {
        "status": "ready",
        "checks": {"postgres": "ok", "milvus": "ok", "redis": "ok"},
    }


def test_end_to_end_upload_worker_download_chat_and_acl(
    phase4_env: dict[str, object],
) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    worker: IngestionWorker = phase4_env["worker"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    # Employee cannot upload (403); Manager cannot upload to unowned group (403)
    meta_hr = json.dumps({"title": "Forbidden", "group_ids": [str(ids["g_hr"])]})
    r_emp = client.post(
        "/api/v1/documents",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        files={"file": ("a.md", b"# Test\nNoi dung chinh sach nghi phep.", "text/markdown")},
        data={"metadata": meta_hr},
    )
    assert r_emp.status_code == 403

    meta_fin = json.dumps({"title": "Cross Group", "group_ids": [str(ids["g_fin"])]})
    r_cross = client.post(
        "/api/v1/documents",
        headers={"X-Dev-User-Id": str(ids["mgr_hr"])},
        files={"file": ("a.md", b"# Test\nNoi dung tai chinh.", "text/markdown")},
        data={"metadata": meta_fin},
    )
    assert r_cross.status_code == 403

    # Manager uploads HR document -> 202 -> worker ingests -> READY
    up = _upload_md(
        client,
        ids["mgr_hr"],
        "Chính sách nghỉ phép HR",
        [ids["g_hr"]],
        "# Chính sách nghỉ phép\n\nNhân viên chính thức được hưởng 15 ngày nghỉ phép năm có lương.",
        filename="nghi_phep_hr.md",
    )
    doc_id = UUID(up["document_id"])
    ver_id = UUID(up["version_id"])
    job_id = UUID(up["job_id"])

    # Pending initial upload is hidden from employee listing/detail & job status (404)
    assert (
        client.get(
            f"/api/v1/documents/{doc_id}",
            headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        ).status_code
        == 404
    )
    assert (
        client.get(
            f"/api/v1/jobs/{job_id}",
            headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        ).status_code
        == 404
    )
    assert (
        client.get("/api/v1/documents", headers={"X-Dev-User-Id": str(ids["emp_hr"])}).json()[
            "total"
        ]
        == 0
    )

    assert worker.run_once() is True

    # GET /jobs/{id} requires can_manage_document -> 404 for employee, 200 for owning manager
    assert (
        client.get(
            f"/api/v1/jobs/{job_id}",
            headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        ).status_code
        == 404
    )
    r_job = client.get(
        f"/api/v1/jobs/{job_id}",
        headers={"X-Dev-User-Id": str(ids["mgr_hr"])},
    )
    assert r_job.status_code == 200
    assert r_job.json()["status"] == "SUCCEEDED"

    # Anti-enumeration: Finance employee gets 404 on GET, download, and job status
    assert (
        client.get(
            f"/api/v1/documents/{doc_id}",
            headers={"X-Dev-User-Id": str(ids["emp_fin"])},
        ).status_code
        == 404
    )
    assert (
        client.get(
            f"/api/v1/documents/{doc_id}/download",
            headers={"X-Dev-User-Id": str(ids["emp_fin"])},
        ).status_code
        == 404
    )
    assert (
        client.get(
            f"/api/v1/jobs/{job_id}",
            headers={"X-Dev-User-Id": str(ids["emp_fin"])},
        ).status_code
        == 404
    )

    # Authorized HR employee downloads with Cache-Control: no-store & RFC 5987 Content-Disposition
    r_dl = client.get(
        f"/api/v1/documents/{doc_id}/download?version_id={ver_id}",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
    )
    assert r_dl.status_code == 200
    assert r_dl.headers["cache-control"] == "no-store"
    assert "filename*=" in r_dl.headers["content-disposition"]

    # Wrong version_id on download -> 409 SOURCE_VERSION_CHANGED
    r_dl_stale = client.get(
        f"/api/v1/documents/{doc_id}/download?version_id={uuid4()}",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
    )
    assert r_dl_stale.status_code == 409
    assert r_dl_stale.json()["error"]["code"] == "SOURCE_VERSION_CHANGED"

    # Create conversation & post message -> persisted turn_index (never raw seq)
    r_conv = client.post(
        "/api/v1/conversations",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={"title": "Hỏi đáp nghỉ phép"},
    )
    assert r_conv.status_code == 201
    conv_id = r_conv.json()["id"]

    r_msg = client.post(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={
            "question": "Nhân viên chính thức được hưởng bao nhiêu ngày nghỉ phép năm?",
            "client_request_id": str(uuid4()),
            "retrieval_mode": "R3",
        },
    )
    assert r_msg.status_code == 200, r_msg.text
    msg_data = r_msg.json()
    assert msg_data["storage_status"] == "completed"
    assert msg_data["turn_index"] == 2
    assert len(msg_data["citations"]) >= 1
    first_label = msg_data["citations"][0]["label"]
    asst_id = msg_data["message_id"]

    # List messages uses turn_index and never exposes raw seq
    r_list = client.get(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
    )
    assert r_list.status_code == 200
    items = r_list.json()["items"]
    assert [it["turn_index"] for it in items] == [1, 2]
    assert "seq" not in items[0] and "seq" not in items[1]

    # Source drill-down & feedback
    r_src = client.get(
        f"/api/v1/messages/{asst_id}/sources/{first_label}",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
    )
    assert r_src.status_code == 200
    assert r_src.json()["can_download"] is True

    r_fb = client.post(
        f"/api/v1/messages/{asst_id}/feedback",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={"rating": 1, "comment": "Rất hữu ích"},
    )
    assert r_fb.status_code == 200
    assert r_fb.json()["rating"] == 1

    # Verify SEC78: if HR employee loses group membership, old message becomes redacted
    with sf() as s:
        s.execute(
            text("DELETE FROM user_groups WHERE user_id = :uid AND group_id = :gid"),
            {"uid": ids["emp_hr"], "gid": ids["g_hr"]},
        )
        s.commit()
    r_list_after = client.get(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
    )
    assert r_list_after.status_code == 200
    assert r_list_after.json()["items"][1]["visibility_status"] == "redacted"
    assert r_list_after.json()["items"][1]["citations"] == []


def test_failed_replacement_keeps_old_ready_and_retry_flow(
    phase4_env: dict[str, object],
) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    worker: IngestionWorker = phase4_env["worker"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    up1 = _upload_md(
        client,
        ids["admin"],
        "Quy định bảo mật",
        [ids["g_all"]],
        "# Bảo mật\n\nMật khẩu phải dài tối thiểu 12 ký tự và đổi định kỳ.",
    )
    doc_id = up1["document_id"]
    v1_id = UUID(up1["version_id"])
    assert worker.run_once() is True

    # Upload invalid PDF as v2 -> worker fails v2, v1 stays READY & active
    r_v2 = client.post(
        f"/api/v1/documents/{doc_id}/versions",
        headers={"X-Dev-User-Id": str(ids["admin"])},
        files={"file": ("bad.pdf", b"not-a-pdf-header", "application/pdf")},
    )
    assert r_v2.status_code == 415  # rejected at upload validation

    # Upload valid .md as v2, then force job failure to test retry & active v1 preservation
    r_v2_ok = client.post(
        f"/api/v1/documents/{doc_id}/versions",
        headers={"X-Dev-User-Id": str(ids["admin"])},
        files={
            "file": (
                "v2.md",
                b"# Bao mat v2\n\nMat khau toi thieu 16 ky tu.",
                "text/markdown",
            )
        },
    )
    assert r_v2_ok.status_code == 202
    v2_id = UUID(r_v2_ok.json()["version_id"])
    j2_id = UUID(r_v2_ok.json()["job_id"])

    def assert_current_only(current_id: UUID, excluded_id: UUID) -> None:
        with sf() as session:
            authz = AuthorizationService()
            principal, _ = authz.resolve_principal(session, ids["admin"])
            scope = authz.build_retrieval_scope(session, principal)
            assert scope.allowed_version_ids == {current_id}
            assert excluded_id not in scope.version_to_generation
        for version_id, expected in ((current_id, 200), (excluded_id, 409)):
            response = client.get(
                f"/api/v1/documents/{doc_id}/download?version_id={version_id}",
                headers={"X-Dev-User-Id": str(ids["admin"])},
            )
            assert response.status_code == expected
            if expected == 409:
                assert response.json()["error"]["code"] == "SOURCE_VERSION_CHANGED"

    assert_current_only(v1_id, v2_id)  # Pending replacement cannot be retrieved/downloaded.

    # Concurrent v3 while v2 is pending -> 409 VERSION_IN_PROGRESS
    r_v3 = client.post(
        f"/api/v1/documents/{doc_id}/versions",
        headers={"X-Dev-User-Id": str(ids["admin"])},
        files={"file": ("v3.md", b"# v3", "text/markdown")},
    )
    assert r_v3.status_code == 409
    assert r_v3.json()["error"]["code"] == "VERSION_IN_PROGRESS"

    # Retrying a live job -> 409 JOB_NOT_RETRIABLE
    r_retry_live = client.post(
        f"/api/v1/jobs/{j2_id}/retry",
        headers={"X-Dev-User-Id": str(ids["admin"])},
    )
    assert r_retry_live.status_code == 409
    assert r_retry_live.json()["error"]["code"] == "JOB_NOT_RETRIABLE"

    # Simulate failed retriable job, verify v1 is still active, then retry
    with sf() as s:
        s.execute(
            update(IngestionJob)
            .where(IngestionJob.id == j2_id)
            .values(
                status="FAILED",
                error_code="EMBEDDING_TIMEOUT",
                is_retriable=True,
                finished_at=datetime.now(UTC),
            )
        )
        s.execute(
            update(DocumentVersion).where(DocumentVersion.id == v2_id).values(status="FAILED")
        )
        s.commit()
        doc = s.get(Document, UUID(doc_id))
        assert doc is not None and doc.active_version_id == v1_id

    assert_current_only(v1_id, v2_id)  # Failed replacement still cannot displace v1.

    r_retry = client.post(
        f"/api/v1/jobs/{j2_id}/retry",
        headers={"X-Dev-User-Id": str(ids["admin"])},
    )
    assert r_retry.status_code == 202
    assert worker.run_once() is True

    with sf() as s:
        doc = s.get(Document, UUID(doc_id))
        assert doc is not None and doc.active_version_id == v2_id

    assert_current_only(v2_id, v1_id)  # Superseded v1 no longer serves current reads.


def test_stale_lease_reclaim_fencing_and_reconciler_cleanup(
    phase4_env: dict[str, object],
) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    worker: IngestionWorker = phase4_env["worker"]  # type: ignore[assignment]
    reconciler: Reconciler = phase4_env["reconciler"]  # type: ignore[assignment]
    storage: LocalPrivateStorageProvider = phase4_env["storage"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    up = _upload_md(
        client,
        ids["admin"],
        "Tài liệu lease fencing",
        [ids["g_all"]],
        "# Lease Fencing\n\nKiểm thử thu hồi lease quá hạn và fencing worker cũ.",
    )
    doc_id = UUID(up["document_id"])
    job_id = UUID(up["job_id"])

    claimed = claim_next_job(sf, lease_seconds=120, embedding_revision="fake-v1")
    assert claimed is not None and claimed.job_id == job_id
    old_token = claimed.lease_token

    # Expire lease in DB -> reconciler reclaims -> old_token is fenced out
    with sf() as s:
        s.execute(
            update(IngestionJob)
            .where(IngestionJob.id == job_id)
            .values(lease_expires_at=datetime.now(UTC) - timedelta(seconds=60))
        )
        s.commit()

    assert reconciler.reclaim_expired_jobs() >= 1
    assert heartbeat_job(sf, job_id=job_id, lease_token=old_token, lease_seconds=120) is False

    # Advance next_run_at past backoff and verify new worker finishes the reclaimed job
    with sf() as s:
        s.execute(
            update(IngestionJob)
            .where(IngestionJob.id == job_id)
            .values(next_run_at=datetime.now(UTC) - timedelta(seconds=1))
        )
        s.commit()
    assert worker.run_once() is True

    # Expired upload lease + orphan temp file cleanup
    orphan_key = uuid4()
    tmp_orphan, _, _ = storage.write_temp_bytes(orphan_key, b"orphan", max_bytes=1024)
    old_ts = time.time() - 1200
    os.utime(tmp_orphan, (old_ts, old_ts))
    with sf() as s:
        s.add(
            UploadLease(
                storage_key=orphan_key,
                uploader_id=ids["admin"],
                expires_at=datetime.now(UTC) - timedelta(minutes=30),
            )
        )
        s.commit()
    stats = reconciler.run_cycle()
    assert stats["cleaned_orphans"] >= 1
    assert not storage.temp_path(orphan_key).exists()

    # Soft delete document -> IndexGeneration becomes ABANDONED -> reconciler cleans Milvus
    r_del = client.delete(
        f"/api/v1/documents/{doc_id}",
        headers={"X-Dev-User-Id": str(ids["admin"])},
    )
    assert r_del.status_code == 204
    with sf() as s:
        gens = list(
            s.scalars(
                select(IndexGeneration).where(IndexGeneration.version_id == UUID(up["version_id"]))
            ).all()
        )
        assert all(g.status == "ABANDONED" for g in gens)
        # Backdate retired_at so final sweep executes immediately
        for g in gens:
            g.retired_at = datetime.now(UTC) - timedelta(minutes=10)
        s.commit()
    sweep_stats = reconciler.run_cycle()
    assert sweep_stats["cleaned_generations"] >= 1


def test_chat_pending_expiry_and_completion_fencing(
    phase4_env: dict[str, object],
) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    chat_service: ChatService = phase4_env["chat_service"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    r_conv = client.post(
        "/api/v1/conversations",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={"title": "Test Chat Fencing"},
    )
    conv_id = UUID(r_conv.json()["id"])

    # Insert an expired pending assistant message
    expired_asst_id = uuid4()
    with sf() as s:
        u_msg = Message(
            id=uuid4(),
            turn_index=1,
            conversation_id=conv_id,
            role="user",
            content="Old question",
            status="completed",
            client_request_id=uuid4(),
        )
        a_msg = Message(
            id=expired_asst_id,
            turn_index=2,
            conversation_id=conv_id,
            role="assistant",
            content="",
            status="pending",
            client_request_id=u_msg.client_request_id,
            request_deadline_at=datetime.now(UTC) - timedelta(minutes=5),
            pending_expires_at=datetime.now(UTC) - timedelta(minutes=1),
        )
        s.add_all([u_msg, a_msg])
        s.commit()

    # Posting a new message expires the stale pending message and succeeds
    r_msg = client.post(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={
            "question": "Câu hỏi mới sau khi hết hạn?",
            "client_request_id": str(uuid4()),
            "retrieval_mode": "R3",
        },
    )
    assert r_msg.status_code == 200
    with sf() as s:
        expired_row = s.get(Message, expired_asst_id)
        assert expired_row is not None
        assert expired_row.status == "failed"
        assert expired_row.error_code == "INTERRUPTED"

    # Completion fencing: deleting conversation prevents _commit_completion from committing
    principal = Principal(user_id=str(ids["emp_hr"]), role="employee", group_slugs=("all",))
    with sf() as s:
        chat_service.delete_conversation(s, principal, conv_id)
        s.commit()

    with pytest.raises(ConflictError) as exc_info:
        chat_service._commit_completion(
            principal=principal,
            conversation_id=conv_id,
            assistant_msg_id=uuid4(),
            client_request_id=uuid4(),
            answer="Should fail",
            answer_status="insufficient_evidence",
            direct_chunks=[],
            cited_labels=set(),
            inherited_cids=[],
        )
    assert exc_info.value.code.value == "INTERRUPTED"


def test_milvus_two_generations_and_late_write_isolation(
    phase4_env: dict[str, object],
) -> None:
    milvus: MilvusStore = phase4_env["milvus"]  # type: ignore[assignment]
    embedder = FakeEmbeddingProvider()
    doc_id = uuid4()
    ver_id = uuid4()
    chunk_id = uuid4()
    gen1 = uuid4()
    gen2 = uuid4()

    def _mk_chunk(gid: UUID) -> AuthoritativeChunk:
        return AuthoritativeChunk(
            chunk_id=chunk_id,
            document_id=doc_id,
            version_id=ver_id,
            generation_id=gid,
            title="Isolation Doc",
            fixture_id=str(doc_id),
            version_number=1,
            ordinal=0,
            effective_from=date(2026, 1, 1),
            language="vi",
            text="Nội dung chính sách cô lập generation trong Milvus.",
            text_hash="a" * 64,
            locator=Locator(page=1),
            group_slugs=["all"],
        )

    c1 = _mk_chunk(gen1)
    c2 = _mk_chunk(gen2)
    vec = np.asarray(embedder.embed_documents([c1.text]), dtype=np.float32)

    assert generation_vector_id(gen1, chunk_id) != generation_vector_id(gen2, chunk_id)
    milvus.insert_chunks([c1], vec)
    milvus.insert_chunks([c2], vec)
    # Idempotent upsert within same generation -> 2 distinct live entities (gen1, gen2)
    milvus.insert_chunks([c2], vec)
    live_rows = milvus.client.query(
        collection_name=milvus.collection,
        filter='vector_id != ""',
        output_fields=["vector_id", "index_generation_id"],
        consistency_level="Strong",
    )
    assert len(live_rows) == 2
    assert {r["index_generation_id"] for r in live_rows} == {str(gen1), str(gen2)}

    # Deleting gen1 leaves gen2 intact
    milvus.delete_by_generation([gen1])
    milvus.client.flush(milvus.collection)
    after_rows = milvus.client.query(
        collection_name=milvus.collection,
        filter='vector_id != ""',
        output_fields=["vector_id", "index_generation_id"],
        consistency_level="Strong",
    )
    assert len(after_rows) == 1
    assert after_rows[0]["index_generation_id"] == str(gen2)


def test_chat_revoke_between_history_load_and_llm_dispatch_and_deadline_expiry(
    phase4_env: dict[str, object],
) -> None:
    import asyncio

    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    worker: IngestionWorker = phase4_env["worker"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    authz: AuthorizationService = AuthorizationService()
    chunk_repo = PgChunkRepository(sf)
    milvus: MilvusStore = phase4_env["milvus"]  # type: ignore[assignment]
    settings: Settings = phase4_env["settings"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    _ = _upload_md(
        client,
        ids["mgr_hr"],
        "Tài liệu H0 bảo mật",
        [ids["g_hr"]],
        "# H0 Security\n\nQuy định phụ cấp công tác nội bộ dành riêng cho nhóm HR.",
    )
    assert worker.run_once() is True

    r_conv = client.post(
        "/api/v1/conversations",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={"title": "H0 Revoke Test"},
    )
    conv_id = UUID(r_conv.json()["id"])

    # Turn 1 succeeds
    r_t1 = client.post(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(ids["emp_hr"])},
        json={
            "question": "Phụ cấp công tác nội bộ HR quy định thế nào?",
            "client_request_id": str(uuid4()),
            "retrieval_mode": "R3",
        },
    )
    assert r_t1.status_code == 200

    # Turn 2: revoke emp_hr's group AFTER retrieval and BEFORE LLM dispatch
    llm_calls = 0

    class _CountingLLM(FakeLLMProvider):
        async def generate(self, messages: Any, config: Any) -> Any:
            nonlocal llm_calls
            llm_calls += 1
            return await super().generate(messages, config)

    base_retriever = MilvusRetriever(
        store=milvus,
        repository=chunk_repo,
        embedder=FakeEmbeddingProvider(),  # type: ignore[arg-type]
        reranker=FakeReranker(),
    )

    class _RevokeAfterSearchRetriever:
        def search(self, query: str, scope: Any, config: Any) -> Any:
            hits = base_retriever.search(query, scope, config)
            with sf() as s:
                s.execute(
                    text("DELETE FROM user_groups WHERE user_id = :uid AND group_id = :gid"),
                    {"uid": ids["emp_hr"], "gid": ids["g_hr"]},
                )
                s.commit()
            return hits

    chat_rev = ChatService(
        session_factory=sf,
        authz=authz,
        chunk_repo=chunk_repo,
        retriever=_RevokeAfterSearchRetriever(),  # type: ignore[arg-type]
        llm_provider=_CountingLLM(),
        reranker=FakeReranker(),
        settings=settings,
    )
    principal = Principal(user_id=str(ids["emp_hr"]), role="employee", group_slugs=("all", "hr"))
    with pytest.raises(ConflictError) as exc_rev:
        asyncio.run(
            chat_rev.post_message(
                principal,
                conversation_id=conv_id,
                question="Chi tiết thêm về phụ cấp đó?",
                client_request_id=uuid4(),
                retrieval_mode="R3",
            )
        )
    assert exc_rev.value.code.value == "INTERRUPTED"
    assert llm_calls == 0

    # Full-turn deadline expiry blocks external LLM call
    expired_settings = settings.model_copy(update={"chat_request_timeout_seconds": 0})
    chat_exp = ChatService(
        session_factory=sf,
        authz=authz,
        chunk_repo=chunk_repo,
        retriever=base_retriever,
        llm_provider=_CountingLLM(),
        reranker=FakeReranker(),
        settings=expired_settings,
    )
    with pytest.raises(DomainError) as exc_exp:
        asyncio.run(
            chat_exp.post_message(
                principal,
                conversation_id=conv_id,
                question="Câu hỏi khi đã hết deadline?",
                client_request_id=uuid4(),
                retrieval_mode="R3",
            )
        )
    assert exc_exp.value.code.value == "LLM_TIMEOUT"
    assert llm_calls == 0


def test_nul_sanitization_hash_and_retry_consistency(
    phase4_env: dict[str, object],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    client: TestClient = phase4_env["client"]  # type: ignore[assignment]
    worker: IngestionWorker = phase4_env["worker"]  # type: ignore[assignment]
    sf: sessionmaker[Session] = phase4_env["sf"]  # type: ignore[assignment]
    ids: dict[str, UUID] = phase4_env["ids"]  # type: ignore[assignment]

    up = _upload_md(
        client,
        ids["admin"],
        "NUL Sanitization Doc",
        [ids["g_all"]],
        "# NUL Test\n\nNoi dung goc truoc khi parse.",
        filename="nul_test.md",
    )
    ver_id = UUID(up["version_id"])

    def _fake_parse_with_nul(*_args: Any, **_kwargs: Any) -> ParsedDocument:
        return ParsedDocument(
            blocks=[
                ParsedBlock(
                    text="Doan van co ky tu\x00 NUL trong noi dung tai lieu.",
                    heading="Muc\x00 1",
                    locator=Locator(page=1, section="Muc\x00 1"),
                )
            ],
            parser_version="test-nul-v1",
            page_count=1,
        )

    import app.workers.worker as worker_mod

    monkeypatch.setattr(worker_mod, "parse_file_isolated", _fake_parse_with_nul)
    assert worker.run_once() is True

    with sf() as s:
        chunks = list(s.scalars(select(Chunk).where(Chunk.version_id == ver_id)).all())
        assert len(chunks) == 1
        ch = chunks[0]
        assert "\x00" not in ch.text
        assert ch.section is None or "\x00" not in ch.section
        expected_hash = hashlib.sha256(ch.text.encode("utf-8")).hexdigest()
        assert ch.text_hash == expected_hash
