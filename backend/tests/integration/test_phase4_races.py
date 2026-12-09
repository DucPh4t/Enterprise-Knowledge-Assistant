"""Real PG/Milvus acceptance races for A04-6/7/11/17/19/24.

Events stop operations at real transaction/external-write boundaries. PostgreSQL's
blocking graph proves contention; elapsed sleeps never decide which actor wins.
The imported fixture owns a fresh schema, collection and storage root per test.
"""

from __future__ import annotations

import os
import threading
import time
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import timedelta
from queue import Queue
from typing import Any, cast
from uuid import UUID

import numpy as np
import pytest
from sqlalchemy import delete, func, select, text, update
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings
from app.core.errors import DomainError, DomainErrorCode, ServiceUnavailableError
from app.db.locks import acquire_storage_key_lock
from app.db.models import (
    Chunk,
    Document,
    DocumentVersion,
    IndexGeneration,
    IngestionJob,
    UploadLease,
    User,
    UserGroup,
)
from app.domain.rag import AuthoritativeChunk, Principal
from app.retrieval.milvus_store import MilvusStore
from app.services.authz import AuthorizationService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider
from app.workers.reconciler import Reconciler
from app.workers.worker import IngestionWorker, claim_next_job, heartbeat_job
from tests.integration.test_phase4_pg_milvus import phase4_env  # noqa: F401

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


@dataclass(frozen=True)
class RaceEnv:
    sf: sessionmaker[Session]
    documents: DocumentService
    storage: LocalPrivateStorageProvider
    milvus: MilvusStore
    worker: IngestionWorker
    reconciler: Reconciler
    settings: Settings
    ids: dict[str, UUID]
    schema: str


@pytest.fixture()
def race_env(phase4_env: dict[str, object]) -> RaceEnv:  # noqa: F811
    sf = cast(sessionmaker[Session], phase4_env["sf"])
    with sf() as session:
        schema = cast(str, session.scalar(text("SELECT current_schema()")))
    assert schema.startswith("eka_it_")
    return RaceEnv(
        sf=sf,
        documents=cast(DocumentService, phase4_env["doc_service"]),
        storage=cast(LocalPrivateStorageProvider, phase4_env["storage"]),
        milvus=cast(MilvusStore, phase4_env["milvus"]),
        worker=cast(IngestionWorker, phase4_env["worker"]),
        reconciler=cast(Reconciler, phase4_env["reconciler"]),
        settings=cast(Settings, phase4_env["settings"]),
        ids=cast(dict[str, UUID], phase4_env["ids"]),
        schema=schema,
    )


@dataclass(frozen=True)
class Upload:
    key: UUID
    sha256: str
    size: int


def _principal(env: RaceEnv, user: str = "admin") -> Principal:
    with env.sf() as session:
        return AuthorizationService().resolve_principal(session, env.ids[user])[0]


def _stage(
    env: RaceEnv, principal: Principal, content: str = "Policy text for race tests."
) -> Upload:
    with env.sf() as session:
        key = env.documents.create_upload_lease(session, UUID(principal.user_id))
        session.commit()
    _, digest, size = env.storage.write_temp_bytes(key, content.encode(), max_bytes=1_000_000)
    return Upload(key, digest, size)


def _finalize(
    env: RaceEnv,
    session: Session,
    principal: Principal,
    upload: Upload,
    document_id: UUID | None = None,
) -> dict[str, Any]:
    kwargs = {
        "principal": principal,
        "storage_key": upload.key,
        "filename": "policy.md",
        "mime": "text/markdown",
        "size_bytes": upload.size,
        "sha256": upload.sha256,
    }
    if document_id is not None:
        return env.documents.finalize_new_version(session, document_id=document_id, **kwargs)
    return env.documents.finalize_new_document(
        session,
        title="Concurrent policy",
        group_ids=[env.ids["g_hr"]],
        **kwargs,
    )


def _create(
    env: RaceEnv, principal: Principal, content: str = "Original active policy text."
) -> dict[str, Any]:
    upload = _stage(env, principal, content)
    with env.sf() as session:
        result = _finalize(env, session, principal, upload)
        session.commit()
        return result


