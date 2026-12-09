"""Origin-protected session endpoints with strict rotating HttpOnly cookies."""

from __future__ import annotations

import hashlib
from datetime import UTC, datetime
from typing import Annotated, Any
from uuid import UUID

import redis
from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from app.api.deps import get_current_principal, get_db_session
from app.core.config import Settings
from app.domain.rag import Principal
from app.security.http import RateLimiter, validate_origin
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])
COOKIE = "eka_refresh"
COOKIE_PATH = "/api/v1/auth"


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    email: str = Field(min_length=1, max_length=254)
    password: str = Field(min_length=12, max_length=128)


def get_auth_service(request: Request) -> AuthService:
    service = getattr(request.app.state, "auth_service", None)
    if service is None:
        service = AuthService(settings=request.app.state.settings)
        request.app.state.auth_service = service
    return service


def get_limiter(request: Request) -> RateLimiter:
    limiter = getattr(request.app.state, "rate_limiter", None)
    if limiter is None:
        client = redis.Redis.from_url(
            request.app.state.settings.redis_url, socket_timeout=3, socket_connect_timeout=3
        )
        limiter = RateLimiter(client)
        request.app.state.rate_limiter = limiter
    return limiter


def _origin(request: Request) -> None:
    validate_origin(request.headers.get("origin"), request.app.state.settings)


def _cookie(response: Response, pair: Any, settings: Settings, request: Request) -> dict[str, Any]:
    remaining = max(0, int((pair.refresh_expires_at - datetime.now(UTC)).total_seconds()))
    response.set_cookie(
        COOKIE,
        pair.refresh_token,
        max_age=remaining,
        expires=pair.refresh_expires_at,
        path=COOKIE_PATH,
        httponly=True,
        secure=(
            settings.refresh_cookie_secure
            or request.url.scheme == "https"
            or request.url.hostname not in {"localhost", "127.0.0.1", "::1", "testserver"}
        ),
        samesite="lax",
    )
    response.headers["Cache-Control"] = "no-store"
    return {
        "access_token": pair.access_token,
        "token_type": "bearer",
        "expires_in": pair.expires_in,
        "user": pair.user,
    }


@router.post("/login")
def login(
    request: Request,
    response: Response,
    body: LoginRequest,
    session: Annotated[Session, Depends(get_db_session)],
    auth: Annotated[AuthService, Depends(get_auth_service)],
    limiter: Annotated[RateLimiter, Depends(get_limiter)],
) -> dict[str, Any]:
    _origin(request)
    settings = request.app.state.settings
    limiter.check(
        "login-ip",
        request.client.host if request.client else "unknown",
        settings.login_rate_per_min,
    )
    limiter.check("login-account", body.email.strip().lower(), settings.login_rate_per_min)
    return _cookie(response, auth.login(session, body.email, body.password), settings, request)


@router.post("/refresh")
def refresh(
    request: Request,
    response: Response,
    session: Annotated[Session, Depends(get_db_session)],
    auth: Annotated[AuthService, Depends(get_auth_service)],
    limiter: Annotated[RateLimiter, Depends(get_limiter)],
) -> dict[str, Any]:
    _origin(request)
    raw = request.cookies.get(COOKIE, "")
    settings = request.app.state.settings
    limiter.check(
        "refresh-ip",
        request.client.host if request.client else "unknown",
        settings.refresh_rate_per_min,
    )
    from sqlalchemy import select

    from app.db.models import RefreshSession

    family = session.scalar(
        select(RefreshSession.family_id).where(
            RefreshSession.token_hash == hashlib.sha256(raw.encode()).hexdigest()
        )
    )
    limiter.check(
        "refresh-family",
        str(family) if family else hashlib.sha256(raw.encode()).hexdigest(),
        settings.refresh_rate_per_min,
    )
    return _cookie(response, auth.refresh(session, raw), settings, request)


@router.post("/logout", status_code=204)
def logout(
    request: Request,
    session: Annotated[Session, Depends(get_db_session)],
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> Response:
    _origin(request)
    header = request.headers.get("authorization", "")
    bearer = header[7:] if header.lower().startswith("bearer ") else None
    auth.logout(session, request.cookies.get(COOKIE), bearer)
    response = Response(status_code=204, headers={"Cache-Control": "no-store"})
    response.delete_cookie(
        COOKIE,
        path=COOKIE_PATH,
        httponly=True,
        samesite="lax",
        secure=(
            request.app.state.settings.refresh_cookie_secure
            or request.url.scheme == "https"
            or request.url.hostname not in {"localhost", "127.0.0.1", "::1", "testserver"}
        ),
    )
    return response


@router.get("/me")
def me(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    auth: Annotated[AuthService, Depends(get_auth_service)],
) -> dict[str, Any]:
    return auth.user_payload(session, UUID(principal.user_id))
