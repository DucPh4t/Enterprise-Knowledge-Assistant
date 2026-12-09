"""Health endpoints (/api/v1/health/live and /api/v1/health/ready)."""

from __future__ import annotations

import asyncio
from typing import Annotated, Any

import redis
from fastapi import APIRouter, Depends, Request
from pymilvus import MilvusClient
from sqlalchemy import text

from app.core.config import Settings, get_settings
from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.db.session import create_session_factory
from app.schemas.common import HealthLiveResponse

router = APIRouter(prefix="/health", tags=["health"])


def _check_postgres(request: Request, settings: Settings) -> str:
    sf = getattr(request.app.state, "session_factory", None)
    if sf is None:
        sf = create_session_factory(settings)
        request.app.state.session_factory = sf
    with sf() as session:
        session.execute(text("SELECT 1"))
    return "ok"


def _check_milvus(settings: Settings) -> str:
    client = MilvusClient(
        uri=settings.milvus_uri,
        timeout=float(settings.readiness_timeout_seconds),
    )
    try:
        _ = client.list_collections()
    finally:
        client.close()
    return "ok"


def _check_redis(settings: Settings) -> str:
    client = redis.Redis.from_url(
        settings.redis_url,
        socket_connect_timeout=float(settings.readiness_timeout_seconds),
        socket_timeout=float(settings.readiness_timeout_seconds),
    )
    try:
        if not client.ping():
            raise RuntimeError("Redis ping failed")
    finally:
        client.close()
    return "ok"


async def _run_check(fn: Any, *args: Any, timeout_s: float) -> str:
    try:
        return str(await asyncio.wait_for(asyncio.to_thread(fn, *args), timeout=timeout_s))
    except Exception:
        return "unavailable"


@router.get("/live", response_model=HealthLiveResponse, status_code=200)
async def health_live() -> HealthLiveResponse:
    """Process liveness probe; returns 200 with no sensitive details."""
    return HealthLiveResponse(status="ok")


@router.get("/ready", status_code=200)
async def health_ready(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict[str, Any]:
    """Readiness probe checking PostgreSQL, Milvus, and Redis within readiness timeout (§10)."""
    timeout_s = float(settings.readiness_timeout_seconds)
    pg_res, milvus_res, redis_res = await asyncio.gather(
        _run_check(_check_postgres, request, settings, timeout_s=timeout_s),
        _run_check(_check_milvus, settings, timeout_s=timeout_s),
        _run_check(_check_redis, settings, timeout_s=timeout_s),
    )
    checks = {
        "postgres": pg_res,
        "milvus": milvus_res,
        "redis": redis_res,
    }
    if any(status != "ok" for status in checks.values()):
        raise ServiceUnavailableError(
            message="Một hoặc nhiều dịch vụ hạ tầng chưa sẵn sàng.",
            code=DomainErrorCode.SERVICE_UNAVAILABLE,
            details={"checks": checks},
        )
    return {"status": "ready", "checks": checks}
