"""Maintenance reconciler: stale leases, bounded generation cleanup, orphans & chat expiry."""

from __future__ import annotations

import logging
import time
from datetime import datetime, timedelta
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.core.errors import DomainErrorCode
from app.db.locks import acquire_chat_admission_lock, acquire_storage_key_lock
from app.db.models import (
    Conversation,
    Document,
    DocumentVersion,
    IndexGeneration,
    IngestionJob,
    Message,
    UploadLease,
)
from app.retrieval.milvus_store import MilvusConfig, MilvusStore
from app.storage.local import LocalPrivateStorageProvider

logger = logging.getLogger("eka.workers.reconciler")


def _db_now(session: Session) -> datetime:
    val = session.scalar(select(func.clock_timestamp()))
    assert isinstance(val, datetime)
    return val


class Reconciler:
    """Implements §6.1.2, §6.1.3, and §6.2 recovery & bounded cleanup invariants."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        storage: LocalPrivateStorageProvider,
        milvus: MilvusStore | None = None,
        settings: Settings | None = None,
    ) -> None:
        self._sf = session_factory
        self._storage = storage
        self._milvus = milvus
        self._settings = settings or get_settings()

    def reclaim_expired_jobs(self) -> int:
        reclaimed = 0
        with self._sf() as session:
            stale_ids = list(
                session.scalars(
                    select(IngestionJob.id).where(
                        IngestionJob.status == "RUNNING",
                        IngestionJob.lease_expires_at <= func.clock_timestamp(),
                    )
                ).all()
            )
        for jid in stale_ids:
            with self._sf() as session:
                j_ro = session.get(IngestionJob, jid)
                if j_ro is None:
                    continue
                v_ro = session.get(DocumentVersion, j_ro.version_id)
                if v_ro is None:
                    continue
                doc = session.scalar(
                    select(Document)
                    .where(Document.id == v_ro.document_id)
                    .with_for_update(skip_locked=True)
                )
                if doc is None:
                    session.rollback()
                    continue
                ver = session.get(DocumentVersion, v_ro.id, with_for_update=True)
                job = session.get(IngestionJob, jid, with_for_update=True)
                now = _db_now(session)
                if (
                    job is None
                    or job.status != "RUNNING"
                    or job.lease_expires_at is None
                    or job.lease_expires_at > now
                ):
                    session.rollback()
                    continue
                gens = list(
                    session.scalars(
                        select(IndexGeneration)
                        .where(IndexGeneration.job_id == job.id)
                        .with_for_update()
                    ).all()
                )
                for g in gens:
                    if g.status == "STAGING":
                        g.status = "ABANDONED"
                        g.retired_at = now
                job.lease_token = None
                job.lease_expires_at = None
                job.error_code = DomainErrorCode.LEASE_EXHAUSTED.value
                job.error_detail_safe = "Worker lease expired."
                if job.attempt < 3 and doc.status == "active":
                    job.status = "RETRY_WAIT"
                    job.next_run_at = now + timedelta(seconds=5)
                    job.is_retriable = True
                else:
                    job.status = "FAILED"
                    job.finished_at = now
                    job.is_retriable = doc.status == "active"
                    if ver is not None and doc.status == "active":
                        ver.status = "FAILED"
                session.commit()
                reclaimed += 1
        return reclaimed

    def cleanup_abandoned_generations(self) -> int:
        """Bounded two-pass cleanup (§6.1.3): immediate + single final sweep."""
        if self._milvus is None:
            return 0
        sweep_delay = (
            max(
                self._settings.worker_lease_seconds,
                self._settings.model_service_timeout_seconds,
                self._settings.milvus_write_timeout_seconds,
            )
            + self._settings.generation_final_sweep_margin_seconds
        )
        cleaned = 0
        with self._sf() as session:
            candidates = list(
                session.scalars(
                    select(IndexGeneration.id)
                    .where(
                        IndexGeneration.status == "ABANDONED",
                        IndexGeneration.final_swept_at.is_(None),
                    )
                    .limit(50)
                ).all()
            )
        for gid in candidates:
            with self._sf() as session:
                gen = session.get(IndexGeneration, gid, with_for_update=True)
                if gen is None or gen.status != "ABANDONED" or gen.final_swept_at is not None:
                    session.rollback()
                    continue
                now = _db_now(session)
                needs_first = gen.last_cleanup_at is None
                ready_for_final = gen.retired_at is not None and now >= gen.retired_at + timedelta(
                    seconds=sweep_delay
                )
                if not needs_first and not ready_for_final:
                    session.rollback()
                    continue
                self._milvus.delete_by_generation([gen.id])
                gen.last_cleanup_at = now
                if ready_for_final:
                    gen.final_swept_at = now
                session.commit()
                cleaned += 1
        return cleaned

    def find_unknown_milvus_generations(self, *, strict: bool = False) -> list[UUID]:
        """Identify Milvus index_generation_ids absent from PG index_generations (§6.1.3)."""
        if self._milvus is None:
            return []
        try:
            self._milvus.load()
            rows = self._milvus._client.query(
                collection_name=self._milvus._cfg.collection,
                filter="",
                output_fields=["index_generation_id"],
                limit=10000,
                timeout=self._milvus._cfg.timeout_seconds,
            )
        except Exception:
            if strict:
                raise
            return []
        if strict and len(rows) >= 10000:
            raise RuntimeError("Unknown-generation scan incomplete at bounded limit")
        milvus_gids = {UUID(str(r["index_generation_id"])) for r in rows}
        if not milvus_gids:
            return []
        with self._sf() as session:
            known = set(
                session.scalars(
                    select(IndexGeneration.id).where(IndexGeneration.id.in_(list(milvus_gids)))
                ).all()
            )
        return sorted(milvus_gids - known, key=str)

    def expire_stale_pending_chats(self) -> int:
        with self._sf() as session:
            acquire_chat_admission_lock(session)
            stale_msgs = list(
                session.scalars(
                    select(Message).where(
                        Message.role == "assistant",
                        Message.status == "pending",
                        Message.pending_expires_at <= func.clock_timestamp(),
                    )
                ).all()
            )
            if not stale_msgs:
                session.commit()
                return 0
            conv_ids = sorted({m.conversation_id for m in stale_msgs}, key=str)
            _ = list(
                session.scalars(
                    select(Conversation)
                    .where(Conversation.id.in_(conv_ids))
                    .order_by(Conversation.id.asc())
                    .with_for_update()
                ).all()
            )
            count = 0
            for m in stale_msgs:
                locked_m = session.get(Message, m.id, with_for_update=True)
                if locked_m is not None and locked_m.status == "pending":
                    locked_m.status = "failed"
                    locked_m.error_code = DomainErrorCode.INTERRUPTED.value
                    locked_m.request_deadline_at = None
                    locked_m.pending_expires_at = None
                    count += 1
            session.commit()
            return count

    def cleanup_expired_leases_and_orphans(self, *, older_than_seconds: int = 900) -> int:
        removed = 0
        for key, is_temp in self._storage.list_old_keys(older_than_seconds=older_than_seconds):
            with self._sf() as session:
                acquire_storage_key_lock(session, key)
                now = _db_now(session)
                lease = session.get(UploadLease, key, with_for_update=True)
                if lease is not None and lease.expires_at > now:
                    session.commit()
                    continue
                ref = session.scalar(
                    select(DocumentVersion.id).where(DocumentVersion.storage_key == key)
                )
                if ref is not None:
                    if lease is not None:
                        session.delete(lease)
                        session.commit()
                    continue
                if self._storage.delete_if_exists(key, temp_only=is_temp):
                    removed += 1
                if lease is not None:
                    session.delete(lease)
                session.commit()
        return removed

    def run_cycle(self) -> dict[str, int]:
        return {
            "reclaimed_jobs": self.reclaim_expired_jobs(),
            "cleaned_generations": self.cleanup_abandoned_generations(),
            "expired_chats": self.expire_stale_pending_chats(),
            "cleaned_orphans": self.cleanup_expired_leases_and_orphans(),
        }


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
        )
    )
    rec = Reconciler(session_factory=sf, storage=storage, milvus=milvus, settings=settings)
    from app.observability.collector import collect_snapshot
    from app.observability.metrics import metrics, start_private_listener

    start_private_listener(role="reconciler")
    while True:
        rec.run_cycle()
        metrics.loop.set(time.time())
        try:
            unknown = len(rec.find_unknown_milvus_generations(strict=True))
            metrics.publish_snapshot(collect_snapshot(sf, unknown_generations=unknown))
        except Exception:
            metrics.collect_failed()
        time.sleep(settings.reconcile_interval_seconds)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
