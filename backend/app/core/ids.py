"""HTTP correlation ID helpers (distinct from chat client_request_id)."""

from __future__ import annotations

from contextvars import ContextVar, Token
from uuid import UUID, uuid4

REQUEST_ID_HEADER = "X-Request-ID"

_request_id_var: ContextVar[str | None] = ContextVar("request_id", default=None)


def validate_or_generate_request_id(header_value: str | None) -> str:
    """Return a canonical UUID string from header_value if valid, else generate a new UUID4."""
    if header_value:
        candidate = header_value.strip()
        try:
            return str(UUID(candidate))
        except ValueError:
            pass
    return str(uuid4())


def get_request_id() -> str | None:
    """Return the active HTTP correlation ID for the current execution context."""
    return _request_id_var.get()


def set_request_id(request_id: str) -> Token[str | None]:
    """Bind the active HTTP correlation ID for the current execution context."""
    return _request_id_var.set(request_id)


def reset_request_id(token: Token[str | None]) -> None:
    """Restore the previous HTTP correlation ID context."""
    _request_id_var.reset(token)
