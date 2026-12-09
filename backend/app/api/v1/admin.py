"""Admin-only user/group mutations, group discovery and document ACL routes."""

from __future__ import annotations

from typing import Annotated, cast
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import (
    get_authz_service,
    get_current_principal,
    get_db_session,
    get_request_uuid,
)
from app.api.v1.documents import _to_doc_response
from app.core.config import Settings, get_settings
from app.core.errors import ForbiddenError
from app.db.models import User, UserGroup
from app.domain.rag import Principal
from app.schemas.admin import (
    AdminGroupCreateRequest,
    AdminUserCreateRequest,
    AdminUserListResponse,
    AdminUserPatchRequest,
    AdminUserResponse,
    DocumentACLRequest,
    GroupListResponse,
    GroupResponse,
    Role,
)
from app.schemas.documents import DocumentResponse
from app.services.admin import AdminService
from app.services.authz import AuthorizationService

router = APIRouter(tags=["admin"])


def get_admin_service(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> AdminService:
    service = getattr(request.app.state, "admin_service", None)
    if not isinstance(service, AdminService):
        service = AdminService(settings=settings, authz=authz)
        request.app.state.admin_service = service
    return service


def get_admin_principal(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> Principal:
    current = authz.validate_principal(session, principal)
    if current.role != "admin":
        raise ForbiddenError()
    return current


def _user_response(session: Session, user: User) -> AdminUserResponse:
    group_ids = list(
        session.scalars(
            select(UserGroup.group_id)
            .where(UserGroup.user_id == user.id)
            .order_by(UserGroup.group_id)
        )
    )
    return AdminUserResponse(
        id=user.id,
        email=user.email,
        display_name=user.display_name,
        role=cast(Role, user.role),
        is_active=user.is_active,
        group_ids=group_ids,
        created_at=user.created_at,
    )


@router.get("/admin/users", response_model=AdminUserListResponse)
def list_users(
    principal: Annotated[Principal, Depends(get_admin_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    cursor: Annotated[str | None, Query(max_length=2048)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> AdminUserListResponse:
    users, next_cursor = service.list_users(
        session, principal=principal, cursor=cursor, limit=limit
    )
    return AdminUserListResponse(
        items=[_user_response(session, user) for user in users], next_cursor=next_cursor
    )


@router.post("/admin/users", response_model=AdminUserResponse, status_code=201)
def create_user(
    body: AdminUserCreateRequest,
    principal: Annotated[Principal, Depends(get_admin_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> AdminUserResponse:
    user = service.create_user(
        session,
        principal=principal,
        email=body.email,
        display_name=body.display_name,
        password=body.password,
        role=body.role,
        group_ids=body.group_ids,
        request_id=request_id,
    )
    response = _user_response(session, user)
    session.commit()
    return response


@router.patch("/admin/users/{user_id}", response_model=AdminUserResponse)
def update_user(
    user_id: UUID,
    body: AdminUserPatchRequest,
    principal: Annotated[Principal, Depends(get_admin_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> AdminUserResponse:
    user = service.update_user(
        session,
        principal=principal,
        user_id=user_id,
        role=body.role,
        is_active=body.is_active,
        group_ids=body.group_ids,
        request_id=request_id,
    )
    response = _user_response(session, user)
    session.commit()
    return response


@router.get("/groups", response_model=GroupListResponse)
def list_groups(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    cursor: Annotated[str | None, Query(max_length=2048)] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> GroupListResponse:
    groups, next_cursor = service.list_groups(
        session, principal=principal, cursor=cursor, limit=limit
    )
    return GroupListResponse(
        items=[GroupResponse.model_validate(group) for group in groups], next_cursor=next_cursor
    )


@router.post("/admin/groups", response_model=GroupResponse, status_code=201)
def create_group(
    body: AdminGroupCreateRequest,
    principal: Annotated[Principal, Depends(get_admin_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> GroupResponse:
    group = service.create_group(
        session, principal=principal, slug=body.slug, name=body.name, request_id=request_id
    )
    response = GroupResponse.model_validate(group)
    session.commit()
    return response


@router.put("/documents/{document_id}/acl", response_model=DocumentResponse)
def set_document_acl(
    document_id: UUID,
    body: DocumentACLRequest,
    principal: Annotated[Principal, Depends(get_admin_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    service: Annotated[AdminService, Depends(get_admin_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> DocumentResponse:
    document = service.set_document_acl(
        session,
        principal=principal,
        document_id=document_id,
        group_ids=body.group_ids,
        request_id=request_id,
    )
    response = _to_doc_response(
        session, document, include_non_ready_latest=True, principal=principal
    )
    session.commit()
    return response
