"""PostgreSQL SKIP LOCKED ingestion worker with heartbeat & write fencing (§6.1, P4.03D-H)."""

from __future__ import annotations

import logging
import tempfile
import threading
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from uuid import UUID, uuid4

import numpy as np
from sqlalchemy import func, select, update
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.db.models import Chunk, Document, DocumentVersion, IndexGeneration, IngestionJob
from app.db.retry import retry_transaction
from app.domain.rag import AuthoritativeChunk
from app.ingestion.chunker import (
    ChunkConfig,
    HfTokenizerProvider,
    TokenizerProvider,
    chunk_document,
)
from app.ingestion.models import IngestionError, ParsedBlock, ParsedDocument
from app.ingestion.parsers.base import ParseLimits
from app.ingestion.subprocess_runner import parse_file_isolated
from app.providers.embedding import EmbeddingProvider
from app.providers.model_client import HttpEmbeddingProvider
from app.retrieval.milvus_store import MilvusConfig, MilvusStore
from app.storage.local import LocalPrivateStorageProvider

logger = logging.getLogger("eka.workers.worker")

_TRANSIENT_CODES = frozenset(
    {
        DomainErrorCode.MILVUS_UNAVAILABLE.value,
        DomainErrorCode.MODEL_SERVICE_UNAVAILABLE.value,
        DomainErrorCode.MODEL_SERVICE_BUSY.value,
        DomainErrorCode.RETRIEVAL_UNAVAILABLE.value,
        DomainErrorCode.EMBEDDING_TIMEOUT.value,
        DomainErrorCode.LEASE_EXHAUSTED.value,
    }
)
_MAX_ATTEMPTS = 3
_RETRY_BACKOFF_SECONDS = (5, 15)


@dataclass(frozen=True)
class ClaimedJob:
    job_id: UUID
    version_id: UUID
    document_id: UUID
    generation_id: UUID
    lease_token: UUID
    storage_key: UUID
    filename: str
    sha256: str
    effective_from: object


def _db_now(session: Session) -> datetime:
    val = session.scalar(select(func.clock_timestamp()))
    assert isinstance(val, datetime)
    return val


def heartbeat_job(
    session_factory: sessionmaker[Session],
    *,
    job_id: UUID,
    lease_token: UUID,
    lease_seconds: int = 120,
) -> bool:
    """Conditional heartbeat (§6.1): returns False if lease was lost or expired."""
    with session_factory() as session:
        now = _db_now(session)
        res = session.execute(
            update(IngestionJob)
            .where(
                IngestionJob.id == job_id,
                IngestionJob.status == "RUNNING",
                IngestionJob.lease_token == lease_token,
                IngestionJob.lease_expires_at > func.clock_timestamp(),
            )
            .values(
                heartbeat_at=now,
                lease_expires_at=now + timedelta(seconds=lease_seconds),
            )
        )
        session.commit()
        return int(getattr(res, "rowcount", 0) or 0) == 1


