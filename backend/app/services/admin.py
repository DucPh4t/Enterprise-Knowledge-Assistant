"""Transactional user/group administration and document ACL changes (§9)."""

from __future__ import annotations

import base64
import binascii
import json
from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import delete, func, or_, select, text
from sqlalchemy.orm import Session

from app.core.config import Settings, get_settings
from app.core.errors import (
    ConflictError,
    DomainErrorCode,
    ForbiddenError,
    NotFoundError,
    ValidationDomainError,
)
from app.db.locks import acquire_admin_membership_lock
from app.db.models import AuditEvent, Document, DocumentACL, Group, User, UserGroup
from app.domain.rag import Principal
from app.schemas.admin import AdminGroupCreateRequest, AdminUserCreateRequest, AdminUserPatchRequest
from app.security.passwords import PasswordHasher
from app.services.auth import revoke_all_user_sessions
from app.services.authz import AuthorizationService


def _encode_cursor(kind: str, **values: str) -> str:
    raw = json.dumps({"kind": kind, **values}, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode()


def _decode_cursor(cursor: str, kind: str, keys: set[str]) -> dict[str, str]:
    try:
        if len(cursor) > 2048:
            raise ValueError
        raw = base64.b64decode(cursor.encode("ascii"), altchars=b"-_", validate=True)
        data = json.loads(raw)
        if (
            not isinstance(data, dict)
            or set(data) != keys | {"kind"}
            or data["kind"] != kind
            or any(not isinstance(value, str) for value in data.values())
        ):
            raise ValueError
        return data
    except (ValueError, TypeError, UnicodeError, binascii.Error) as exc:
        raise ValidationDomainError("Cursor không hợp lệ.") from exc


class AdminService:
    """Mutations remain in the caller's transaction; HTTP/CLI owns commit."""

    def __init__(
        self,
        *,
        settings: Settings | None = None,
        authz: AuthorizationService | None = None,
        password_hasher: PasswordHasher | None = None,
    ) -> None:
        self._settings = settings or get_settings()
        self._authz = authz or AuthorizationService()
        self._passwords = password_hasher or PasswordHasher(self._settings)

    def _bound_transaction(self, session: Session) -> None:
        for setting, seconds in (
            ("lock_timeout", self._settings.db_lock_timeout_seconds),
            ("statement_timeout", self._settings.db_statement_timeout_seconds),
        ):
            session.execute(
                text("SELECT set_config(:setting, :value, true)"),
                {"setting": setting, "value": f"{seconds * 1000}ms"},
            )

    def _require_admin(self, session: Session, principal: Principal) -> Principal:
        current = self._authz.validate_principal(session, principal)
        if current.role != "admin":
            raise ForbiddenError()
        return current

    def _lock_admin(
        self, session: Session, principal: Principal, target_id: UUID | None = None
    ) -> dict[UUID, User]:
        self._bound_transaction(session)
        acquire_admin_membership_lock(session)
        user_ids = {UUID(principal.user_id)}
        if target_id is not None:
            user_ids.add(target_id)
        users = list(
            session.scalars(
                select(User)
                .where(User.id.in_(sorted(user_ids)))
                .order_by(User.id)
                .with_for_update()
                .execution_options(populate_existing=True)
            )
        )
        self._require_admin(session, principal)
        return {user.id: user for user in users}

    @staticmethod
    def _groups(session: Session, group_ids: list[UUID], *, nonempty: bool = False) -> set[UUID]:
        ids = set(group_ids)
        if len(ids) != len(group_ids) or (nonempty and not ids):
            raise ValidationDomainError("Danh sách nhóm không hợp lệ.")
        groups = list(session.scalars(select(Group).where(Group.id.in_(ids)))) if ids else []
        if len(groups) != len(ids) or any(group.slug == "all" for group in groups):
            raise ValidationDomainError("Nhóm không tồn tại hoặc là nhóm hệ thống.")
        return ids

    @staticmethod
    def _audit(
        session: Session,
        *,
        actor_id: UUID | None,
        action: str,
        target_type: str,
        target_id: UUID,
        request_id: UUID | None,
        metadata: dict[str, Any],
    ) -> None:
        session.add(
            AuditEvent(
                id=uuid4(),
                actor_id=actor_id,
                action=action,
                target_type=target_type,
                target_id=target_id,
                result="success",
                request_id=request_id or uuid4(),
                metadata_safe=metadata,
            )
        )

    def create_user(
        self,
        session: Session,
        *,
        principal: Principal,
        email: str,
        display_name: str,
        password: str,
        role: str,
        group_ids: list[UUID],
        request_id: UUID | None = None,
    ) -> User:
        self._lock_admin(session, principal)
        body = AdminUserCreateRequest.model_validate(
            {
                "email": email,
                "display_name": display_name,
                "password": password,
                "role": role,
                "group_ids": group_ids,
            }
        )
        ids = self._groups(session, body.group_ids)
        if session.scalar(select(User.id).where(User.email == body.email)) is not None:
            raise ConflictError("Email đã được sử dụng.")
        try:
            password_hash = self._passwords.hash(body.password)
        except ValueError:
            raise ValidationDomainError("Mật khẩu không đáp ứng chính sách độ dài.") from None
        user = User(
            id=uuid4(),
            email=body.email,
            display_name=body.display_name,
            password_hash=password_hash,
            role=body.role,
            is_active=True,
            auth_version=1,
        )
        session.add(user)
        session.flush()
        session.add_all([UserGroup(user_id=user.id, group_id=gid) for gid in sorted(ids)])
        self._audit(
            session,
            actor_id=UUID(principal.user_id),
            action="user.created",
            target_type="user",
            target_id=user.id,
            request_id=request_id,
            metadata={"role": user.role, "group_count": len(ids)},
        )
        session.flush()
        return user

    def update_user(
        self,
        session: Session,
        *,
        principal: Principal,
        user_id: UUID,
        role: str | None = None,
        is_active: bool | None = None,
        group_ids: list[UUID] | None = None,
        request_id: UUID | None = None,
    ) -> User:
        users = self._lock_admin(session, principal, user_id)
        user = users.get(user_id)
        if user is None:
            raise NotFoundError()
        changes: dict[str, Any] = {}
        if role is not None:
            changes["role"] = role
        if is_active is not None:
            changes["is_active"] = is_active
        if group_ids is not None:
            changes["group_ids"] = group_ids
        body = AdminUserPatchRequest.model_validate(changes)
        next_role = body.role if body.role is not None else user.role
        next_active = body.is_active if body.is_active is not None else user.is_active
        if user.role == "admin" and user.is_active and not (next_role == "admin" and next_active):
            others = session.scalar(
                select(func.count())
                .select_from(User)
                .where(User.id != user.id, User.role == "admin", User.is_active.is_(True))
            )
            if not others:
                raise ConflictError(
                    "Phải giữ ít nhất một quản trị viên đang hoạt động.",
                    code=DomainErrorCode.LAST_ACTIVE_ADMIN,
                )
        current_groups = set(
            session.scalars(select(UserGroup.group_id).where(UserGroup.user_id == user.id))
        )
        next_groups = self._groups(session, group_ids) if group_ids is not None else current_groups
        changed = (
            next_role != user.role or next_active != user.is_active or next_groups != current_groups
        )
        user.role, user.is_active = next_role, next_active
        if changed:
            user.auth_version += 1
            revoke_all_user_sessions(session, user.id)
            if next_groups != current_groups:
                session.execute(delete(UserGroup).where(UserGroup.user_id == user.id))
                session.add_all(
                    [UserGroup(user_id=user.id, group_id=gid) for gid in sorted(next_groups)]
                )
            self._audit(
                session,
                actor_id=UUID(principal.user_id),
                action="user.updated",
                target_type="user",
                target_id=user.id,
                request_id=request_id,
                metadata={
                    "role": user.role,
                    "is_active": user.is_active,
                    "group_count": len(next_groups),
                },
            )
        session.flush()
        return user

    def list_users(
        self, session: Session, *, principal: Principal, cursor: str | None = None, limit: int = 20
    ) -> tuple[list[User], str | None]:
        self._require_admin(session, principal)
        if not 1 <= limit <= 100:
            raise ValidationDomainError("Giới hạn không hợp lệ.")
        stmt = select(User)
        if cursor is not None:
            data = _decode_cursor(cursor, "users", {"created_at", "id"})
            try:
                created = datetime.fromisoformat(data["created_at"])
                uid = UUID(data["id"])
                if created.tzinfo is None:
                    raise ValueError
            except ValueError as exc:
                raise ValidationDomainError("Cursor không hợp lệ.") from exc
            stmt = stmt.where(
                or_(User.created_at < created, (User.created_at == created) & (User.id < uid))
            )
        rows = list(
            session.scalars(stmt.order_by(User.created_at.desc(), User.id.desc()).limit(limit + 1))
        )
        page = rows[:limit]
        next_cursor = (
            _encode_cursor("users", created_at=page[-1].created_at.isoformat(), id=str(page[-1].id))
            if len(rows) > limit
            else None
        )
        return page, next_cursor

    def list_groups(
        self, session: Session, *, principal: Principal, cursor: str | None = None, limit: int = 20
    ) -> tuple[list[Group], str | None]:
        current = self._authz.validate_principal(session, principal)
        if not 1 <= limit <= 100:
            raise ValidationDomainError("Giới hạn không hợp lệ.")
        stmt = select(Group)
        if current.role != "admin":
            assigned = select(UserGroup.group_id).where(UserGroup.user_id == UUID(current.user_id))
            if current.role == "manager":
                stmt = stmt.where(or_(Group.id.in_(assigned), Group.slug == "all"))
            else:
                stmt = stmt.where(Group.id.in_(assigned))
        if cursor is not None:
            data = _decode_cursor(cursor, "groups", {"slug"})
            if not data["slug"] or len(data["slug"]) > 64:
                raise ValidationDomainError("Cursor không hợp lệ.")
            stmt = stmt.where(Group.slug > data["slug"])
        rows = list(session.scalars(stmt.order_by(Group.slug).limit(limit + 1)))
        page = rows[:limit]
        next_cursor = _encode_cursor("groups", slug=page[-1].slug) if len(rows) > limit else None
        return page, next_cursor

    def create_group(
        self,
        session: Session,
        *,
        principal: Principal,
        slug: str,
        name: str,
        request_id: UUID | None = None,
    ) -> Group:
        self._lock_admin(session, principal)
        body = AdminGroupCreateRequest(slug=slug, name=name)
        if session.scalar(select(Group.id).where(Group.slug == body.slug)) is not None:
            raise ConflictError("Slug nhóm đã được sử dụng.")
        group = Group(id=uuid4(), slug=body.slug, name=body.name, is_system=False)
        session.add(group)
        self._audit(
            session,
            actor_id=UUID(principal.user_id),
            action="group.created",
            target_type="group",
            target_id=group.id,
            request_id=request_id,
            metadata={},
        )
        session.flush()
        return group

    def set_document_acl(
        self,
        session: Session,
        *,
        principal: Principal,
        document_id: UUID,
        group_ids: list[UUID],
        request_id: UUID | None = None,
    ) -> Document:
        self._lock_admin(session, principal)
        ids = self._groups(session, group_ids, nonempty=True)
        document = session.get(Document, document_id, with_for_update=True, populate_existing=True)
        if document is None or document.status != "active":
            raise NotFoundError(code=DomainErrorCode.DOCUMENT_NOT_FOUND)
        session.execute(delete(DocumentACL).where(DocumentACL.document_id == document.id))
        session.add_all([DocumentACL(document_id=document.id, group_id=gid) for gid in sorted(ids)])
        self._audit(
            session,
            actor_id=UUID(principal.user_id),
            action="document.acl_updated",
            target_type="document",
            target_id=document.id,
            request_id=request_id,
            metadata={"group_ids": [str(gid) for gid in sorted(ids)]},
        )
        session.flush()
        return document

    def bootstrap_admin(
        self, session: Session, *, email: str, display_name: str, password: str
    ) -> User:
        """Create an admin once, preserving every existing account's credentials/role."""
        body = AdminUserCreateRequest(
            email=email, display_name=display_name, password=password, role="admin", group_ids=[]
        )
        self._bound_transaction(session)
        acquire_admin_membership_lock(session)
        existing = session.scalar(select(User).where(User.email == body.email).with_for_update())
        if session.scalar(select(Group.id).where(Group.slug == "all")) is None:
            session.add(Group(id=uuid4(), slug="all", name="All users", is_system=True))
        if existing is not None:
            session.flush()
            return existing
        user = User(
            id=uuid4(),
            email=body.email,
            display_name=body.display_name,
            password_hash=self._passwords.hash(body.password),
            role="admin",
            is_active=True,
            auth_version=1,
        )
        session.add(user)
        self._audit(
            session,
            actor_id=None,
            action="admin.bootstrapped",
            target_type="user",
            target_id=user.id,
            request_id=None,
            metadata={},
        )
        session.flush()
        return user
