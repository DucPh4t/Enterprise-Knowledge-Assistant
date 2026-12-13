"""Bounded retries for complete DB-only operations that own and close their transaction.

Never wrap operations with storage/Milvus/LLM side effects or reuse a failed Session.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from functools import wraps

from sqlalchemy.exc import OperationalError

from app.observability.metrics import record_deadlock_retry


def retry_transaction[**P, T](operation: Callable[P, T]) -> Callable[P, T]:
    @wraps(operation)
    def wrapped(*args: P.args, **kwargs: P.kwargs) -> T:
        for attempt in range(3):
            try:
                return operation(*args, **kwargs)
            except OperationalError as exc:
                if getattr(exc.orig, "sqlstate", None) not in {"40P01", "40001"} or attempt == 2:
                    raise
                record_deadlock_retry()
                time.sleep(0.05 * 2**attempt)
        raise AssertionError("Unreachable")

    return wrapped
