"""Document and ingestion job HTTP endpoints (§10)."""

from __future__ import annotations

import base64
import binascii
import json
from datetime import datetime
from typing import Annotated
from urllib.parse import quote
from uuid import UUID

from fastapi import APIRouter, Depends, File, Form, Query, Request, Response, UploadFile
from pydantic import ValidationError as PydanticValidationError
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.api.deps import (
    get_authz_service,
    get_current_principal,
    get_db_session,
    get_document_service,
    get_request_uuid,
    get_storage_provider,
)
from app.api.upload_guard import BoundedUploadRoute, check_upload_deadline
from app.core.config import Settings, get_settings
from app.core.errors import (
    ConflictError,
    DomainError,
    DomainErrorCode,
    NotFoundError,
    ValidationDomainError,
)
from app.db.models import (
    Document,
    DocumentACL,
    DocumentVersion,
    IngestionJob,
)
from app.domain.rag import Principal
from app.ingestion.models import IngestionError
from app.ingestion.validation import validate_file_for_ingestion
from app.schemas.documents import (
    DocumentAcceptResponse,
    DocumentListResponse,
    DocumentPatchRequest,
    DocumentResponse,
    DocumentUploadMetadata,
    DocumentVersionSummary,
    JobRetryResponse,
    JobStatusResponse,
    VersionUploadMetadata,
)
from app.services.authz import AuthorizationService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider

router = APIRouter(tags=["documents"], route_class=BoundedUploadRoute)


async def _read_bounded_upload(file: UploadFile, max_bytes: int) -> bytes:
    chunks: list[bytes] = []
    total = 0
    chunk_size = 65536
    while True:
        part = await file.read(chunk_size)
        if not part:
            break
        total += len(part)
        if total > max_bytes:
            raise DomainError(
                code=DomainErrorCode.UPLOAD_TOO_LARGE,
                message=f"Kích thước tệp vượt quá giới hạn {max_bytes} bytes.",
                status_code=413,
            )
        chunks.append(part)
    data = b"".join(chunks)
    if not data:
        raise ValidationDomainError("Tệp tải lên không được rỗng.")
    return data


def _map_ingestion_error(exc: IngestionError) -> DomainError:
    code_map = {
        "UPLOAD_TOO_LARGE": DomainErrorCode.UPLOAD_TOO_LARGE,
        "UNSUPPORTED_MEDIA_TYPE": DomainErrorCode.UNSUPPORTED_MEDIA_TYPE,
    }
    return DomainError(
        code=code_map.get(exc.ingestion_code.value, DomainErrorCode.VALIDATION_ERROR),
        message=exc.message,
        status_code=exc.status_code,
    )


def _to_doc_response(
    session: Session,
    doc: Document,
    *,
    include_non_ready_latest: bool = False,
    principal: Principal | None = None,
) -> DocumentResponse:
    group_ids: list[UUID] = list(
        session.scalars(select(DocumentACL.group_id).where(DocumentACL.document_id == doc.id)).all()
    )
    if include_non_ready_latest:
        latest = session.scalar(
            select(DocumentVersion)
            .where(DocumentVersion.document_id == doc.id)
            .order_by(DocumentVersion.version_number.desc())
            .limit(1)
        )
    elif doc.active_version_id is not None:
        latest = session.get(DocumentVersion, doc.active_version_id)
    else:
        latest = None
    can_manage = include_non_ready_latest and principal is not None
    latest_job = (
        session.scalar(
            select(IngestionJob)
            .where(IngestionJob.version_id == latest.id)
            .order_by(IngestionJob.created_at.desc(), IngestionJob.id.desc())
            .limit(1)
        )
        if can_manage and latest is not None
        else None
    )
    can_retry = bool(
        can_manage
        and principal is not None
        and latest is not None
        and latest.status == "FAILED"
        and latest_job is not None
        and latest_job.status == "FAILED"
        and latest_job.is_retriable
        and (principal.role == "admin" or latest.uploaded_by == UUID(principal.user_id))
    )
    latest_summary = (
        DocumentVersionSummary(
            id=latest.id,
            version_number=latest.version_number,
            status=latest.status,
            original_filename=latest.filename,
            mime=latest.mime,
            size_bytes=latest.size_bytes,
            effective_from=latest.effective_from,
            created_at=latest.created_at,
        )
        if latest is not None
        else None
    )
    return DocumentResponse(
        id=doc.id,
        title=doc.title,
        status=doc.status,
        owner_id=doc.owner_id,
        active_version_id=doc.active_version_id,
        group_ids=group_ids,
        created_at=doc.created_at,
        latest_version=latest_summary,
        latest_version_id=latest.id if can_manage and latest is not None else None,
        latest_version_status=latest.status if can_manage and latest is not None else None,
        latest_job_id=latest_job.id if latest_job is not None else None,
        can_retry=can_retry,
    )


