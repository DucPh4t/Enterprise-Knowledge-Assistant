"""Health endpoints (/api/v1/health/live and Phase 0 stub /api/v1/health/ready)."""

from __future__ import annotations

from fastapi import APIRouter

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.schemas.common import HealthLiveResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", response_model=HealthLiveResponse, status_code=200)
async def health_live() -> HealthLiveResponse:
    """Process liveness probe; returns 200 with no sensitive details."""
    return HealthLiveResponse(status="ok")


@router.get("/ready", status_code=200)
async def health_ready() -> dict[str, str]:
    """Readiness stub for Phase 0; always returns 503 until Phase 4 services are configured."""
    raise ServiceUnavailableError(
        message="Các dịch vụ hạ tầng chưa được cấu hình.",
        code=DomainErrorCode.SERVICE_UNAVAILABLE,
        details={
            "checks": {
                "postgres": "not_configured",
                "milvus": "not_configured",
                "redis": "not_configured",
            }
        },
    )
