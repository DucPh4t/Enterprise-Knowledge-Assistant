"""Bounded operational SQL snapshots. No application content is selected."""

from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session, sessionmaker

from app.db.models import IndexGeneration, IngestionJob, Message
from app.observability.metrics import OperationalSnapshot


def collect_snapshot(
    session_factory: sessionmaker[Session],
    *,
    now: datetime | None = None,
    unknown_generations: int = 0,
) -> OperationalSnapshot:
    with session_factory() as session:
        current = now or session.scalar(select(func.clock_timestamp())) or datetime.now(UTC)
        queued = session.scalar(
            select(func.min(IngestionJob.created_at)).where(
                IngestionJob.status.in_(["QUEUED", "RETRY_WAIT"]),
                IngestionJob.next_run_at <= current,
            )
        )
        running = (
            session.scalar(
                select(func.count())
                .select_from(IngestionJob)
                .where(IngestionJob.status == "RUNNING")
            )
            or 0
        )
        stale = (
            session.scalar(
                select(func.count())
                .select_from(IngestionJob)
                .where(IngestionJob.status == "RUNNING", IngestionJob.lease_expires_at <= current)
            )
            or 0
        )
        cleanup = (
            session.scalar(
                select(func.count())
                .select_from(IndexGeneration)
                .where(
                    IndexGeneration.status == "ABANDONED", IndexGeneration.final_swept_at.is_(None)
                )
            )
            or 0
        )
        pending = session.scalar(
            select(func.min(Message.created_at)).where(
                Message.status == "pending", Message.role == "assistant"
            )
        )
        return OperationalSnapshot(
            max(0.0, (current - queued).total_seconds()) if queued else 0.0,
            running,
            stale,
            cleanup,
            unknown_generations,
            max(0.0, (current - pending).total_seconds()) if pending else 0.0,
            current,
        )
