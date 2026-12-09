"""Argon2id passwords with process-wide bounded memory consumption."""

from __future__ import annotations

import secrets
from collections.abc import Iterator
from contextlib import contextmanager
from functools import lru_cache
from threading import BoundedSemaphore

from pwdlib import PasswordHash
from pwdlib.exceptions import HashVerificationError, UnknownHashError

from app.core.config import Settings
from app.core.errors import ServiceUnavailableError

_HASH_SLOTS = BoundedSemaphore(2)
_HASH_WAIT_SECONDS = 5.0


@contextmanager
def _hash_slot() -> Iterator[None]:
    if not _HASH_SLOTS.acquire(timeout=_HASH_WAIT_SECONDS):
        raise ServiceUnavailableError("Dịch vụ xác thực đang bận. Vui lòng thử lại.")
    try:
        yield
    finally:
        _HASH_SLOTS.release()


class PasswordHasher:
    """Never trim/normalize passwords; bounds count Unicode code points."""

    def __init__(self, settings: Settings | None = None) -> None:
        self._minimum = settings.password_min_length if settings else 12
        self._maximum = settings.password_max_length if settings else 128
        self._hasher = PasswordHash.recommended()

    def hash(self, password: str) -> str:
        if not self._minimum <= len(password) <= self._maximum:
            raise ValueError("Mật khẩu phải có từ 12 đến 128 ký tự.")
        with _hash_slot():
            return self._hasher.hash(password)

    def verify(self, password: str, encoded: str) -> bool:
        if not self._minimum <= len(password) <= self._maximum:
            return False
        with _hash_slot():
            try:
                return self._hasher.verify(password, encoded)
            except (HashVerificationError, UnknownHashError):
                return False

    def dummy_verify(self, password: str) -> None:
        """Perform equivalent password work when no usable account hash exists."""
        self.verify(password, _dummy_hash())


@lru_cache(maxsize=1)
def _dummy_hash() -> str:
    return PasswordHasher().hash(secrets.token_urlsafe(32))
