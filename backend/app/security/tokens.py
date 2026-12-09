"""Fixed-HS256 access tokens with strictly typed required claims."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID

import jwt

from app.core.config import Settings
from app.core.errors import AuthRequiredError, ConfigurationError


@dataclass(frozen=True)
class AccessClaims:
    user_id: UUID
    family_id: UUID
    auth_version: int
    expires_at: datetime


class AccessTokenCodec:
    def __init__(self, settings: Settings) -> None:
        self._secret = settings.jwt_secret.get_secret_value()
        if len(self._secret.encode("utf-8")) < 32:
            raise ConfigurationError("JWT_SECRET phải có ít nhất 32 byte.")
        self._issuer = settings.jwt_issuer
        self._audience = settings.jwt_audience
        self._ttl = timedelta(minutes=settings.access_token_ttl_min)

    def encode(self, user_id: UUID, family_id: UUID, auth_version: int, now: datetime) -> str:
        if type(auth_version) is not int or auth_version < 1:
            raise ValueError("Invalid auth version.")
        if now.tzinfo is None:
            raise ValueError("Token clock must be timezone-aware.")
        return jwt.encode(
            {
                "iss": self._issuer,
                "aud": self._audience,
                "exp": int((now + self._ttl).timestamp()),
                "sub": str(user_id),
                "sid": str(family_id),
                "auth_version": auth_version,
                "token_type": "access",
            },
            self._secret,
            algorithm="HS256",
        )

    def decode(self, token: str) -> AccessClaims:
        try:
            payload = jwt.decode(
                token,
                self._secret,
                algorithms=["HS256"],
                issuer=self._issuer,
                audience=self._audience,
                options={
                    "require": ["iss", "aud", "exp", "sub", "sid", "auth_version", "token_type"],
                    "strict_aud": True,
                },
            )
            if (
                type(payload["iss"]) is not str
                or payload["iss"] != self._issuer
                or type(payload["aud"]) is not str
                or payload["aud"] != self._audience
                or type(payload["exp"]) is not int
                or type(payload["sub"]) is not str
                or type(payload["sid"]) is not str
                or type(payload["auth_version"]) is not int
                or payload["auth_version"] < 1
                or payload["token_type"] != "access"  # noqa: S105 - public token discriminator
            ):
                raise ValueError("Invalid access claims.")
            return AccessClaims(
                user_id=UUID(payload["sub"]),
                family_id=UUID(payload["sid"]),
                auth_version=payload["auth_version"],
                expires_at=datetime.fromtimestamp(payload["exp"], UTC),
            )
        except (jwt.InvalidTokenError, ValueError, TypeError, OverflowError):
            raise AuthRequiredError("Yêu cầu xác thực hợp lệ.") from None
