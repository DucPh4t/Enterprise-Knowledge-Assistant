"""Origin checks and atomic Redis limits for auth and authenticated mutations."""

from __future__ import annotations

import hashlib
import math
from typing import Any

from app.core.config import Settings
from app.core.errors import ForbiddenError, RateLimitError, ServiceUnavailableError

_SCRIPT = """
local count = redis.call('INCR', KEYS[1])
if count == 1 then redis.call('EXPIRE', KEYS[1], ARGV[1]) end
return {count, redis.call('TTL', KEYS[1])}
"""


def validate_origin(origin: str | None, settings: Settings) -> None:
    if origin is None or origin not in settings.allowed_auth_origins_list:
        raise ForbiddenError("Origin không được phép.")


class RateLimiter:
    def __init__(self, client: Any, *, namespace: str = "eka:ratelimit") -> None:
        self.client = client
        self.namespace = namespace

    def check(self, category: str, identity: str, maximum: int) -> None:
        digest = hashlib.sha256(identity.encode()).hexdigest()
        try:
            count, ttl = self.client.eval(_SCRIPT, 1, f"{self.namespace}:{category}:{digest}", 60)
        except Exception as exc:
            raise ServiceUnavailableError("Dịch vụ giới hạn yêu cầu chưa sẵn sàng.") from exc
        if int(count) > maximum:
            error = RateLimitError()
            error.headers = {"Retry-After": str(max(1, math.ceil(int(ttl))))}
            raise error


class AuthOriginMiddleware:
    """Reject disallowed auth mutations before parsing credentials or cookie state."""

    def __init__(self, app: Any, *, settings: Settings) -> None:
        self.app = app
        self.settings = settings

    async def __call__(self, scope: Any, receive: Any, send: Any) -> None:
        from starlette.datastructures import Headers
        from starlette.responses import JSONResponse

        from app.core.ids import validate_or_generate_request_id

        if (
            scope["type"] == "http"
            and scope.get("method") == "POST"
            and scope.get("path")
            in {"/api/v1/auth/login", "/api/v1/auth/refresh", "/api/v1/auth/logout"}
        ):
            headers = Headers(scope=scope)
            try:
                validate_origin(headers.get("origin"), self.settings)
            except ForbiddenError as exc:
                rid = validate_or_generate_request_id(headers.get("X-Request-ID"))
                response = JSONResponse(
                    status_code=403,
                    content={
                        "error": {
                            "code": "FORBIDDEN",
                            "message": exc.message,
                            "request_id": rid,
                            "details": None,
                        }
                    },
                    headers={"X-Request-ID": rid},
                )
                await response(scope, receive, send)
                return
        await self.app(scope, receive, send)
