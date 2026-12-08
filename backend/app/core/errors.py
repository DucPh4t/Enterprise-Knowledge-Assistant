"""Centralized domain error hierarchy matching the HTTP API contract (§10)."""

from __future__ import annotations

from enum import StrEnum
from typing import Any


class DomainErrorCode(StrEnum):
    """Canonical public error codes."""

    AUTH_REQUIRED = "AUTH_REQUIRED"
    FORBIDDEN = "FORBIDDEN"
    NOT_FOUND = "NOT_FOUND"
    DOCUMENT_NOT_FOUND = "DOCUMENT_NOT_FOUND"
    VERSION_IN_PROGRESS = "VERSION_IN_PROGRESS"
    VERSION_NOT_LATEST = "VERSION_NOT_LATEST"
    JOB_NOT_RETRIABLE = "JOB_NOT_RETRIABLE"
    CHAT_IN_PROGRESS = "CHAT_IN_PROGRESS"
    IDEMPOTENCY_CONFLICT = "IDEMPOTENCY_CONFLICT"
    SOURCE_VERSION_CHANGED = "SOURCE_VERSION_CHANGED"
    INTERRUPTED = "INTERRUPTED"
    RESOURCE_BUSY = "RESOURCE_BUSY"
    LAST_ACTIVE_ADMIN = "LAST_ACTIVE_ADMIN"
    UPLOAD_TOO_LARGE = "UPLOAD_TOO_LARGE"
    UNSUPPORTED_MEDIA_TYPE = "UNSUPPORTED_MEDIA_TYPE"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    FUTURE_EFFECTIVE_DATE_UNSUPPORTED = "FUTURE_EFFECTIVE_DATE_UNSUPPORTED"
    RATE_LIMITED = "RATE_LIMITED"
    CHAT_CAPACITY_EXCEEDED = "CHAT_CAPACITY_EXCEEDED"
    GENERATION_INVALID = "GENERATION_INVALID"
    RETRIEVAL_UNAVAILABLE = "RETRIEVAL_UNAVAILABLE"
    RETRIEVAL_SCOPE_TOO_LARGE = "RETRIEVAL_SCOPE_TOO_LARGE"
    MODEL_SERVICE_BUSY = "MODEL_SERVICE_BUSY"
    EXTERNAL_LLM_DISABLED = "EXTERNAL_LLM_DISABLED"
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"
    LLM_TIMEOUT = "LLM_TIMEOUT"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"


class DomainError(Exception):
    """Base domain exception mapped to the normalized HTTP error envelope."""

    def __init__(
        self,
        *,
        code: DomainErrorCode,
        message: str,
        status_code: int,
        details: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code
        self.details = details
        self.headers = headers


class ConfigurationError(ValueError):
    """Raised when startup configuration violates normative safety or invariant checks."""


class AuthRequiredError(DomainError):
    def __init__(self, message: str = "Yêu cầu xác thực.") -> None:
        super().__init__(code=DomainErrorCode.AUTH_REQUIRED, message=message, status_code=401)


class ForbiddenError(DomainError):
    def __init__(self, message: str = "Không có quyền thực hiện thao tác này.") -> None:
        super().__init__(code=DomainErrorCode.FORBIDDEN, message=message, status_code=403)


class NotFoundError(DomainError):
    def __init__(
        self,
        message: str = "Không tìm thấy tài nguyên.",
        *,
        code: DomainErrorCode = DomainErrorCode.NOT_FOUND,
    ) -> None:
        super().__init__(code=code, message=message, status_code=404)


class ConflictError(DomainError):
    def __init__(
        self,
        *,
        code: DomainErrorCode,
        message: str,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(code=code, message=message, status_code=409, details=details)


class ValidationDomainError(DomainError):
    def __init__(
        self,
        message: str,
        *,
        code: DomainErrorCode = DomainErrorCode.VALIDATION_ERROR,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(code=code, message=message, status_code=422, details=details)


class ServiceUnavailableError(DomainError):
    def __init__(
        self,
        message: str = "Dịch vụ hiện chưa sẵn sàng.",
        *,
        code: DomainErrorCode = DomainErrorCode.SERVICE_UNAVAILABLE,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(code=code, message=message, status_code=503, details=details)
