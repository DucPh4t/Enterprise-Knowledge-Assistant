"""Local private UUID-keyed binary storage provider (P4.03A, SEC57)."""

from __future__ import annotations

import hashlib
import os
import time
from pathlib import Path
from uuid import UUID

from app.core.errors import DomainErrorCode, NotFoundError, PayloadTooLargeError


class LocalPrivateStorageProvider:
    """Private filesystem storage keyed strictly by server-generated UUIDs."""

    def __init__(self, root: Path) -> None:
        self._root = root.resolve()
        self._tmp = self._root / "_tmp"
        self._root.mkdir(parents=True, exist_ok=True, mode=0o700)
        self._tmp.mkdir(parents=True, exist_ok=True, mode=0o700)

    @property
    def root(self) -> Path:
        return self._root

    def _safe_path(self, base: Path, storage_key: UUID) -> Path:
        candidate = (base / str(storage_key)).resolve()
        if candidate.parent != base.resolve() or candidate.is_symlink():
            raise ValueError("Invalid storage key path")
        return candidate

    def temp_path(self, storage_key: UUID) -> Path:
        return self._safe_path(self._tmp, storage_key)

    def final_path(self, storage_key: UUID) -> Path:
        return self._safe_path(self._root, storage_key)

    def write_temp_bytes(
        self, storage_key: UUID, data: bytes, *, max_bytes: int
    ) -> tuple[Path, str, int]:
        if len(data) > max_bytes:
            raise PayloadTooLargeError("Tệp tải lên vượt quá kích thước cho phép.")
        tmp = self.temp_path(storage_key)
        tmp.write_bytes(data)
        os.chmod(tmp, 0o600)
        digest = hashlib.sha256(data).hexdigest()
        return tmp, digest, len(data)

    def promote_temp_to_final(self, storage_key: UUID) -> Path:
        tmp = self.temp_path(storage_key)
        final = self.final_path(storage_key)
        if not tmp.is_file():
            raise NotFoundError(
                "Không tìm thấy tệp tạm để hoàn tất tải lên.",
                code=DomainErrorCode.STORAGE_MISSING,
            )
        os.replace(tmp, final)
        os.chmod(final, 0o600)
        return final

    def read_final_bytes(self, storage_key: UUID, *, expected_sha256: str | None = None) -> bytes:
        final = self.final_path(storage_key)
        if not final.is_file() or final.is_symlink():
            raise NotFoundError(
                "Tệp tài liệu không còn tồn tại trong kho lưu trữ.",
                code=DomainErrorCode.STORAGE_MISSING,
            )
        data = final.read_bytes()
        if expected_sha256 is not None:
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected_sha256:
                raise ValueError("STORAGE_HASH_MISMATCH")
        return data

    def delete_if_exists(self, storage_key: UUID, *, temp_only: bool = False) -> bool:
        deleted = False
        tmp = self.temp_path(storage_key)
        if tmp.exists() and not tmp.is_symlink():
            tmp.unlink()
            deleted = True
        if not temp_only:
            final = self.final_path(storage_key)
            if final.exists() and not final.is_symlink():
                final.unlink()
                deleted = True
        return deleted

    def list_old_keys(self, *, older_than_seconds: int = 900) -> list[tuple[UUID, bool]]:
        """Return (storage_key, is_temp) for files older than grace period (§6.1.2)."""
        cutoff = time.time() - older_than_seconds
        out: list[tuple[UUID, bool]] = []
        for folder, is_temp in ((self._tmp, True), (self._root, False)):
            if not folder.is_dir():
                continue
            for entry in folder.iterdir():
                if entry.name == "_tmp" or entry.is_symlink() or not entry.is_file():
                    continue
                try:
                    key = UUID(entry.name)
                except ValueError:
                    continue
                if entry.stat().st_mtime <= cutoff:
                    out.append((key, is_temp))
        return out
