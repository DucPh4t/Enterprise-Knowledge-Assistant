"""FastAPI application factory for Enterprise Knowledge Assistant (EKA)."""

from __future__ import annotations

import logging
import time
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.upload_guard import UploadGuardMiddleware
from app.api.v1.conversations import router as conversations_router
from app.api.v1.documents import router as documents_router
from app.api.v1.health import router as health_router
from app.core.config import Settings, get_settings
from app.core.errors import DomainError, DomainErrorCode
from app.core.ids import (
    REQUEST_ID_HEADER,
    get_request_id,
    reset_request_id,
    set_request_id,
    validate_or_generate_request_id,
)
from app.core.logging import configure_logging
from app.db.session import create_session_factory
from app.schemas.common import ErrorDetail, ErrorResponse

logger = logging.getLogger("eka.http")


def _build_error_response(
    *,
    status_code: int,
    code: str,
    message: str,
    request_id: str,
    details: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    body = ErrorResponse(
        error=ErrorDetail(
            code=code,
            message=message,
            request_id=request_id,
            details=details,
        )
    ).model_dump()
    response_headers = dict(headers or {})
    response_headers[REQUEST_ID_HEADER] = request_id
    return JSONResponse(status_code=status_code, content=body, headers=response_headers)


def _current_request_id(request: Request) -> str:
    rid = getattr(request.state, "request_id", None) or get_request_id()
    if isinstance(rid, str) and rid:
        return rid
    return validate_or_generate_request_id(request.headers.get(REQUEST_ID_HEADER))


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the EKA FastAPI application."""
    resolved_settings = settings if settings is not None else get_settings()
    configure_logging(resolved_settings.log_level)

    app = FastAPI(
        title="Enterprise Knowledge Assistant (EKA) API",
        version="0.1.0",
        docs_url="/docs" if resolved_settings.app_env in {"development", "test"} else None,
        redoc_url=None,
        openapi_url="/openapi.json"
        if resolved_settings.app_env in {"development", "test"}
        else None,
    )

    from app.security.http import AuthOriginMiddleware

    app.add_middleware(AuthOriginMiddleware, settings=resolved_settings)

    @app.get("/internal/metrics", include_in_schema=False)
    async def private_metrics() -> Response:
        from app.observability.metrics import metrics

        return Response(metrics.render(), media_type="text/plain; version=0.0.4")

    app.state.settings = resolved_settings
    app.state.session_factory = create_session_factory(resolved_settings)
    app.dependency_overrides[get_settings] = lambda: resolved_settings
    app.add_middleware(UploadGuardMiddleware, settings=resolved_settings)

    @app.middleware("http")
    async def request_id_and_access_log_middleware(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        request_id = validate_or_generate_request_id(request.headers.get(REQUEST_ID_HEADER))
        request.state.request_id = request_id
        token = set_request_id(request_id)
        start = time.perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            response.headers[REQUEST_ID_HEADER] = request_id
            return response
        finally:
            duration_ms = round((time.perf_counter() - start) * 1000.0, 2)
            logger.info(
                "http_request",
                extra={
                    "request_id": request_id,
                    "method": request.method,
                    "route": getattr(request.scope.get("route"), "path", "[unmatched]"),
                    "status_code": status_code,
                    "duration_ms": duration_ms,
                },
            )
            reset_request_id(token)

    @app.exception_handler(DomainError)
    async def handle_domain_error(request: Request, exc: DomainError) -> JSONResponse:
        return _build_error_response(
            status_code=exc.status_code,
            code=exc.code.value,
            message=exc.message,
            request_id=_current_request_id(request),
            details=exc.details,
            headers=exc.headers,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        safe_errors = [
            {
                "loc": [str(part) for part in err.get("loc", ())],
                "msg": str(err.get("msg", "Invalid value")),
                "type": str(err.get("type", "value_error")),
            }
            for err in exc.errors()
        ]
        return _build_error_response(
            status_code=422,
            code=DomainErrorCode.VALIDATION_ERROR.value,
            message="Dữ liệu đầu vào không hợp lệ.",
            request_id=_current_request_id(request),
            details={"errors": safe_errors},
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(request: Request, exc: StarletteHTTPException) -> JSONResponse:
        code_map = {
            401: DomainErrorCode.AUTH_REQUIRED.value,
            403: DomainErrorCode.FORBIDDEN.value,
            404: DomainErrorCode.NOT_FOUND.value,
            409: DomainErrorCode.RESOURCE_BUSY.value,
            413: DomainErrorCode.UPLOAD_TOO_LARGE.value,
            415: DomainErrorCode.UNSUPPORTED_MEDIA_TYPE.value,
            422: DomainErrorCode.VALIDATION_ERROR.value,
            429: DomainErrorCode.RATE_LIMITED.value,
            503: DomainErrorCode.SERVICE_UNAVAILABLE.value,
        }
        return _build_error_response(
            status_code=exc.status_code,
            code=code_map.get(exc.status_code, DomainErrorCode.INTERNAL_SERVER_ERROR.value),
            message="Yêu cầu không thể thực hiện.",
            request_id=_current_request_id(request),
            headers=dict(exc.headers) if exc.headers else None,
        )

    from sqlalchemy.exc import DBAPIError

    @app.exception_handler(DBAPIError)
    async def handle_database_error(request: Request, exc: DBAPIError) -> JSONResponse:
        state = getattr(exc.orig, "sqlstate", None)
        busy = state in {"55P03", "40P01", "40001"}
        return _build_error_response(
            status_code=409 if busy else 503,
            code="RESOURCE_BUSY" if busy else "SERVICE_UNAVAILABLE",
            message="Tài nguyên đang bận." if busy else "Dịch vụ dữ liệu chưa sẵn sàng.",
            request_id=_current_request_id(request),
        )

    @app.exception_handler(Exception)
    async def handle_unhandled_exception(request: Request, exc: Exception) -> JSONResponse:
        request_id = _current_request_id(request)
        logger.exception("unhandled_exception", extra={"request_id": request_id})
        return _build_error_response(
            status_code=500,
            code=DomainErrorCode.INTERNAL_SERVER_ERROR.value,
            message="Đã xảy ra lỗi hệ thống nội bộ.",
            request_id=request_id,
        )

    from app.api.v1.admin import router as admin_router
    from app.api.v1.auth import router as auth_router

    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(admin_router, prefix="/api/v1")
    app.include_router(health_router, prefix="/api/v1")
    app.include_router(documents_router, prefix="/api/v1")
    app.include_router(conversations_router, prefix="/api/v1")
    return app


def app_factory() -> FastAPI:
    """Uvicorn `--factory` entry point."""
    return create_app()
