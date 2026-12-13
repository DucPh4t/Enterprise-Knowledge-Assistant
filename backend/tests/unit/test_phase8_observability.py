import asyncio
from datetime import UTC, datetime

import pytest


def test_snapshot_and_queue_metrics_have_only_closed_labels():
    from app.observability.metrics import Metrics, OperationalSnapshot

    metrics = Metrics()
    metrics.publish_snapshot(OperationalSnapshot(3, 2, 1, 4, 1, 8, datetime.now(UTC)))
    text = metrics.render().decode()
    for name in (
        "ingestion_oldest_queued_age_seconds",
        "generation_cleanup_backlog",
        "unknown_generation_count",
        "pending_chat_age_seconds",
    ):
        assert name in text
    assert 'ingestion_jobs{state="running"} 2.0' in text
    metrics.collect_failed()
    assert "operational_collection_success 0.0" in metrics.render().decode()
    assert "generation_cleanup_backlog 4.0" in metrics.render().decode()
    with pytest.raises(ValueError):
        metrics.queue_depths({"question=SECRET": 1})


def test_actual_retry_counter_only_for_retryable_transaction_failures():
    from sqlalchemy.exc import OperationalError

    from app.db.retry import retry_transaction
    from app.observability.metrics import metrics

    calls = []

    class DeadlockError(Exception):
        sqlstate = "40P01"

    @retry_transaction
    def operation():
        calls.append(1)
        if len(calls) < 3:
            raise OperationalError("statement", {}, DeadlockError())
        return 7

    assert operation() == 7 and len(calls) == 3
    assert "db_deadlock_retries_total 2.0" in metrics.render().decode()


def test_model_scheduler_snapshot_is_safe_and_initially_empty():
    from app.model_service_main import PriorityInferenceScheduler

    scheduler = PriorityInferenceScheduler()
    assert asyncio.run(scheduler.queue_depths()) == {"interactive": 0, "ingest": 0}