def _fail_job(env: RaceEnv, job_id: UUID, *, retriable: bool = True) -> None:
    """Arrange an exhausted transient failure without depending on a network outage."""
    with env.sf() as session:
        job = session.get(IngestionJob, job_id)
        assert job is not None
        version = session.get(DocumentVersion, job.version_id)
        assert version is not None
        version.status = "FAILED"
        job.status = "FAILED"
        job.attempt = 3
        job.is_retriable = retriable
        job.error_code = "MILVUS_UNAVAILABLE" if retriable else "PARSE_FAILED"
        job.finished_at = session.scalar(select(func.clock_timestamp()))
        session.commit()


def _transaction(
    env: RaceEnv,
    action: Callable[[Session], Any],
    *,
    barrier: threading.Barrier | None = None,
    backend_pid: Queue[int] | None = None,
) -> Any:
    with env.sf() as session:
        assert session.scalar(text("SELECT current_schema()")) == env.schema
        if backend_pid is not None:
            backend_pid.put(cast(int, session.scalar(text("SELECT pg_backend_pid()"))))
        if barrier is not None:
            barrier.wait(timeout=10)
        try:
            result = action(session)
            session.commit()
            return result
        except DomainError as exc:
            session.rollback()
            return exc


def _assert_blocked(env: RaceEnv, blocked_pid: int, blocker_pid: int) -> None:
    deadline = time.monotonic() + 5
    with env.sf() as session:
        while time.monotonic() < deadline:
            blockers = session.scalar(text("SELECT pg_blocking_pids(:pid)"), {"pid": blocked_pid})
            if blocker_pid in blockers:
                return
            # Poll the actual lock graph, never infer ordering from elapsed time.
            threading.Event().wait(0.01)
    pytest.fail(f"Backend {blocked_pid} never blocked on backend {blocker_pid}")


def _rows(env: RaceEnv, generation_id: UUID) -> list[dict[str, Any]]:
    return cast(
        list[dict[str, Any]],
        env.milvus.client.query(
            collection_name=env.milvus.collection,
            filter=f'index_generation_id == "{generation_id}"',
            output_fields=["vector_id", "chunk_id", "text"],
            consistency_level="Strong",
            limit=1000,
        ),
    )


def _chunks(env: RaceEnv) -> list[tuple[Any, ...]]:
    with env.sf() as session:
        return [
            tuple(row)
            for row in session.execute(
                select(
                    Chunk.id,
                    Chunk.version_id,
                    Chunk.ordinal,
                    Chunk.text,
                    Chunk.text_hash,
                    Chunk.page,
                    Chunk.section,
                    Chunk.line_start,
                    Chunk.line_end,
                    Chunk.paragraph_start,
                    Chunk.paragraph_end,
                    Chunk.token_count,
                ).order_by(Chunk.id)
            ).all()
        ]


def test_concurrent_connection_keeps_isolated_schema_after_first_rollback(
    race_env: RaceEnv,
) -> None:
    env = race_env

    def rollback_first_transaction() -> None:
        with env.sf() as session:
            assert session.scalar(text("SELECT current_schema()")) == env.schema
            session.rollback()
            assert session.scalar(text("SELECT current_schema()")) == env.schema
            assert session.scalar(select(func.count()).select_from(User)) == 4
        with env.sf() as reused:
            assert reused.scalar(text("SELECT current_schema()")) == env.schema
            assert reused.get(User, env.ids["mgr_hr"]) is not None

    # Keep the original connection checked out, forcing a fresh concurrent connection.
    with env.sf() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        assert holder.scalar(text("SELECT current_schema()")) == env.schema
        pool.submit(rollback_first_transaction).result(timeout=5)


def test_simultaneous_version_finalization_has_one_pending_version(race_env: RaceEnv) -> None:
    """Removing document serialization must not allow both uploads to commit."""
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    _fail_job(env, original["job_id"])
    uploads = [_stage(env, principal, f"Replacement policy candidate {i}.") for i in range(2)]
    barrier = threading.Barrier(2)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [
            pool.submit(
                _transaction,
                env,
                lambda session, upload=upload: _finalize(
                    env, session, principal, upload, original["document_id"]
                ),
                barrier=barrier,
            )
            for upload in uploads
        ]
        results = [future.result(timeout=15) for future in futures]
    accepted = [result for result in results if isinstance(result, dict)]
    rejected = [result for result in results if isinstance(result, DomainError)]
    assert len(accepted) == len(rejected) == 1
    assert rejected[0].code.value == "VERSION_IN_PROGRESS"
    with env.sf() as session:
        versions = session.scalars(
            select(DocumentVersion).order_by(DocumentVersion.version_number)
        ).all()
        assert [version.version_number for version in versions] == [1, 2]
        assert [version.status for version in versions] == ["FAILED", "UPLOADED"]
        assert versions[1].id == accepted[0]["version_id"]
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == 2
        assert session.scalar(select(func.count()).select_from(UploadLease)) == 1
        winner_key = versions[1].storage_key
    for upload in uploads:
        assert env.storage.final_path(upload.key).exists() == (upload.key == winner_key)
        assert env.storage.temp_path(upload.key).exists() == (upload.key != winner_key)