@retry_transaction
def claim_next_job(
    session_factory: sessionmaker[Session],
    *,
    embedding_revision: str,
    lease_seconds: int = 120,
) -> ClaimedJob | None:
    """Select due candidate IDs without locks, then lock in global order (§6.1)."""
    with session_factory() as session:
        cand_ids = list(
            session.scalars(
                select(IngestionJob.id)
                .where(
                    IngestionJob.status.in_(("QUEUED", "RETRY_WAIT")),
                    IngestionJob.next_run_at <= func.clock_timestamp(),
                    IngestionJob.attempt < _MAX_ATTEMPTS,
                )
                .order_by(
                    IngestionJob.next_run_at.asc(),
                    IngestionJob.created_at.asc(),
                    IngestionJob.id.asc(),
                )
                .limit(10)
            ).all()
        )
    for jid in cand_ids:
        with session_factory() as session:
            job_ro = session.get(IngestionJob, jid)
            if job_ro is None:
                continue
            ver_ro = session.get(DocumentVersion, job_ro.version_id)
            if ver_ro is None:
                continue
            # Lock order: Document (SKIP LOCKED) -> Versions sorted UUID -> Job
            doc = session.scalar(
                select(Document)
                .where(Document.id == ver_ro.document_id)
                .with_for_update(skip_locked=True)
            )
            if doc is None or doc.status != "active":
                session.rollback()
                continue
            versions = list(
                session.scalars(
                    select(DocumentVersion)
                    .where(DocumentVersion.document_id == doc.id)
                    .order_by(DocumentVersion.id.asc())
                    .with_for_update()
                ).all()
            )
            ver = next((v for v in versions if v.id == ver_ro.id), None)
            if ver is None or ver.status not in ("UPLOADED", "PROCESSING"):
                session.rollback()
                continue
            job = session.get(IngestionJob, jid, with_for_update=True)
            now = _db_now(session)
            if (
                job is None
                or job.status not in ("QUEUED", "RETRY_WAIT")
                or job.next_run_at > now
                or job.attempt >= _MAX_ATTEMPTS
            ):
                session.rollback()
                continue

            lease_token = uuid4()
            gen_id = uuid4()
            job.status = "RUNNING"
            job.attempt += 1
            job.stage = "parsing"
            job.lease_token = lease_token
            job.lease_expires_at = now + timedelta(seconds=lease_seconds)
            job.heartbeat_at = now
            if job.started_at is None:
                job.started_at = now
            ver.status = "PROCESSING"

            gen = IndexGeneration(
                id=gen_id,
                version_id=ver.id,
                job_id=job.id,
                lease_token=lease_token,
                embedding_revision=embedding_revision,
                status="STAGING",
            )
            session.add(gen)
            session.commit()
            return ClaimedJob(
                job_id=job.id,
                version_id=ver.id,
                document_id=doc.id,
                generation_id=gen_id,
                lease_token=lease_token,
                storage_key=ver.storage_key,
                filename=ver.filename,
                sha256=ver.sha256,
                effective_from=ver.effective_from,
            )
    return None


