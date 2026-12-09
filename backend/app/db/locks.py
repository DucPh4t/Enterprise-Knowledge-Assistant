"""Normative global lock ordering and PostgreSQL advisory lock helpers (§6.1, §6.2)."""

from __future__ import annotations

import hashlib
from uuid import UUID

from sqlalchemy import text
from sqlalchemy.orm import Session

# Global lock order (§6.1):
# 1. admin-membership advisory lock
# 2. storage-key advisory lock
# 3. chat-admission advisory lock
# 4. user rows (sorted UUID)
# 5. conversation row
# 6. document row
# 7. version rows (sorted UUID)
# 8. job rows
# 9. generation rows
# 10. message rows

_ADMIN_LOCK_KEY = 0x454B4101  # 'EKA\x01'


def _uuid_to_signed_bigint(namespace: int, value: UUID) -> int:
    digest = hashlib.sha256(f"{namespace}:{value}".encode()).digest()[:8]
    raw = int.from_bytes(digest, "big", signed=False)
    return raw - (1 << 64) if raw >= (1 << 63) else raw


def acquire_admin_membership_lock(session: Session) -> None:
    """Level 1 lock: serialize last-active-admin mutations."""
    session.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": _ADMIN_LOCK_KEY})


def acquire_storage_key_lock(session: Session, storage_key: UUID) -> None:
    """Level 2 lock: serialize upload finalization & orphan file cleanup per storage UUID."""
    key = _uuid_to_signed_bigint(2, storage_key)
    session.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": key})


def acquire_chat_admission_lock(session: Session) -> None:
    """Level 3 lock: serialize chat reservation, expiry & global inflight count."""
    session.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": 0x454B4103})
