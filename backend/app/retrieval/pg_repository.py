"""PostgreSQL-backed ChunkRepository with live ACL & generation recheck (§8.1, §8.2.5)."""

from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.db.models import (
    Chunk,
    Document,
    DocumentACL,
    DocumentVersion,
    IndexGeneration,
    User,
    UserGroup,
)
from app.domain.rag import AuthoritativeChunk, Principal, RetrievalScope
from app.ingestion.models import Locator


class PgChunkRepository:
    """Authoritative ChunkRepository backed by PostgreSQL (Phase 4+)."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def get_authorized_chunks(
        self,
        chunk_ids: list[UUID],
        principal: Principal,
        scope: RetrievalScope,
    ) -> dict[UUID, AuthoritativeChunk]:
        if not chunk_ids or scope.is_empty:
            return {}
        try:
            with self._session_factory() as session:
                from app.services.authz import AuthorizationService

                if principal.session_family_id is not None:
                    AuthorizationService().validate_principal(session, principal)
                user = session.get(User, principal.user_id)
                if user is None or not user.is_active:
                    return {}

                stmt = (
                    select(Chunk, DocumentVersion, Document)
                    .join(DocumentVersion, Chunk.version_id == DocumentVersion.id)
                    .join(Document, Document.active_version_id == DocumentVersion.id)
                    .join(
                        IndexGeneration,
                        IndexGeneration.id == DocumentVersion.active_index_generation_id,
                    )
                    .where(
                        Chunk.id.in_(chunk_ids),
                        DocumentVersion.id.in_(list(scope.allowed_version_ids)),
                        Document.status == "active",
                        DocumentVersion.status == "READY",
                        IndexGeneration.status == "PUBLISHED",
                    )
                )

                rows = session.execute(stmt).all()
                if not rows:
                    return {}

                # Re-fetch current ACL groups for matched documents
                doc_ids = list({doc.id for _, _, doc in rows})
                acl_rows = session.execute(
                    select(DocumentACL.document_id, DocumentACL.group_id).where(
                        DocumentACL.document_id.in_(doc_ids)
                    )
                ).all()
                doc_acl_gids: dict[UUID, set[UUID]] = {}
                for did, gid in acl_rows:
                    doc_acl_gids.setdefault(did, set()).add(gid)

                # Resolve group slugs for citation/AuthoritativeChunk metadata
                from app.db.models import Group

                all_groups = {g.id: g.slug for g in session.scalars(select(Group)).all()}
                user_gids: set[UUID] = set()
                if user.role != "admin":
                    user_gids = set(
                        session.scalars(
                            select(UserGroup.group_id).where(UserGroup.user_id == principal.user_id)
                        ).all()
                    )
                    for gid, slug in all_groups.items():
                        if slug == "all":
                            user_gids.add(gid)

                out: dict[UUID, AuthoritativeChunk] = {}
                for ch, ver, doc in rows:
                    gids = doc_acl_gids.get(doc.id, set())
                    if user.role != "admin" and not (user_gids & gids):
                        continue
                    expected_gen = scope.version_to_generation.get(ver.id)
                    if expected_gen is None or ver.active_index_generation_id != expected_gen:
                        continue
                    locator = Locator(
                        page=ch.page,
                        section=ch.section,
                        line_start=ch.line_start,
                        line_end=ch.line_end,
                        paragraph_start=ch.paragraph_start,
                        paragraph_end=ch.paragraph_end,
                    )
                    out[ch.id] = AuthoritativeChunk(
                        chunk_id=ch.id,
                        document_id=doc.id,
                        version_id=ver.id,
                        generation_id=expected_gen,
                        title=doc.title,
                        fixture_id=doc.fixture_id or str(doc.id),
                        version_number=ver.version_number,
                        ordinal=ch.ordinal,
                        effective_from=ver.effective_from,
                        language="vi",
                        text=ch.text,
                        text_hash=ch.text_hash,
                        locator=locator,
                        group_slugs=sorted(all_groups[g] for g in gids if g in all_groups),
                    )
                return out
        except ServiceUnavailableError:
            raise
        except Exception as exc:
            raise ServiceUnavailableError(
                "Không thể truy xuất dữ liệu tài liệu từ PostgreSQL.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc
