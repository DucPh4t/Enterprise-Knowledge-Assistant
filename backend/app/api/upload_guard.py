"""Upload request limits applied before FastAPI's multipart body extraction."""

from __future__ import annotations

import asyncio
import time
from collections.abc import Callable, Coroutine
from typing import Any

from fastapi import Request, Response
from fastapi.routing import APIRoute
from starlette.datastructures import Headers, UploadFile
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.core.config import Settings
from app.core.errors import (
    ConflictError,
    DomainError,
    DomainErrorCode,
    PayloadTooLargeError,
    ValidationDomainError,
)
from app.core.ids import REQUEST_ID_HEADER, validate_or_generate_request_id
from app.schemas.common import ErrorDetail, ErrorResponse

MAX_UPLOAD_METADATA_BYTES = 65536


def check_upload_deadline(deadline_monotonic: float | None) -> None:
    if deadline_monotonic is not None and time.monotonic() >= deadline_monotonic:
        raise ConflictError("Phiên tải lên đã hết thời gian.", code=DomainErrorCode.RESOURCE_BUSY)


def _is_upload(scope: Scope) -> bool:
    path = scope.get("path", "").rstrip("/")
    parts = path.split("/")
    return (
        scope["type"] == "http"
        and scope.get("method") == "POST"
        and (
            path == "/api/v1/documents"
            or (
                len(parts) == 6
                and parts[:4] == ["", "api", "v1", "documents"]
                and parts[5] == "versions"
            )
        )
    )


class UploadGuardMiddleware:
    """Count actual ASGI bytes before exposing chunks to a multipart parser."""

    def __init__(self, app: ASGIApp, *, settings: Settings) -> None:
        self.app = app
        self.settings = settings

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if not _is_upload(scope):
            await self.app(scope, receive, send)
            return
        deadline = time.monotonic() + self.settings.upload_timeout_seconds
        scope.setdefault("state", {})["upload_deadline_monotonic"] = deadline
        headers = Headers(scope=scope)

        async def reject(exc: DomainError) -> None:
            request_id = scope["state"].get("request_id") or validate_or_generate_request_id(
                headers.get(REQUEST_ID_HEADER)
            )
            response = JSONResponse(
                status_code=exc.status_code,
                content=ErrorResponse(
                    error=ErrorDetail(
                        code=exc.code.value,
                        message=exc.message,
                        request_id=request_id,
                        details=exc.details,
                    )
                ).model_dump(),
                headers={REQUEST_ID_HEADER: request_id},
            )
            await response(scope, receive, send)

        for value in headers.getlist("content-length"):
            try:
                declared_size = int(value)
            except ValueError:
                await reject(ValidationDomainError("Kích thước yêu cầu không hợp lệ."))
                return
            if declared_size > self.settings.max_http_upload_bytes:
                await reject(PayloadTooLargeError())
                return
            if declared_size < 0:
                await reject(ValidationDomainError("Kích thước yêu cầu không hợp lệ."))
                return

        total = 0
        response_started = False

        async def bounded_receive() -> Message:
            nonlocal total
            check_upload_deadline(deadline)
            message = await receive()
            check_upload_deadline(deadline)
            if message["type"] == "http.request":
                total += len(message.get("body", b""))
                if total > self.settings.max_http_upload_bytes:
                    raise PayloadTooLargeError()
            return message

        async def tracked_send(message: Message) -> None:
            nonlocal response_started
            if message["type"] == "http.response.start":
                response_started = True
                # A terminal response ends upload processing. A synchronous lock
                # wait may have exhausted the deadline before emitting its safe
                # 409; do not cancel halfway through sending that response.
                timeout.reschedule(None)
            await send(message)

        timeout = asyncio.timeout(self.settings.upload_timeout_seconds)
        try:
            async with timeout:
                await self.app(scope, bounded_receive, tracked_send)
        except TimeoutError:
            if not timeout.expired() or response_started:
                raise
            await reject(ConflictError("Phiên tải lên đã hết thời gian."))


class BoundedUploadRoute(APIRoute):
    """Cache a tightly bounded form before FastAPI performs its default parse."""

    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        handler = super().get_route_handler()
        if "POST" not in (self.methods or set()) or not self.body_field:
            return handler

        async def bounded_handler(request: Request) -> Response:
            try:
                form = await request.form(
                    max_files=1, max_fields=1, max_part_size=MAX_UPLOAD_METADATA_BYTES
                )
            except HTTPException as exc:
                if exc.status_code == 400:
                    raise ValidationDomainError("Dữ liệu tải lên không hợp lệ.") from exc
                raise
            try:
                for name, value in form.multi_items():
                    if not (
                        (name == "file" and isinstance(value, UploadFile))
                        or (name == "metadata" and isinstance(value, str))
                    ):
                        raise ValidationDomainError("Dữ liệu tải lên không hợp lệ.")
                return await handler(request)
            finally:
                await form.close()

        return bounded_handler