def test_simultaneous_manual_retries_share_one_successor(
    race_env: RaceEnv,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A retry race must return one new job and one replay of that same job."""
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    claimed = claim_next_job(env.sf, embedding_revision="fake-v1")
    assert claimed is not None and claimed.job_id == original["job_id"]
    real_insert = env.milvus.insert_chunks

    def write_with_lost_response(
        chunks: list[AuthoritativeChunk],
        vectors: np.ndarray,
        *,
        batch_size: int = 64,
    ) -> int:
        real_insert(chunks, vectors, batch_size=batch_size)
        raise ServiceUnavailableError(
            "Simulated lost acknowledgement after the actual write.",
            code=DomainErrorCode.MILVUS_UNAVAILABLE,
        )

    with monkeypatch.context() as patch:
        patch.setattr(env.milvus, "insert_chunks", write_with_lost_response)
        assert not env.worker.process_job(claimed)
    immutable_chunks = _chunks(env)
    assert len(immutable_chunks) == 1
    assert len(_rows(env, claimed.generation_id)) == 1
    _fail_job(env, original["job_id"])
    barrier = threading.Barrier(2)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [
            pool.submit(
                _transaction,
                env,
                lambda session: env.documents.retry_job(
                    session, principal=principal, job_id=original["job_id"]
                ),
                barrier=barrier,
            )
            for _ in range(2)
        ]
        results = [future.result(timeout=15) for future in futures]
    assert all(isinstance(result, dict) for result in results), results
    assert results[0]["job_id"] == results[1]["job_id"]
    assert sorted(result["replayed"] for result in results) == [False, True]
    with env.sf() as session:
        jobs = session.scalars(select(IngestionJob)).all()
        assert len(jobs) == 2
        successor = next(job for job in jobs if job.retry_of_job_id is not None)
        assert successor.retry_of_job_id == original["job_id"]
        assert successor.id == results[0]["job_id"]
        assert successor.status == "QUEUED"
        assert session.get(DocumentVersion, original["version_id"]).status == "UPLOADED"
    assert env.worker.run_once()
    assert _chunks(env) == immutable_chunks
    with env.sf() as session:
        version = session.get(DocumentVersion, original["version_id"])
        assert version.status == "READY"
        assert version.active_index_generation_id != claimed.generation_id
        published = _rows(env, version.active_index_generation_id)
        assert len(published) == 1
        assert published[0]["chunk_id"] == str(immutable_chunks[0][0])
    # The retry writes its new generation without a version-wide delete of the retired one.
    assert len(_rows(env, claimed.generation_id)) == 1


@pytest.mark.parametrize("rejection", ["older_version", "nonretriable"])
def test_manual_retry_rejects_obsolete_or_permanent_failure(
    race_env: RaceEnv,
    rejection: str,
) -> None:
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    _fail_job(env, original["job_id"], retriable=rejection != "nonretriable")
    if rejection == "older_version":
        upload = _stage(env, principal)
        with env.sf() as session:
            replacement = _finalize(env, session, principal, upload, original["document_id"])
            session.commit()
        _fail_job(env, replacement["job_id"])
    with env.sf() as session:
        before = session.scalar(select(func.count()).select_from(IngestionJob))
    result = _transaction(
        env,
        lambda session: env.documents.retry_job(
            session, principal=principal, job_id=original["job_id"]
        ),
    )
    assert isinstance(result, DomainError)
    assert result.code.value == (
        "VERSION_NOT_LATEST" if rejection == "older_version" else "JOB_NOT_RETRIABLE"
    )
    with env.sf() as session:
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == before
        assert session.get(DocumentVersion, original["version_id"]).status == "FAILED"


@pytest.mark.parametrize("mutation", ["finalize", "retry", "delete", "title"])
def test_user_mutations_wait_for_document_lock_then_return_resource_busy(
    race_env: RaceEnv,
    mutation: str,
) -> None:
    """SKIP LOCKED in a user mutation would silently bypass this conflict."""
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    _fail_job(env, original["job_id"])
    upload = _stage(env, principal)
    service = DocumentService(
        authz=AuthorizationService(),
        storage=env.storage,
        db_lock_timeout_ms=500,
    )

    def action(session: Session) -> Any:
        if mutation == "finalize":
            return service.finalize_new_version(
                session,
                principal=principal,
                document_id=original["document_id"],
                storage_key=upload.key,
                filename="policy.md",
                mime="text/markdown",
                size_bytes=upload.size,
                sha256=upload.sha256,
            )
        if mutation == "retry":
            return service.retry_job(session, principal=principal, job_id=original["job_id"])
        if mutation == "delete":
            return service.soft_delete_document(
                session, principal=principal, document_id=original["document_id"]
            )
        return service.update_title(
            session, principal=principal, document_id=original["document_id"], title="Blocked title"
        )

    backend_pid: Queue[int] = Queue()
    with ThreadPoolExecutor(max_workers=1) as pool, env.sf() as holder:
        holder.get(Document, original["document_id"], with_for_update=True)
        holder_pid = cast(int, holder.scalar(text("SELECT pg_backend_pid()")))
        try:
            future = pool.submit(_transaction, env, action, backend_pid=backend_pid)
            _assert_blocked(env, backend_pid.get(timeout=5), holder_pid)
            result = future.result(timeout=5)
            assert isinstance(result, DomainError)
            assert result.code.value == "RESOURCE_BUSY"
        finally:
            holder.rollback()
    with env.sf() as session:
        document = session.get(Document, original["document_id"])
        assert document.status == "active"
        assert document.title == "Concurrent policy"
        assert session.get(DocumentVersion, original["version_id"]).status == "FAILED"
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == 1
        assert session.get(UploadLease, upload.key) is not None
    assert env.storage.temp_path(upload.key).exists()


def test_background_claim_skips_locked_document_and_claims_next_candidate(
    race_env: RaceEnv,
) -> None:
    env = race_env
    principal = _principal(env)
    first = _create(env, principal)
    second = _create(env, principal)
    with env.sf() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        holder.get(Document, first["document_id"], with_for_update=True)
        try:
            future = pool.submit(claim_next_job, env.sf, embedding_revision="fake-v1")
            claimed = future.result(timeout=5)
            assert claimed is not None and claimed.job_id == second["job_id"]
        finally:
            holder.rollback()
    with env.sf() as session:
        assert session.get(IngestionJob, first["job_id"]).status == "QUEUED"
        assert session.get(IngestionJob, second["job_id"]).status == "RUNNING"


def test_finalization_and_orphan_cleanup_share_storage_lock(
    race_env: RaceEnv,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Cleanup scanning an already-promoted orphan must wait for its PG reference."""
    env = race_env
    principal = _principal(env)
    upload = _stage(env, principal)
    promoted = threading.Event()
    allow_commit = threading.Event()
    original_promote = env.storage.promote_temp_to_final

    def promote_and_pause(key: UUID) -> Any:
        path = original_promote(key)
        old = time.time() - 1200
        os.utime(path, (old, old))
        promoted.set()
        assert allow_commit.wait(timeout=10)
        return path

    monkeypatch.setattr(env.storage, "promote_temp_to_final", promote_and_pause)
    finalizer_pid: Queue[int] = Queue()
    cleanup_pid: Queue[int] = Queue()
    original_lock = acquire_storage_key_lock

    def observe_cleanup_lock(session: Session, key: UUID) -> None:
        cleanup_pid.put(cast(int, session.scalar(text("SELECT pg_backend_pid()"))))
        original_lock(session, key)

    monkeypatch.setattr("app.workers.reconciler.acquire_storage_key_lock", observe_cleanup_lock)
    with ThreadPoolExecutor(max_workers=2) as pool:
        finalization = pool.submit(
            _transaction,
            env,
            lambda session: _finalize(env, session, principal, upload),
            backend_pid=finalizer_pid,
        )
        try:
            assert promoted.wait(timeout=5)
            cleanup = pool.submit(env.reconciler.cleanup_expired_leases_and_orphans)
            _assert_blocked(env, cleanup_pid.get(timeout=5), finalizer_pid.get(timeout=5))
        finally:
            allow_commit.set()
        result = finalization.result(timeout=10)
        assert isinstance(result, dict), result
        assert cleanup.result(timeout=10) == 0
    assert env.storage.read_final_bytes(upload.key, expected_sha256=upload.sha256)
    with env.sf() as session:
        assert session.get(DocumentVersion, result["version_id"]).storage_key == upload.key
        assert session.get(UploadLease, upload.key) is None
    assert env.reconciler.cleanup_expired_leases_and_orphans() == 0
    assert env.storage.final_path(upload.key).exists()


@pytest.mark.parametrize("expired", [False, True], ids=["live-lease", "expired-lease"])
def test_orphan_cleanup_holds_storage_lock_before_finalization(
    race_env: RaceEnv,
    monkeypatch: pytest.MonkeyPatch,
    expired: bool,
) -> None:
    env = race_env
    principal = _principal(env)
    upload = _stage(env, principal)
    old = time.time() - 1200
    os.utime(env.storage.temp_path(upload.key), (old, old))
    if expired:
        with env.sf() as session:
            session.execute(
                update(UploadLease)
                .where(UploadLease.storage_key == upload.key)
                .values(expires_at=func.clock_timestamp() - text("interval '1 second'"))
            )
            session.commit()
    cleanup_locked = threading.Event()
    allow_cleanup = threading.Event()
    cleanup_pid: Queue[int] = Queue()
    finalizer_pid: Queue[int] = Queue()

    def lock_then_pause(session: Session, key: UUID) -> None:
        acquire_storage_key_lock(session, key)
        cleanup_pid.put(cast(int, session.scalar(text("SELECT pg_backend_pid()"))))
        cleanup_locked.set()
        assert allow_cleanup.wait(timeout=10)

    monkeypatch.setattr("app.workers.reconciler.acquire_storage_key_lock", lock_then_pause)
    with ThreadPoolExecutor(max_workers=2) as pool:
        cleanup = pool.submit(env.reconciler.cleanup_expired_leases_and_orphans)
        try:
            assert cleanup_locked.wait(timeout=5)
            finalization = pool.submit(
                _transaction,
                env,
                lambda session: _finalize(env, session, principal, upload),
                backend_pid=finalizer_pid,
            )
            _assert_blocked(env, finalizer_pid.get(timeout=5), cleanup_pid.get(timeout=5))
        finally:
            allow_cleanup.set()
        assert cleanup.result(timeout=10) == int(expired)
        result = finalization.result(timeout=10)
    if expired:
        assert isinstance(result, DomainError) and result.code.value == "RESOURCE_BUSY"
        assert not env.storage.final_path(upload.key).exists()
    else:
        assert isinstance(result, dict), result
        assert env.storage.read_final_bytes(upload.key, expected_sha256=upload.sha256)
    with env.sf() as session:
        assert session.scalar(select(func.count()).select_from(DocumentVersion)) == int(not expired)
        assert session.get(UploadLease, upload.key) is None
    assert not env.storage.temp_path(upload.key).exists()


@pytest.mark.parametrize("revocation", ["inactive", "membership", "role"])
@pytest.mark.parametrize("replacement", [False, True], ids=["new-document", "new-version"])
def test_finalization_rechecks_authorization_after_storage_lock_wait(
    race_env: RaceEnv,
    revocation: str,
    replacement: bool,
) -> None:
    """A principal authorized before body streaming cannot authorize a later commit."""
    env = race_env
    principal = _principal(env, "mgr_hr")
    document_id = None
    if replacement:
        original = _create(env, principal)
        document_id = original["document_id"]
        _fail_job(env, original["job_id"])
    upload = _stage(env, principal)
    backend_pid: Queue[int] = Queue()

    def finalize_with_loaded_user(session: Session) -> dict[str, Any]:
        # Authorization and mutation can share a request Session. Keep an ORM
        # identity alive across the lock wait to exercise the real refresh boundary.
        loaded_user = session.get(User, env.ids["mgr_hr"])
        assert loaded_user is not None and loaded_user.is_active
        return _finalize(env, session, principal, upload, document_id)

    with ThreadPoolExecutor(max_workers=1) as pool, env.sf() as holder:
        acquire_storage_key_lock(holder, upload.key)
        holder_pid = cast(int, holder.scalar(text("SELECT pg_backend_pid()")))
        try:
            future = pool.submit(
                _transaction,
                env,
                finalize_with_loaded_user,
                backend_pid=backend_pid,
            )
            _assert_blocked(env, backend_pid.get(timeout=5), holder_pid)
            with env.sf() as revoke:
                assert revoke.scalar(text("SELECT current_schema()")) == env.schema
                if revocation == "membership":
                    change = revoke.execute(
                        delete(UserGroup).where(UserGroup.user_id == env.ids["mgr_hr"])
                    )
                else:
                    values = (
                        {"is_active": False} if revocation == "inactive" else {"role": "employee"}
                    )
                    change = revoke.execute(
                        update(User).where(User.id == env.ids["mgr_hr"]).values(**values)
                    )
                assert change.rowcount == 1
                revoke.commit()
        finally:
            holder.commit()
        result = future.result(timeout=10)
    assert isinstance(result, DomainError), result
    assert result.status_code in (403, 404)
    with env.sf() as session:
        assert session.scalar(select(func.count()).select_from(DocumentVersion)) == int(replacement)
        assert session.scalar(select(func.count()).select_from(IngestionJob)) == int(replacement)
        assert session.get(UploadLease, upload.key) is not None
    assert env.storage.temp_path(upload.key).exists()
    assert not env.storage.final_path(upload.key).exists()


@pytest.mark.parametrize("loss", ["expired-lease", "document-deleted"])
def test_worker_is_fenced_between_milvus_batches_and_final_sweep_preserves_history(
    race_env: RaceEnv,
    monkeypatch: pytest.MonkeyPatch,
    loss: str,
) -> None:
    """After batch 1/3 loses its lease, no later batch or stale publish is allowed."""
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    assert env.worker.run_once()
    with env.sf() as session:
        old_generation = session.get(
            DocumentVersion, original["version_id"]
        ).active_index_generation_id
    assert old_generation is not None
    active_before = _rows(env, old_generation)
    assert len(active_before) == 1

    # Distinct Markdown headings create exactly 130 real parser/chunker sections.
    content = "\n\n".join(
        f"# Section {i}\n\nPolicy item {i} requires manager review before approval."
        for i in range(130)
    )
    upload = _stage(env, principal, content)
    with env.sf() as session:
        replacement = _finalize(env, session, principal, upload, original["document_id"])
        session.commit()
    claimed = claim_next_job(env.sf, embedding_revision="fake-v1")
    assert claimed is not None and claimed.job_id == replacement["job_id"]

    batch_inserted = threading.Event()
    allow_next_batch = threading.Event()
    real_insert = env.milvus.insert_chunks
    captured: list[tuple[list[AuthoritativeChunk], np.ndarray]] = []

    def insert_then_pause(
        chunks: list[AuthoritativeChunk],
        vectors: np.ndarray,
        *,
        batch_size: int = 64,
    ) -> int:
        count = real_insert(chunks, vectors, batch_size=batch_size)
        if chunks[0].generation_id == claimed.generation_id:
            captured.append((list(chunks), vectors.copy()))
            batch_inserted.set()
            assert allow_next_batch.wait(timeout=15)
        return count

    monkeypatch.setattr(env.milvus, "insert_chunks", insert_then_pause)
    with ThreadPoolExecutor(max_workers=1) as pool:
        processing = pool.submit(env.worker.process_job, claimed)
        try:
            assert batch_inserted.wait(timeout=15)
            assert len(_rows(env, claimed.generation_id)) == 64
            history = _chunks(env)
            assert len(history) == 131
            with env.sf() as session:
                scope = AuthorizationService().build_retrieval_scope(session, principal)
                assert scope.allowed_version_ids == {original["version_id"]}
                assert scope.version_to_generation == {original["version_id"]: old_generation}
            if loss == "expired-lease":
                with env.sf() as session:
                    session.execute(
                        update(IngestionJob)
                        .where(IngestionJob.id == claimed.job_id)
                        .values(
                            lease_expires_at=func.clock_timestamp() - text("interval '1 second'")
                        )
                    )
                    session.commit()
                assert not heartbeat_job(
                    env.sf,
                    job_id=claimed.job_id,
                    lease_token=claimed.lease_token,
                    lease_seconds=120,
                )
                assert env.reconciler.reclaim_expired_jobs() == 1
            else:
                with env.sf() as session:
                    env.documents.soft_delete_document(
                        session, principal=principal, document_id=original["document_id"]
                    )
                    session.commit()
        finally:
            allow_next_batch.set()
        assert processing.result(timeout=10) is False
    # Only the first 64 of 130 vectors exist; stopping only at publish would write all 130.
    assert len(_rows(env, claimed.generation_id)) == 64
    assert _chunks(env) == history
    with env.sf() as session:
        document = session.get(Document, original["document_id"])
        version = session.get(DocumentVersion, replacement["version_id"])
        job = session.get(IngestionJob, claimed.job_id)
        generation = session.get(IndexGeneration, claimed.generation_id)
        assert generation.status == "ABANDONED"
        assert version.active_index_generation_id is None
        assert job.lease_token is None and job.lease_expires_at is None
        if loss == "expired-lease":
            assert document.active_version_id == original["version_id"]
            assert job.status == "RETRY_WAIT"
            session.execute(
                update(IngestionJob)
                .where(IngestionJob.id == job.id)
                .values(next_run_at=func.clock_timestamp() - text("interval '1 second'"))
            )
            session.commit()
        else:
            assert document.status == "deleted" and document.active_version_id is None
            assert version.status == "DELETED"
            assert job.status == "FAILED" and job.error_code == "DOCUMENT_DELETED"

    # Retry the same logical version in a new generation, preserving every immutable PG chunk.
    survivor = _create(env, principal, "Unrelated active policy must survive all cleanup.")
    if loss == "expired-lease":
        fresh = claim_next_job(env.sf, embedding_revision="fake-v1")
        assert fresh is not None and fresh.job_id == claimed.job_id
        assert env.worker.process_job(fresh)
        assert _chunks(env) == history
        assert len(_rows(env, fresh.generation_id)) == 130
        assert {row["chunk_id"] for row in _rows(env, fresh.generation_id)} == {
            str(row[0]) for row in history if row[1] == replacement["version_id"]
        }
        with env.sf() as session:
            scope = AuthorizationService().build_retrieval_scope(session, principal)
            assert original["version_id"] not in scope.allowed_version_ids
            assert scope.version_to_generation[replacement["version_id"]] == fresh.generation_id
    assert env.worker.run_once()
    with env.sf() as session:
        active = session.get(DocumentVersion, survivor["version_id"]).active_index_generation_id
    assert active is not None
    survivor_vectors = _rows(env, active)
    with env.sf() as session:
        published_ids = session.scalars(
            select(IndexGeneration.id).where(IndexGeneration.status == "PUBLISHED")
        ).all()
    published_vectors = {
        generation_id: {row["vector_id"] for row in _rows(env, generation_id)}
        for generation_id in published_ids
    }
    assert all(published_vectors.values())
    history = _chunks(env)

    first_cleanup = env.reconciler.cleanup_abandoned_generations()
    assert first_cleanup >= 1
    assert _rows(env, claimed.generation_id) == []
    assert _rows(env, active) == survivor_vectors
    for generation_id, vector_ids in published_vectors.items():
        assert {row["vector_id"] for row in _rows(env, generation_id)} == vector_ids
    assert _chunks(env) == history
    with env.sf() as session:
        generation = session.get(IndexGeneration, claimed.generation_id)
        assert generation.last_cleanup_at is not None and generation.final_swept_at is None
    assert env.reconciler.cleanup_abandoned_generations() == 0

    # A delayed external write after the immediate cleanup is confined to its retired generation.
    first_chunks, first_vectors = captured[0]
    real_insert(first_chunks, first_vectors)
    assert len(_rows(env, claimed.generation_id)) == 64
    assert env.reconciler.cleanup_abandoned_generations() == 0
    with env.sf() as session:
        session.execute(
            update(IndexGeneration)
            .where(IndexGeneration.status == "ABANDONED")
            .values(retired_at=func.clock_timestamp() - text("interval '1 day'"))
        )
        session.commit()
    assert env.reconciler.cleanup_abandoned_generations() >= 1
    assert _rows(env, claimed.generation_id) == []
    assert _rows(env, active) == survivor_vectors
    for generation_id, vector_ids in published_vectors.items():
        assert {row["vector_id"] for row in _rows(env, generation_id)} == vector_ids
    assert _chunks(env) == history
    with env.sf() as session:
        swept_at = session.get(IndexGeneration, claimed.generation_id).final_swept_at
        assert swept_at is not None
        assert session.get(IndexGeneration, active).status == "PUBLISHED"
    assert env.reconciler.cleanup_abandoned_generations() == 0
    with env.sf() as session:
        assert session.get(IndexGeneration, claimed.generation_id).final_swept_at == swept_at


def test_generation_cleanup_preserves_live_staging_vectors(
    race_env: RaceEnv,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    claimed = claim_next_job(env.sf, embedding_revision="fake-v1")
    assert claimed is not None and claimed.job_id == original["job_id"]
    inserted = threading.Event()
    allow_publish = threading.Event()
    real_insert = env.milvus.insert_chunks

    def insert_and_pause(
        chunks: list[AuthoritativeChunk],
        vectors: np.ndarray,
        *,
        batch_size: int = 64,
    ) -> int:
        count = real_insert(chunks, vectors, batch_size=batch_size)
        inserted.set()
        assert allow_publish.wait(timeout=10)
        return count

    monkeypatch.setattr(env.milvus, "insert_chunks", insert_and_pause)
    with ThreadPoolExecutor(max_workers=1) as pool:
        processing = pool.submit(env.worker.process_job, claimed)
        try:
            assert inserted.wait(timeout=10)
            before = _rows(env, claimed.generation_id)
            assert len(before) == 1
            with env.sf() as session:
                assert session.get(IndexGeneration, claimed.generation_id).status == "STAGING"
            assert env.reconciler.cleanup_abandoned_generations() == 0
            assert _rows(env, claimed.generation_id) == before
        finally:
            allow_publish.set()
        assert processing.result(timeout=10)
    assert _rows(env, claimed.generation_id) == before
    with env.sf() as session:
        assert session.get(IndexGeneration, claimed.generation_id).status == "PUBLISHED"


def test_final_sweep_respects_configured_margin_and_keeps_tombstone(race_env: RaceEnv) -> None:
    """A hardcoded sweep margin would allow deletion before the configured horizon."""
    env = race_env
    principal = _principal(env)
    original = _create(env, principal)
    assert env.worker.run_once()
    with env.sf() as session:
        generation_id = session.get(
            DocumentVersion, original["version_id"]
        ).active_index_generation_id
        env.documents.soft_delete_document(
            session, principal=principal, document_id=original["document_id"]
        )
        session.commit()
    assert generation_id is not None
    history = _chunks(env)
    configured = env.settings.model_copy(
        update={
            "worker_lease_seconds": 120,
            "model_service_timeout_seconds": 60,
            "milvus_write_timeout_seconds": 30,
            "generation_final_sweep_margin_seconds": 600,
        }
    )
    reconciler = Reconciler(
        session_factory=env.sf,
        storage=env.storage,
        milvus=env.milvus,
        settings=configured,
    )
    assert reconciler.cleanup_abandoned_generations() == 1
    with env.sf() as session:
        generation = session.get(IndexGeneration, generation_id)
        # 220s exceeds max(120,60,30)+60, but is below max(...)+600.
        generation.retired_at = session.scalar(select(func.clock_timestamp())) - timedelta(
            seconds=220
        )
        session.commit()
    assert reconciler.cleanup_abandoned_generations() == 0
    with env.sf() as session:
        generation = session.get(IndexGeneration, generation_id)
        assert generation.final_swept_at is None
        generation.retired_at = session.scalar(select(func.clock_timestamp())) - timedelta(
            seconds=800
        )
        session.commit()
    assert reconciler.cleanup_abandoned_generations() == 1
    assert _rows(env, generation_id) == []
    assert _chunks(env) == history
    assert reconciler.cleanup_abandoned_generations() == 0
    with env.sf() as session:
        generation = session.get(IndexGeneration, generation_id)
        assert generation.status == "ABANDONED"
        assert generation.final_swept_at is not None