def _encode_document_cursor(doc: Document) -> str:
    data = {"kind": "documents", "created_at": doc.created_at.isoformat(), "id": str(doc.id)}
    return base64.urlsafe_b64encode(json.dumps(data, separators=(",", ":")).encode()).decode()


def _decode_document_cursor(cursor: str) -> tuple[datetime, UUID]:
    try:
        if len(cursor) > 2048:
            raise ValueError
        data = json.loads(base64.b64decode(cursor.encode("ascii"), altchars=b"-_", validate=True))
        if (
            not isinstance(data, dict)
            or set(data) != {"kind", "created_at", "id"}
            or data["kind"] != "documents"
            or not isinstance(data["created_at"], str)
            or not isinstance(data["id"], str)
        ):
            raise ValueError
        created_at, document_id = datetime.fromisoformat(data["created_at"]), UUID(data["id"])
        if created_at.tzinfo is None:
            raise ValueError
        return created_at, document_id
    except (ValueError, TypeError, UnicodeError, binascii.Error) as exc:
        raise ValidationDomainError("Cursor không hợp lệ.") from exc


@router.get("/documents", response_model=DocumentListResponse)
def list_documents(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
    cursor: Annotated[str | None, Query(max_length=2048)] = None,
    q: Annotated[str | None, Query(max_length=200)] = None,
) -> DocumentListResponse:
    before = _decode_document_cursor(cursor) if cursor is not None else None
    if before is not None and offset:
        raise ValidationDomainError("Không kết hợp cursor với offset.")
    base_stmt = select(Document).where(Document.status != "deleted")
    if q:
        base_stmt = base_stmt.where(Document.title.icontains(q, autoescape=True))
    pid = UUID(principal.user_id)
    if principal.role != "admin":
        eff_groups = authz.effective_group_ids(session, pid)
        if not eff_groups:
            return DocumentListResponse(items=[], total=0)
        accessible_doc_ids = select(DocumentACL.document_id).where(
            DocumentACL.group_id.in_(eff_groups)
        )
        base_stmt = base_stmt.where(Document.id.in_(accessible_doc_ids))
        ready_versions = select(DocumentVersion.id).where(DocumentVersion.status == "READY")
        if principal.role == "manager":
            base_stmt = base_stmt.where(
                or_(Document.active_version_id.in_(ready_versions), Document.owner_id == pid)
            )
        else:
            base_stmt = base_stmt.where(Document.active_version_id.in_(ready_versions))

    total = int(session.scalar(select(func.count()).select_from(base_stmt.subquery())) or 0)
    if before is not None:
        created_at, document_id = before
        base_stmt = base_stmt.where(
            or_(
                Document.created_at < created_at,
                (Document.created_at == created_at) & (Document.id < document_id),
            )
        )
    docs = list(
        session.scalars(
            base_stmt.order_by(Document.created_at.desc(), Document.id.desc())
            .offset(offset)
            .limit(limit + 1)
        ).all()
    )
    return DocumentListResponse(
        items=[
            _to_doc_response(
                session,
                d,
                include_non_ready_latest=authz.can_manage_document(session, principal, d.id),
                principal=principal,
            )
            for d in docs[:limit]
        ],
        total=total,
        next_cursor=_encode_document_cursor(docs[limit - 1]) if len(docs) > limit else None,
    )