class IngestionWorker:
    """Executes one claimed PG ingestion job with isolated parsing & fenced Milvus writes."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        storage: LocalPrivateStorageProvider,
        milvus: MilvusStore,
        embedder: EmbeddingProvider,
        tokenizer: TokenizerProvider,
        settings: Settings | None = None,
    ) -> None:
        self._sf = session_factory
        self._storage = storage
        self._milvus = milvus
        self._embedder = embedder
        self._tokenizer = tokenizer
        self._settings = settings or get_settings()

    def _abandon_generation_best_effort(self, generation_id: UUID) -> None:
        try:
            with self._sf() as session:
                gen = session.get(IndexGeneration, generation_id, with_for_update=True)
                if gen is not None and gen.status == "STAGING":
                    gen.status = "ABANDONED"
                    gen.retired_at = _db_now(session)
                    session.commit()
        except Exception:
            logger.warning("abandon_generation_failed", exc_info=True)

    def _fail_or_retry(self, claimed: ClaimedJob, error_code: str, detail: str) -> None:
        transient = error_code in _TRANSIENT_CODES
        with self._sf() as session:
            doc = session.get(Document, claimed.document_id, with_for_update=True)
            ver = session.get(DocumentVersion, claimed.version_id, with_for_update=True)
            job = session.get(IngestionJob, claimed.job_id, with_for_update=True)
            gen = session.get(IndexGeneration, claimed.generation_id, with_for_update=True)
            if job is None or job.status != "RUNNING" or job.lease_token != claimed.lease_token:
                session.rollback()
                return
            now = _db_now(session)
            if gen is not None and gen.status == "STAGING":
                gen.status = "ABANDONED"
                gen.retired_at = now
            job.lease_token = None
            job.lease_expires_at = None
            job.error_code = error_code
            job.error_detail_safe = detail[:500]
            if transient and job.attempt < _MAX_ATTEMPTS:
                backoff_idx = min(job.attempt - 1, len(_RETRY_BACKOFF_SECONDS) - 1)
                delay = _RETRY_BACKOFF_SECONDS[backoff_idx]
                job.status = "RETRY_WAIT"
                job.next_run_at = now + timedelta(seconds=delay)
                job.is_retriable = True
            else:
                job.status = "FAILED"
                job.finished_at = now
                job.is_retriable = transient
                if ver is not None and doc is not None and doc.status == "active":
                    ver.status = "FAILED"
            session.commit()

    def process_job(self, claimed: ClaimedJob) -> bool:
        """Process a single claimed job. Returns True if published, False otherwise."""
        stop_hb = threading.Event()
        lease_lost = threading.Event()

        def _hb_loop() -> None:
            while not stop_hb.wait(self._settings.worker_heartbeat_seconds):
                ok = heartbeat_job(
                    self._sf,
                    job_id=claimed.job_id,
                    lease_token=claimed.lease_token,
                    lease_seconds=self._settings.worker_lease_seconds,
                )
                if not ok:
                    lease_lost.set()
                    return

        hb_thread = threading.Thread(target=_hb_loop, daemon=True)
        hb_thread.start()
        try:
            raw_bytes = self._storage.read_final_bytes(
                claimed.storage_key, expected_sha256=claimed.sha256
            )
            suffix = Path(claimed.filename).suffix.lower() or ".txt"
            with tempfile.TemporaryDirectory(prefix="eka_parse_") as tmpdir:
                tmp_file = Path(tmpdir) / f"input{suffix}"
                tmp_file.write_bytes(raw_bytes)
                parsed = parse_file_isolated(
                    tmp_file,
                    original_filename=claimed.filename,
                    limits=ParseLimits(
                        max_upload_bytes=self._settings.max_upload_bytes,
                        max_document_pages=self._settings.max_document_pages,
                        max_extracted_text_bytes=self._settings.max_extracted_text_bytes,
                    ),
                    timeout_seconds=self._settings.parse_timeout_seconds,
                    max_memory_mb=self._settings.parse_max_memory_mb,
                )

            if lease_lost.is_set():
                self._abandon_generation_best_effort(claimed.generation_id)
                return False

            # Canonical NUL sanitization before chunking, hashing, embedding, PG & Milvus
            sanitized_blocks: list[ParsedBlock] = []
            for blk in parsed.blocks:
                clean_txt = blk.text.replace("\x00", "")
                if not clean_txt.strip():
                    continue
                clean_heading = blk.heading.replace("\x00", "") if blk.heading is not None else None
                clean_loc = (
                    blk.locator.model_copy(
                        update={"section": blk.locator.section.replace("\x00", "")}
                    )
                    if blk.locator.section is not None
                    else blk.locator
                )
                sanitized_blocks.append(
                    ParsedBlock(text=clean_txt, heading=clean_heading, locator=clean_loc)
                )
            parsed = ParsedDocument(
                blocks=sanitized_blocks,
                warnings=parsed.warnings,
                parser_version=parsed.parser_version,
                page_count=parsed.page_count,
            )

            chunk_records, _ = chunk_document(
                parsed,
                document_id=claimed.document_id,
                version_id=claimed.version_id,
                tokenizer=self._tokenizer,
                config=ChunkConfig(
                    chunk_size_tokens=self._settings.chunk_size_tokens,
                    chunk_overlap_tokens=self._settings.chunk_overlap_tokens,
                    min_chunk_tokens=self._settings.min_chunk_tokens,
                    hard_max_tokens=460,
                    max_utf8_bytes=self._settings.milvus_text_max_bytes,
                ),
            )

            # Write fencing before embedding & PG chunk persistence (§6.1)
            if not heartbeat_job(
                self._sf,
                job_id=claimed.job_id,
                lease_token=claimed.lease_token,
                lease_seconds=self._settings.worker_lease_seconds,
            ):
                self._abandon_generation_best_effort(claimed.generation_id)
                return False

            vectors_list = self._embedder.embed_documents([c.text for c in chunk_records])
            vectors = np.asarray(vectors_list, dtype=np.float32)

            # Persist immutable chunks to PG under lock + valid lease check
            with self._sf() as session:
                doc = session.get(Document, claimed.document_id, with_for_update=True)
                ver = session.get(DocumentVersion, claimed.version_id, with_for_update=True)
                job = session.get(IngestionJob, claimed.job_id, with_for_update=True)
                now = _db_now(session)
                if (
                    doc is None
                    or doc.status != "active"
                    or ver is None
                    or job is None
                    or job.status != "RUNNING"
                    or job.lease_token != claimed.lease_token
                    or job.lease_expires_at is None
                    or job.lease_expires_at <= now
                ):
                    session.rollback()
                    self._abandon_generation_best_effort(claimed.generation_id)
                    return False

                existing_chunks = list(
                    session.scalars(
                        select(Chunk)
                        .where(Chunk.version_id == ver.id)
                        .order_by(Chunk.ordinal.asc())
                    ).all()
                )
                if existing_chunks:
                    if len(existing_chunks) != len(chunk_records) or any(
                        ec.text_hash != nc.text_hash or ec.ordinal != nc.ordinal
                        for ec, nc in zip(existing_chunks, chunk_records, strict=True)
                    ):
                        session.rollback()
                        self._fail_or_retry(
                            claimed,
                            DomainErrorCode.REVISION_MISMATCH.value,
                            "Chunk set differs from existing immutable chunks for this version.",
                        )
                        return False
                else:
                    for nc in chunk_records:
                        session.add(
                            Chunk(
                                id=nc.chunk_id,
                                version_id=ver.id,
                                ordinal=nc.ordinal,
                                text=nc.text,
                                text_hash=nc.text_hash,
                                page=nc.locator.page,
                                section=nc.locator.section,
                                line_start=nc.locator.line_start,
                                line_end=nc.locator.line_end,
                                paragraph_start=nc.locator.paragraph_start,
                                paragraph_end=nc.locator.paragraph_end,
                                token_count=nc.token_count,
                            )
                        )
                ver.parser_version = parsed.parser_version
                ver.chunker_version = chunk_records[0].chunker_version
                ver.embedding_revision = self._embedder.model_revision
                job.stage = "indexing"
                session.commit()

            # Write to Milvus in fenced batches using isolated generation_id (§6.1)
            self._milvus.ensure_collection()
            self._milvus.load()
            batch_sz = 64
            auth_chunks = [
                AuthoritativeChunk(
                    chunk_id=nc.chunk_id,
                    document_id=claimed.document_id,
                    version_id=claimed.version_id,
                    generation_id=claimed.generation_id,
                    title="doc",
                    fixture_id=str(claimed.document_id),
                    version_number=1,
                    ordinal=nc.ordinal,
                    effective_from=claimed.effective_from,  # type: ignore[arg-type]
                    language="vi",
                    text=nc.text,
                    text_hash=nc.text_hash,
                    locator=nc.locator,
                    group_slugs=["all"],
                )
                for nc in chunk_records
            ]
            for start in range(0, len(auth_chunks), batch_sz):
                if not heartbeat_job(
                    self._sf,
                    job_id=claimed.job_id,
                    lease_token=claimed.lease_token,
                    lease_seconds=self._settings.worker_lease_seconds,
                ):
                    self._abandon_generation_best_effort(claimed.generation_id)
                    return False
                self._milvus.insert_chunks(
                    auth_chunks[start : start + batch_sz],
                    vectors[start : start + batch_sz],
                    batch_size=batch_sz,
                )

            # Atomic publish in one PG transaction (§6.1)
            with self._sf() as session:
                doc = session.get(Document, claimed.document_id, with_for_update=True)
                versions = list(
                    session.scalars(
                        select(DocumentVersion)
                        .where(DocumentVersion.document_id == claimed.document_id)
                        .order_by(DocumentVersion.id.asc())
                        .with_for_update()
                    ).all()
                )
                ver = next((v for v in versions if v.id == claimed.version_id), None)
                job = session.get(IngestionJob, claimed.job_id, with_for_update=True)
                gens = list(
                    session.scalars(
                        select(IndexGeneration)
                        .where(IndexGeneration.version_id.in_([v.id for v in versions]))
                        .order_by(IndexGeneration.id.asc())
                        .with_for_update()
                    ).all()
                )
                gen = next((g for g in gens if g.id == claimed.generation_id), None)
                now = _db_now(session)
                if (
                    doc is None
                    or doc.status != "active"
                    or ver is None
                    or ver.status != "PROCESSING"
                    or job is None
                    or job.status != "RUNNING"
                    or job.lease_token != claimed.lease_token
                    or job.lease_expires_at is None
                    or job.lease_expires_at <= now
                    or gen is None
                    or gen.status != "STAGING"
                ):
                    session.rollback()
                    self._abandon_generation_best_effort(claimed.generation_id)
                    return False

                for old_v in versions:
                    if old_v.id != ver.id and old_v.status == "READY":
                        old_v.status = "SUPERSEDED"
                        old_v.active_index_generation_id = None
                for old_g in gens:
                    if old_g.id != gen.id and old_g.status == "PUBLISHED":
                        old_g.status = "ABANDONED"
                        old_g.retired_at = now
                session.flush()

                gen.status = "PUBLISHED"
                ver.status = "READY"
                ver.active_index_generation_id = gen.id
                doc.active_version_id = ver.id
                job.status = "SUCCEEDED"
                job.stage = "completed"
                job.lease_token = None
                job.lease_expires_at = None
                job.finished_at = now
                session.commit()
                return True
        except IngestionError as exc:
            self._fail_or_retry(claimed, exc.ingestion_code.value, exc.message)
            return False
        except ServiceUnavailableError as exc:
            self._fail_or_retry(claimed, exc.code.value, exc.message)
            return False
        except ValueError as exc:
            code = str(exc) if str(exc) == "STORAGE_HASH_MISMATCH" else "PARSE_FAILED"
            self._fail_or_retry(claimed, code, str(exc))
            return False
        except Exception as exc:
            logger.exception("worker_unexpected_error")
            self._fail_or_retry(claimed, "INTERNAL_ERROR", type(exc).__name__)
            return False
        finally:
            stop_hb.set()
            hb_thread.join(timeout=2.0)

    def run_once(self) -> bool:
        claimed = claim_next_job(
            self._sf,
            embedding_revision=self._embedder.model_revision,
            lease_seconds=self._settings.worker_lease_seconds,
        )
        if claimed is None:
            return False
        self.process_job(claimed)
        return True


def main() -> int:
    from app.db.session import get_session_factory

    settings = get_settings()
    sf = get_session_factory()
    storage = LocalPrivateStorageProvider(settings.resolved_storage_root)
    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=settings.milvus_collection,
            consistency_level=settings.milvus_consistency_level,
            timeout_seconds=float(settings.milvus_write_timeout_seconds),
        )
    )
    embedder = HttpEmbeddingProvider(
        base_url=settings.model_service_url,
        timeout_seconds=float(settings.model_service_timeout_seconds),
        batch_size=settings.model_batch_size,
    )
    from app.core.deploy_test import fake_deploy_models
    from app.ingestion.chunker import WhitespaceTokenizer

    tokenizer = (
        WhitespaceTokenizer()
        if fake_deploy_models(settings)
        else HfTokenizerProvider(settings.embedding_model)
    )
    worker = IngestionWorker(
        session_factory=sf,
        storage=storage,
        milvus=milvus,
        embedder=embedder,
        tokenizer=tokenizer,
        settings=settings,
    )
    from app.observability.metrics import metrics, start_private_listener

    start_private_listener(role="worker")
    while True:
        worked = worker.run_once()
        metrics.poll.set(time.time())
        metrics.loop.set(time.time())
        if not worked:
            time.sleep(settings.worker_poll_seconds)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
