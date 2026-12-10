"""PostgreSQL-backed AuthorizationService & Phase 4 dev principal extractor (§9.1, A04-8)."""

from __future__ import annotations

from datetime import UTC, date, datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.errors import AuthRequiredError, DomainErrorCode, ForbiddenError, NotFoundError
from app.db.models import (
    Document,
    DocumentACL,
    DocumentVersion,
    Group,
    IndexGeneration,
    RefreshSession,
    User,
    UserGroup,
)
from app.domain.rag import Principal, RetrievalScope


class AuthorizationService:
    """Real RBAC + document-ACL authorization backed by PostgreSQL (§9.1)."""

    def resolve_principal(self, session: Session, user_id: UUID) -> tuple[Principal, int]:
        user = session.get(User, user_id, populate_existing=True)
        if user is None or not user.is_active:
            raise AuthRequiredError("Tài khoản không tồn tại hoặc đã bị vô hiệu hóa.")
        slugs = list(
            session.scalars(
                select(Group.slug)
                .join(UserGroup, UserGroup.group_id == Group.id)
                .where(UserGroup.user_id == user_id)
            ).all()
        )
        effective_slugs = tuple(sorted(set(slugs) | {"all"}))
        principal = Principal(
            user_id=str(user.id),
            role=user.role,
            group_slugs=effective_slugs,
            auth_version=int(user.auth_version),
        )
        return principal, int(user.auth_version)

    def validate_principal(self, session: Session, principal: Principal) -> Principal:
        if principal.access_expires_at is not None and principal.access_expires_at <= datetime.now(
            UTC
        ):
            raise AuthRequiredError()
        fresh, version = self.resolve_principal(session, UUID(principal.user_id))
        if version != principal.auth_version:
            raise AuthRequiredError()
        if principal.session_family_id is not None:
            from sqlalchemy import func

            live = session.scalar(
                select(RefreshSession.id).where(
                    RefreshSession.user_id == UUID(principal.user_id),
                    RefreshSession.family_id == UUID(principal.session_family_id),
                    RefreshSession.revoked_at.is_(None),
                    RefreshSession.expires_at > func.clock_timestamp(),
                )
            )
            if live is None:
                raise AuthRequiredError()
        return fresh.model_copy(
            update={
                "session_family_id": principal.session_family_id,
                "access_expires_at": principal.access_expires_at,
            }
        )

    def resolve_dev_principal(
        self, session: Session, settings: Settings, user_id: UUID | None
    ) -> Principal:
        """Dev-only principal extractor (Phase 4 only; blocked outside dev/test per A04-8)."""
        if settings.app_env not in ("development", "test") or not settings.allow_dev_auth_bypass:
            raise AuthRequiredError("Yêu cầu xác thực hợp lệ.")
        if user_id is None:
            raise AuthRequiredError("Thiếu thông tin người dùng dev.")
        principal, _ = self.resolve_principal(session, user_id)
        return principal

    def effective_group_ids(self, session: Session, user_id: UUID) -> set[UUID]:
        user = session.get(User, user_id, populate_existing=True)
        if user is None or not user.is_active:
            return set()
        user_gids = set(
            session.scalars(select(UserGroup.group_id).where(UserGroup.user_id == user_id)).all()
        )
        all_gid = session.scalar(select(Group.id).where(Group.slug == "all"))
        if all_gid is not None:
            user_gids.add(all_gid)
        return user_gids

    def can_read_document(self, session: Session, principal: Principal, doc_id: UUID) -> bool:
        pid = UUID(principal.user_id)
        if principal.session_family_id is not None:
            try:
                self.validate_principal(session, principal)
            except AuthRequiredError:
                return False
        user = session.get(User, pid, populate_existing=True)
        doc = session.get(Document, doc_id)
        if user is None or not user.is_active or doc is None or doc.status != "active":
            return False
        if user.role == "admin":
            return True
        user_gids = self.effective_group_ids(session, pid)
        if not user_gids:
            return False
        doc_gids = set(
            session.scalars(
                select(DocumentACL.group_id).where(DocumentACL.document_id == doc_id)
            ).all()
        )
        return bool(user_gids & doc_gids)

    def can_manage_document(self, session: Session, principal: Principal, doc_id: UUID) -> bool:
        """can_manage = active_user AND active_doc AND (admin OR (manager AND owner AND ACL))."""
        pid = UUID(principal.user_id)
        if principal.session_family_id is not None:
            try:
                self.validate_principal(session, principal)
            except AuthRequiredError:
                return False
        user = session.get(User, pid, populate_existing=True)
        doc = session.get(Document, doc_id)
        if user is None or not user.is_active or doc is None or doc.status != "active":
            return False
        if user.role == "admin":
            return True
        if user.role != "manager" or doc.owner_id != pid:
            return False
        return self.can_read_document(session, principal, doc_id)

    def validate_upload_groups(
        self, session: Session, principal: Principal, group_ids: list[UUID]
    ) -> list[UUID]:
        user = session.get(User, UUID(principal.user_id), populate_existing=True)
        if user is None or not user.is_active or user.role not in ("admin", "manager"):
            raise ForbiddenError("Nhân viên không có quyền tải tài liệu lên.")
        if not group_ids or len(set(group_ids)) != len(group_ids):
            raise ValueError("Danh sách nhóm quyền không hợp lệ hoặc bị trùng.")
        rows = session.scalars(select(Group).where(Group.id.in_(group_ids))).all()
        if len(rows) != len(group_ids):
            raise ValueError("Tồn tại nhóm quyền không tồn tại.")
        if user.role == "manager":
            allowed_gids = self.effective_group_ids(session, UUID(principal.user_id))
            if not set(group_ids).issubset(allowed_gids):
                raise ForbiddenError("Manager chỉ được gán tài liệu vào các nhóm của mình.")
        return group_ids

    def require_manage_document(
        self, session: Session, principal: Principal, doc_id: UUID
    ) -> Document:
        """Return active Document if manageable, else 404 (anti-enumeration per §9.1 / SEC11)."""
        if not self.can_manage_document(session, principal, doc_id):
            raise NotFoundError(
                "Không tìm thấy tài liệu.",
                code=DomainErrorCode.DOCUMENT_NOT_FOUND,
            )
        doc = session.get(Document, doc_id)
        assert doc is not None
        return doc

    def build_retrieval_scope(
        self, session: Session, principal: Principal, *, as_of: date | None = None
    ) -> RetrievalScope:
        """Build RetrievalScope from PostgreSQL active READY versions & PUBLISHED generations."""
        pid = UUID(principal.user_id)
        user = session.get(User, pid, populate_existing=True)
        if user is None or not user.is_active:
            return RetrievalScope(
                allowed_version_ids=frozenset(),
                version_to_generation={},
            )

        stmt = (
            select(
                DocumentVersion.id,
                DocumentVersion.active_index_generation_id,
            )
            .join(Document, Document.active_version_id == DocumentVersion.id)
            .join(
                IndexGeneration,
                IndexGeneration.id == DocumentVersion.active_index_generation_id,
            )
            .where(
                Document.status == "active",
                DocumentVersion.status == "READY",
                IndexGeneration.status == "PUBLISHED",
            )
        )
        if as_of is not None:
            stmt = stmt.where(DocumentVersion.effective_from <= as_of)

        if user.role != "admin":
            eff_gids = self.effective_group_ids(session, pid)
            if not eff_gids:
                return RetrievalScope(
                    allowed_version_ids=frozenset(),
                    version_to_generation={},
                )
            authorized_doc_ids = select(DocumentACL.document_id).where(
                DocumentACL.group_id.in_(eff_gids)
            )
            stmt = stmt.where(Document.id.in_(authorized_doc_ids))

        rows = session.execute(stmt).all()
        v_to_g: dict[UUID, UUID] = {
            vid: gid for vid, gid in rows if vid is not None and gid is not None
        }
        return RetrievalScope(
            allowed_version_ids=frozenset(v_to_g.keys()),
            version_to_generation=v_to_g,
        )