@router.post("/documents", response_model=DocumentAcceptResponse, status_code=202)
async def upload_document(
    request: Request,
    file: Annotated[UploadFile, File(...)],
    metadata: Annotated[str, Form(...)],
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
    doc_service: Annotated[DocumentService, Depends(get_document_service)],
    storage: Annotated[LocalPrivateStorageProvider, Depends(get_storage_provider)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> DocumentAcceptResponse:
    try:
        parsed_meta = DocumentUploadMetadata.model_validate(json.loads(metadata))
    except (json.JSONDecodeError, PydanticValidationError) as exc:
        raise ValidationDomainError("Metadata tài liệu không hợp lệ.") from exc

    filename = file.filename or "upload.bin"
    raw_bytes = await _read_bounded_upload(file, settings.max_upload_bytes)
    deadline = request.state.upload_deadline_monotonic
    check_upload_deadline(deadline)
    storage_key = doc_service.create_upload_lease(session, UUID(principal.user_id))
    tmp_path, sha256, size_bytes = storage.write_temp_bytes(
        storage_key, raw_bytes, max_bytes=settings.max_upload_bytes
    )
    try:
        validated = validate_file_for_ingestion(
            tmp_path,
            original_filename=filename,
            max_upload_bytes=settings.max_upload_bytes,
            max_docx_uncompressed_bytes=settings.max_docx_uncompressed_bytes,
            max_docx_zip_entries=settings.max_docx_zip_entries,
        )
        check_upload_deadline(deadline)
        result = doc_service.finalize_new_document(
            session,
            principal=principal,
            storage_key=storage_key,
            filename=filename,
            mime=validated.mime_type,
            size_bytes=size_bytes,
            sha256=sha256,
            title=parsed_meta.title,
            group_ids=parsed_meta.group_ids,
            effective_from=parsed_meta.effective_from,
            request_id=request_id,
            deadline_monotonic=deadline,
        )
        check_upload_deadline(deadline)
        session.commit()
    except IngestionError as exc:
        session.rollback()
        storage.delete_if_exists(storage_key, temp_only=True)
        raise _map_ingestion_error(exc) from exc
    except Exception:
        session.rollback()
        storage.delete_if_exists(storage_key, temp_only=True)
        raise

    return DocumentAcceptResponse(
        document_id=result["document_id"],
        version_id=result["version_id"],
        job_id=result["job_id"],
        status=result["status"],
    )


@router.get("/documents/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> DocumentResponse:
    if not authz.can_read_document(session, principal, document_id):
        raise NotFoundError("Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND)
    doc = session.get(Document, document_id)
    if doc is None or doc.status == "deleted":
        raise NotFoundError("Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND)
    can_manage = authz.can_manage_document(session, principal, document_id)
    if not can_manage:
        active = (
            session.get(DocumentVersion, doc.active_version_id)
            if doc.active_version_id is not None
            else None
        )
        if active is None or active.status != "READY":
            raise NotFoundError("Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND)
    return _to_doc_response(session, doc, include_non_ready_latest=can_manage, principal=principal)


@router.patch("/documents/{document_id}", response_model=DocumentResponse)
def patch_document(
    document_id: UUID,
    body: DocumentPatchRequest,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    doc_service: Annotated[DocumentService, Depends(get_document_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> DocumentResponse:
    doc = doc_service.update_title(
        session,
        principal=principal,
        document_id=document_id,
        title=body.title,
        request_id=request_id,
    )
    session.commit()
    session.refresh(doc)
    return _to_doc_response(session, doc, include_non_ready_latest=True, principal=principal)


@router.post(
    "/documents/{document_id}/versions",
    response_model=DocumentAcceptResponse,
    status_code=202,
)
async def upload_document_version(
    request: Request,
    document_id: UUID,
    file: Annotated[UploadFile, File(...)],
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
    doc_service: Annotated[DocumentService, Depends(get_document_service)],
    storage: Annotated[LocalPrivateStorageProvider, Depends(get_storage_provider)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
    metadata: Annotated[str | None, Form()] = None,
) -> DocumentAcceptResponse:
    parsed_meta = VersionUploadMetadata()
    if metadata is not None:
        try:
            parsed_meta = VersionUploadMetadata.model_validate(json.loads(metadata))
        except (json.JSONDecodeError, PydanticValidationError) as exc:
            raise ValidationDomainError("Metadata phiên bản không hợp lệ.") from exc

    filename = file.filename or "upload.bin"
    raw_bytes = await _read_bounded_upload(file, settings.max_upload_bytes)
    deadline = request.state.upload_deadline_monotonic
    check_upload_deadline(deadline)
    storage_key = doc_service.create_upload_lease(session, UUID(principal.user_id))
    tmp_path, sha256, size_bytes = storage.write_temp_bytes(
        storage_key, raw_bytes, max_bytes=settings.max_upload_bytes
    )
    try:
        validated = validate_file_for_ingestion(
            tmp_path,
            original_filename=filename,
            max_upload_bytes=settings.max_upload_bytes,
            max_docx_uncompressed_bytes=settings.max_docx_uncompressed_bytes,
            max_docx_zip_entries=settings.max_docx_zip_entries,
        )
        check_upload_deadline(deadline)
        result = doc_service.finalize_new_version(
            session,
            principal=principal,
            document_id=document_id,
            storage_key=storage_key,
            filename=filename,
            mime=validated.mime_type,
            size_bytes=size_bytes,
            sha256=sha256,
            effective_from=parsed_meta.effective_from,
            request_id=request_id,
            deadline_monotonic=deadline,
        )
        check_upload_deadline(deadline)
        session.commit()
    except IngestionError as exc:
        session.rollback()
        storage.delete_if_exists(storage_key, temp_only=True)
        raise _map_ingestion_error(exc) from exc
    except Exception:
        session.rollback()
        storage.delete_if_exists(storage_key, temp_only=True)
        raise

    return DocumentAcceptResponse(
        document_id=result["document_id"],
        version_id=result["version_id"],
        job_id=result["job_id"],
        status=result["status"],
    )


@router.get("/documents/{document_id}/download")
def download_document(
    document_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
    storage: Annotated[LocalPrivateStorageProvider, Depends(get_storage_provider)],
    version_id: Annotated[UUID | None, Query()] = None,
) -> Response:
    if not authz.can_read_document(session, principal, document_id):
        raise NotFoundError("Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND)
    doc = session.get(Document, document_id)
    if doc is None or doc.status == "deleted" or doc.active_version_id is None:
        raise NotFoundError("Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND)
    if version_id is not None and version_id != doc.active_version_id:
        raise ConflictError(
            code=DomainErrorCode.SOURCE_VERSION_CHANGED,
            message="Phiên bản tài liệu nguồn đã thay đổi.",
        )
    ver = session.get(DocumentVersion, doc.active_version_id)
    if ver is None or ver.status != "READY":
        raise NotFoundError("Không tìm thấy phiên bản tài liệu.", code=DomainErrorCode.NOT_FOUND)

    content = storage.read_final_bytes(ver.storage_key, expected_sha256=ver.sha256)
    ascii_fallback = ver.filename.encode("ascii", "ignore").decode("ascii") or "document"
    ascii_fallback = ascii_fallback.replace('"', "")
    encoded_name = quote(ver.filename)
    headers = {
        "Cache-Control": "no-store",
        "X-Content-Type-Options": "nosniff",
        "Content-Disposition": (
            f"attachment; filename=\"{ascii_fallback}\"; filename*=UTF-8''{encoded_name}"
        ),
    }
    return Response(content=content, media_type=ver.mime, headers=headers)


@router.delete("/documents/{document_id}", status_code=204)
def delete_document(
    document_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    doc_service: Annotated[DocumentService, Depends(get_document_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> Response:
    doc_service.soft_delete_document(
        session,
        principal=principal,
        document_id=document_id,
        request_id=request_id,
    )
    session.commit()
    return Response(status_code=204)


@router.get("/jobs/{job_id}", response_model=JobStatusResponse)
def get_job_status(
    job_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> JobStatusResponse:
    job = session.get(IngestionJob, job_id)
    if job is None:
        raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)
    ver = session.get(DocumentVersion, job.version_id)
    if ver is None or not authz.can_manage_document(session, principal, ver.document_id):
        raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)
    return JobStatusResponse(
        id=job.id,
        version_id=job.version_id,
        document_id=ver.document_id,
        status=job.status,
        attempt=job.attempt,
        max_attempts=3,
        is_retriable=job.is_retriable,
        error_code=job.error_code,
        error_detail_safe=job.error_detail_safe,
        created_at=job.created_at,
        started_at=job.started_at,
        finished_at=job.finished_at,
    )


@router.post("/jobs/{job_id}/retry", response_model=JobRetryResponse, status_code=202)
def retry_job(
    job_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    doc_service: Annotated[DocumentService, Depends(get_document_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> JobRetryResponse:
    result = doc_service.retry_job(
        session,
        principal=principal,
        job_id=job_id,
        request_id=request_id,
    )
    session.commit()
    return JobRetryResponse(
        job_id=result["job_id"],
        version_id=result["version_id"],
        status=result["status"],
    )
