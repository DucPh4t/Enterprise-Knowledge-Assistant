"""PostgreSQL-authoritative auth with strict, serialized refresh rotation (§9.2)."""

from __future__ import annotations

import hashlib
import secrets
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, cast
from uuid import UUID, uuid4

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.errors import AuthRequiredError
from app.db.models import Group, RefreshSession, User
from app.domain.rag import Principal
from app.security.passwords import PasswordHasher
from app.security.tokens import AccessClaims, AccessTokenCodec
from app.services.authz import AuthorizationService

_AUTH_MESSAGE = "Email hoặc mật khẩu không hợp lệ."


@dataclass(frozen=True)
class TokenPair:
    access_token: str = field(repr=False)
    refresh_token: str = field(repr=False)
    expires_in: int
    user: dict[str, Any]
    family_id: UUID
    refresh_expires_at: datetime


def revoke_all_user_sessions(session: Session, user_id: UUID) -> None:
    """Revoke under the caller's user-row lock; its transaction owns the commit."""
    session.execute(
        update(RefreshSession)
        .where(RefreshSession.user_id == user_id, RefreshSession.revoked_at.is_(None))
        .values(revoked_at=func.clock_timestamp())
    )


class AuthService:
    def __init__(
        self,
        settings: Settings,
        authz: AuthorizationService | None = None,
        password_hasher: PasswordHasher | None = None,
    ) -> None:
        self._settings = settings
        self._authz = authz or AuthorizationService()
        self._passwords = password_hasher or PasswordHasher(settings)
        self._tokens = AccessTokenCodec(settings)

    def _set_transaction_timeouts(self, session: Session) -> None:
        for name, seconds in (
            ("lock_timeout", self._settings.db_lock_timeout_seconds),
            ("statement_timeout", self._settings.db_statement_timeout_seconds),
        ):
            session.execute(select(func.set_config(name, f"{seconds * 1000}ms", True)))

    @staticmethod
    def _now(session: Session) -> datetime:
        return cast(datetime, session.scalar(select(func.clock_timestamp())))

    @staticmethod
    def _lock_user(session: Session, user_id: UUID) -> User | None:
        return session.scalar(
            select(User)
            .where(User.id == user_id)
            .with_for_update()
            .execution_options(populate_existing=True)
        )

    @staticmethod
    def _token_hash(raw_token: str) -> str:
        return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()

    def _refresh_row(self, session: Session, raw_token: str) -> RefreshSession | None:
        # Discover without locking. Global order requires the user lock first.
        token_hash = self._token_hash(raw_token)
        user_id = session.scalar(
            select(RefreshSession.user_id).where(RefreshSession.token_hash == token_hash)
        )
        if user_id is None:
            return None
        self._lock_user(session, user_id)
        return session.scalar(
            select(RefreshSession)
            .where(RefreshSession.token_hash == token_hash)
            .with_for_update()
            .execution_options(populate_existing=True)
        )

    @staticmethod
    def _revoke_family(session: Session, user_id: UUID, family_id: UUID) -> None:
        session.execute(
            update(RefreshSession)
            .where(
                RefreshSession.user_id == user_id,
                RefreshSession.family_id == family_id,
                RefreshSession.revoked_at.is_(None),
            )
            .values(revoked_at=func.clock_timestamp())
        )

    def _issue_pair(
        self,
        session: Session,
        user: User,
        family_id: UUID,
        now: datetime,
        expires_at: datetime,
    ) -> tuple[TokenPair, RefreshSession]:
        raw_token = secrets.token_urlsafe(32)
        row = RefreshSession(
            id=uuid4(),
            user_id=user.id,
            token_hash=self._token_hash(raw_token),
            family_id=family_id,
            expires_at=expires_at,
            created_at=now,
        )
        session.add(row)
        session.flush()
        return (
            TokenPair(
                access_token=self._tokens.encode(user.id, family_id, user.auth_version, now),
                refresh_token=raw_token,
                expires_in=self._settings.access_token_ttl_min * 60,
                user=self.user_payload(session, user.id),
                family_id=family_id,
                refresh_expires_at=expires_at,
            ),
            row,
        )

    def login(self, session: Session, email: str, password: str) -> TokenPair:
        self._set_transaction_timeouts(session)
        if (
            not self._settings.password_min_length
            <= len(password)
            <= (self._settings.password_max_length)
        ):
            raise AuthRequiredError(_AUTH_MESSAGE)
        user = session.scalar(
            select(User)
            .where(User.email == email.strip().lower())
            .with_for_update()
            .execution_options(populate_existing=True)
        )
        if user is None or not user.is_active or not user.password_hash.startswith("$argon2id$"):
            self._passwords.dummy_verify(password)
            raise AuthRequiredError(_AUTH_MESSAGE)
        if not self._passwords.verify(password, user.password_hash):
            raise AuthRequiredError(_AUTH_MESSAGE)
        now = self._now(session)
        pair, _ = self._issue_pair(
            session,
            user,
            uuid4(),
            now,
            now + timedelta(days=self._settings.refresh_token_ttl_days),
        )
        session.commit()
        return pair

    def refresh(self, session: Session, raw_token: str) -> TokenPair:
        self._set_transaction_timeouts(session)
        row = self._refresh_row(session, raw_token)
        if row is None:
            raise AuthRequiredError()
        if row.replaced_by is not None:
            self._revoke_family(session, row.user_id, row.family_id)
            # Request-level rollback after this 401 must not undo replay revocation.
            session.commit()
            raise AuthRequiredError()
        now = self._now(session)
        user = session.get(User, row.user_id, populate_existing=True)
        if (
            row.revoked_at is not None
            or row.expires_at <= now
            or user is None
            or not user.is_active
        ):
            raise AuthRequiredError()
        row.revoked_at = now
        session.flush()  # Free the partial unique active-family slot before insertion.
        pair, successor = self._issue_pair(session, user, row.family_id, now, row.expires_at)
        row.replaced_by = successor.id
        session.commit()
        return pair

    def _check_claims(self, session: Session, claims: AccessClaims) -> Principal:
        principal, version = self._authz.resolve_principal(session, claims.user_id)
        if version != claims.auth_version:
            raise AuthRequiredError()
        family = session.scalar(
            select(RefreshSession.id).where(
                RefreshSession.user_id == claims.user_id,
                RefreshSession.family_id == claims.family_id,
                RefreshSession.revoked_at.is_(None),
                RefreshSession.expires_at > func.clock_timestamp(),
            )
        )
        if family is None:
            raise AuthRequiredError()
        return principal.model_copy(
            update={
                "session_family_id": str(claims.family_id),
                "access_expires_at": claims.expires_at,
            }
        )

    def authenticate(self, session: Session, access_token: str) -> Principal:
        self._set_transaction_timeouts(session)
        return self._check_claims(session, self._tokens.decode(access_token))

    def logout(self, session: Session, raw_token: str | None, access_token: str | None) -> None:
        self._set_transaction_timeouts(session)  # Even a no-op logout checks DB availability.
        if raw_token:
            row = self._refresh_row(session, raw_token)
            if row is not None and (
                row.replaced_by is not None
                or (row.revoked_at is None and row.expires_at > self._now(session))
            ):
                self._revoke_family(session, row.user_id, row.family_id)
                session.commit()
                return
            # Release an invalid cookie's user lock before another principal's lock.
            session.rollback()
            self._set_transaction_timeouts(session)
        if access_token:
            try:
                claims = self._tokens.decode(access_token)
                self._lock_user(session, claims.user_id)
                self._check_claims(session, claims)
            except AuthRequiredError:
                pass
            else:
                self._revoke_family(session, claims.user_id, claims.family_id)
        session.commit()

    def user_payload(self, session: Session, user_id: UUID) -> dict[str, Any]:
        self._set_transaction_timeouts(session)
        user = session.get(User, user_id, populate_existing=True)
        if user is None or not user.is_active:
            raise AuthRequiredError()
        group_ids = self._authz.effective_group_ids(session, user_id)
        groups = session.scalars(select(Group).where(Group.id.in_(group_ids)).order_by(Group.slug))
        return {
            "id": str(user.id),
            "email": user.email,
            "display_name": user.display_name,
            "role": user.role,
            "groups": [
                {"id": str(group.id), "slug": group.slug, "name": group.name} for group in groups
            ],
        }
