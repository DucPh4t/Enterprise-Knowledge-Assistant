"""Document lifecycle, upload leases, retry, and soft-delete service (§6.1, §9.1, §10)."""

from __future__ import annotations

from datetime import UTC, date, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import func, select, text
from sqlalchemy.exc import DBAPIError, IntegrityError
from sqlalchemy.orm import Session

from app.api.upload_guard import check_upload_deadline
from app.core.errors import (
    ConflictError,
    DomainErrorCode,
    ForbiddenError,
    NotFoundError,
    ValidationError,
)
from app.db.locks import acquire_storage_key_lock
from app.db.models import (
    AuditEvent,
    Document,
    DocumentACL,
    DocumentVersion,
    IndexGeneration,
    IngestionJob,
    UploadLease,
    User,
)
from app.domain.rag import Principal
from app.ingestion.validation import validate_upload_metadata
from app.services.authz import AuthorizationService
from app.storage.local import LocalPrivateStorageProvider


def _db_now(session: Session) -> datetime:
    val = session.scalar(select(func.clock_timestamp()))
    assert isinstance(val, datetime)
    return val


def _handle_lock_timeout(exc: DBAPIError) -> None:
    msg = str(exc).lower()
    if "lock timeout" in msg or "55p03" in msg or "deadlock" in msg or "40p01" in msg:
        raise ConflictError(
            "Tài nguyên đang được xử lý bởi yêu cầu khác, vui lòng thử lại.",
            code=DomainErrorCode.RESOURCE_BUSY,
        ) from exc
    raise exc


class DocumentService:
    """Transactional Document + Version + Job + UploadLease service following §6.1 lock order."""

    def __init__(
        self,
        *,
        authz: AuthorizationService,
        storage: LocalPrivateStorageProvider,
        max_upload_bytes: int = 20 * 1024 * 1024,
        upload_lease_ttl_seconds: int = 600,
        db_lock_timeout_ms: int = 5000,
    ) -> None:
        self._authz = authz
        self._storage = storage
        self._max_upload_bytes = max_upload_bytes
        self._lease_ttl_seconds = upload_lease_ttl_seconds
        self._lock_timeout_ms = db_lock_timeout_ms

    def create_upload_lease(self, session: Session, uploader_id: UUID) -> UUID:
        key = uuid4()
        now = _db_now(session)
        lease = UploadLease(
            storage_key=key,
            uploader_id=uploader_id,
            expires_at=now + timedelta(seconds=self._lease_ttl_seconds),
        )
        session.add(lease)
        session.flush()
        return key

    def _validate_effective_from(self, effective_from: date | None) -> date:
        today = datetime.now(UTC).date()
        eff = effective_from or today
        if eff > today:
            raise ValidationError(
                "effective_from ở tương lai chưa được hỗ trợ trong MVP.",
                code=DomainErrorCode.FUTURE_EFFECTIVE_DATE_UNSUPPORTED,
            )
        return eff

    def finalize_new_document(
        self,
        session: Session,
        *,
        principal: Principal,
        storage_key: UUID,
        filename: str,
        mime: str,
        size_bytes: int,
        sha256: str,
        title: str,
        group_ids: list[UUID],
        effective_from: date | None = None,
        request_id: UUID | None = None,
        fixture_id: str | None = None,
        deterministic_doc_id: UUID | None = None,
        deterministic_version_id: UUID | None = None,
        deadline_monotonic: float | None = None,
    ) -> dict[str, Any]:
        clean_title = title.strip()
        if not clean_title or len(clean_title) > 200:
            raise ValidationError("Tiêu đề tài liệu phải từ 1 đến 200 ký tự.")
        eff_date = self._validate_effective_from(effective_from)
        validate_upload_metadata(
            filename=filename,
            size_bytes=size_bytes,
            max_upload_bytes=self._max_upload_bytes,
        )

        session.execute(text(f"SET LOCAL lock_timeout = '{self._lock_timeout_ms}ms'"))
        try:
            acquire_storage_key_lock(session, storage_key)
            lease = session.get(UploadLease, storage_key, with_for_update=True)
            now = _db_now(session)
            pid = UUID(principal.user_id)
            if lease is None or lease.uploader_id != pid or lease.expires_at <= now:
                raise ConflictError(
                    "Phiên tải lên không hợp lệ hoặc đã hết hạn.",
                    code=DomainErrorCode.RESOURCE_BUSY,
                )
            user = session.get(User, pid, with_for_update=True, populate_existing=True)
            if user is None or not user.is_active:
                raise ForbiddenError("Tài khoản không hoạt động.")
            self._authz.validate_principal(session, principal)
            valid_gids = self._authz.validate_upload_groups(session, principal, group_ids)

            check_upload_deadline(deadline_monotonic)
            self._storage.promote_temp_to_final(storage_key)

            doc_id = deterministic_doc_id or uuid4()
            ver_id = deterministic_version_id or uuid4()
            job_id = uuid4()

            doc = Document(
                id=doc_id,
                fixture_id=fixture_id,
                title=clean_title,
                owner_id=UUID(principal.user_id),
                status="active",
            )
            session.add(doc)
            session.flush()

            for gid in valid_gids:
                session.add(DocumentACL(document_id=doc_id, group_id=gid))

            ver = DocumentVersion(
                id=ver_id,
                document_id=doc_id,
                uploaded_by=UUID(principal.user_id),
                version_number=1,
                storage_key=storage_key,
                filename=filename,
                mime=mime,
                size_bytes=size_bytes,
                sha256=sha256,
                status="UPLOADED",
                effective_from=eff_date,
            )
            session.add(ver)
            session.flush()

            job = IngestionJob(
                id=job_id,
                version_id=ver_id,
                status="QUEUED",
                attempt=0,
                next_run_at=now,
                stage="queued",
            )
            session.add(job)
            session.delete(lease)
            session.add(
                AuditEvent(
                    id=uuid4(),
                    actor_id=UUID(principal.user_id),
                    action="document_created",
                    target_type="document",
                    target_id=doc_id,
                    result="success",
                    request_id=request_id or uuid4(),
                    metadata_safe={"version_id": str(ver_id), "job_id": str(job_id)},
                )
            )
            session.flush()
            return {
                "document_id": doc_id,
                "version_id": ver_id,
                "job_id": job_id,
                "status": "QUEUED",
            }
        except DBAPIError as exc:
            _handle_lock_timeout(exc)
            raise

    def finalize_new_version(
        self,
        session: Session,
        *,
        principal: Principal,
        document_id: UUID,
        storage_key: UUID,
        filename: str,
        mime: str,
        size_bytes: int,
        sha256: str,
        effective_from: date | None = None,
        request_id: UUID | None = None,
        deterministic_version_id: UUID | None = None,
        deadline_monotonic: float | None = None,
    ) -> dict[str, Any]:
        eff_date = self._validate_effective_from(effective_from)
        validate_upload_metadata(
            filename=filename,
            size_bytes=size_bytes,
            max_upload_bytes=self._max_upload_bytes,
        )
        session.execute(text(f"SET LOCAL lock_timeout = '{self._lock_timeout_ms}ms'"))
        try:
            acquire_storage_key_lock(session, storage_key)
            lease = session.get(UploadLease, storage_key, with_for_update=True)
            now = _db_now(session)
            pid = UUID(principal.user_id)
            if lease is None or lease.uploader_id != pid or lease.expires_at <= now:
                raise ConflictError(
                    "Phiên tải lên không hợp lệ hoặc đã hết hạn.",
                    code=DomainErrorCode.RESOURCE_BUSY,
                )
            user = session.get(User, pid, with_for_update=True, populate_existing=True)
            if user is None or not user.is_active:
                raise ForbiddenError("Tài khoản không hoạt động.")
            self._authz.validate_principal(session, principal)

            # Lock Document (order 6) then Versions sorted by UUID (order 7)
            doc = session.get(Document, document_id, with_for_update=True)
            if doc is None or not self._authz.can_manage_document(session, principal, document_id):
                raise NotFoundError(
                    "Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND
                )

            existing_versions = list(
                session.scalars(
                    select(DocumentVersion)
                    .where(DocumentVersion.document_id == document_id)
                    .order_by(DocumentVersion.id.asc())
                    .with_for_update()
                ).all()
            )
            if any(v.status in ("UPLOADED", "PROCESSING") for v in existing_versions):
                raise ConflictError(
                    "Tài liệu đang có phiên bản chờ xử lý.",
                    code=DomainErrorCode.VERSION_IN_PROGRESS,
                )
            if existing_versions:
                latest_eff = max(v.effective_from for v in existing_versions)
                if eff_date < latest_eff:
                    raise ValidationError(
                        "effective_from không được sớm hơn phiên bản mới nhất hiện có."
                    )
            next_num = max((v.version_number for v in existing_versions), default=0) + 1

            check_upload_deadline(deadline_monotonic)
            self._storage.promote_temp_to_final(storage_key)

            ver_id = deterministic_version_id or uuid4()
            job_id = uuid4()
            ver = DocumentVersion(
                id=ver_id,
                document_id=document_id,
                uploaded_by=UUID(principal.user_id),
                version_number=next_num,
                storage_key=storage_key,
                filename=filename,
                mime=mime,
                size_bytes=size_bytes,
                sha256=sha256,
                status="UPLOADED",
                effective_from=eff_date,
            )
            session.add(ver)
            try:
                session.flush()
            except IntegrityError as exc:
                raise ConflictError(
                    "Tài liệu đang có phiên bản chờ xử lý.",
                    code=DomainErrorCode.VERSION_IN_PROGRESS,
                ) from exc

            job = IngestionJob(
                id=job_id,
                version_id=ver_id,
                status="QUEUED",
                attempt=0,
                next_run_at=now,
                stage="queued",
            )
            session.add(job)
            session.delete(lease)
            session.add(
                AuditEvent(
                    id=uuid4(),
                    actor_id=UUID(principal.user_id),
                    action="document_version_created",
                    target_type="document_version",
                    target_id=ver_id,
                    result="success",
                    request_id=request_id or uuid4(),
                    metadata_safe={"document_id": str(document_id), "version_number": next_num},
                )
            )
            session.flush()
            return {
                "document_id": document_id,
                "version_id": ver_id,
                "job_id": job_id,
                "status": "QUEUED",
            }
        except DBAPIError as exc:
            _handle_lock_timeout(exc)
            raise

    def update_title(
        self,
        session: Session,
        *,
        principal: Principal,
        document_id: UUID,
        title: str,
        request_id: UUID | None = None,
    ) -> Document:
        clean = title.strip()
        if not clean or len(clean) > 200:
            raise ValidationError("Tiêu đề tài liệu phải từ 1 đến 200 ký tự.")
        session.execute(text(f"SET LOCAL lock_timeout = '{self._lock_timeout_ms}ms'"))
        try:
            session.get(User, UUID(principal.user_id), with_for_update=True, populate_existing=True)
            self._authz.validate_principal(session, principal)
            doc = session.get(Document, document_id, with_for_update=True)
            if doc is None or not self._authz.can_manage_document(session, principal, document_id):
                raise NotFoundError(
                    "Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND
                )
            doc.title = clean
            session.add(
                AuditEvent(
                    id=uuid4(),
                    actor_id=UUID(principal.user_id),
                    action="document_title_updated",
                    target_type="document",
                    target_id=document_id,
                    result="success",
                    request_id=request_id or uuid4(),
                    metadata_safe={"title": clean},
                )
            )
            session.flush()
            return doc
        except DBAPIError as exc:
            _handle_lock_timeout(exc)
            raise

    def soft_delete_document(
        self,
        session: Session,
        *,
        principal: Principal,
        document_id: UUID,
        request_id: UUID | None = None,
    ) -> None:
        session.execute(text(f"SET LOCAL lock_timeout = '{self._lock_timeout_ms}ms'"))
        try:
            user = session.get(
                User, UUID(principal.user_id), with_for_update=True, populate_existing=True
            )
            self._authz.validate_principal(session, principal)
            if user is None or not user.is_active or user.role != "admin":
                raise ForbiddenError("Chỉ quản trị viên đang hoạt động mới có quyền xóa tài liệu.")
            doc = session.get(Document, document_id, with_for_update=True)
            if doc is None or doc.status == "deleted":
                raise NotFoundError(
                    "Không tìm thấy tài liệu.", code=DomainErrorCode.DOCUMENT_NOT_FOUND
                )
            now = _db_now(session)
            versions = list(
                session.scalars(
                    select(DocumentVersion)
                    .where(DocumentVersion.document_id == document_id)
                    .order_by(DocumentVersion.id.asc())
                    .with_for_update()
                ).all()
            )
            ver_ids = [v.id for v in versions]
            if ver_ids:
                jobs = list(
                    session.scalars(
                        select(IngestionJob)
                        .where(IngestionJob.version_id.in_(ver_ids))
                        .order_by(IngestionJob.id.asc())
                        .with_for_update()
                    ).all()
                )
                gens = list(
                    session.scalars(
                        select(IndexGeneration)
                        .where(IndexGeneration.version_id.in_(ver_ids))
                        .order_by(IndexGeneration.id.asc())
                        .with_for_update()
                    ).all()
                )
                for job in jobs:
                    if job.status in ("QUEUED", "RETRY_WAIT", "RUNNING"):
                        job.status = "FAILED"
                        job.error_code = DomainErrorCode.DOCUMENT_DELETED.value
                        job.error_detail_safe = "Tài liệu đã bị xóa."
                        job.is_retriable = False
                        job.lease_token = None
                        job.lease_expires_at = None
                        job.finished_at = now
                for gen in gens:
                    if gen.status != "ABANDONED":
                        gen.status = "ABANDONED"
                        gen.retired_at = now
                for ver in versions:
                    ver.active_index_generation_id = None
                    ver.status = "DELETED"

            doc.active_version_id = None
            doc.status = "deleted"
            doc.deleted_at = now
            session.add(
                AuditEvent(
                    id=uuid4(),
                    actor_id=UUID(principal.user_id),
                    action="document_deleted",
                    target_type="document",
                    target_id=document_id,
                    result="success",
                    request_id=request_id or uuid4(),
                    metadata_safe={"versions_deleted": len(versions)},
                )
            )
            session.flush()
        except DBAPIError as exc:
            _handle_lock_timeout(exc)
            raise

    def retry_job(
        self,
        session: Session,
        *,
        principal: Principal,
        job_id: UUID,
        request_id: UUID | None = None,
    ) -> dict[str, Any]:
        session.execute(text(f"SET LOCAL lock_timeout = '{self._lock_timeout_ms}ms'"))
        try:
            job_lookup = session.get(IngestionJob, job_id)
            if job_lookup is None:
                raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)
            ver_lookup = session.get(DocumentVersion, job_lookup.version_id)
            if ver_lookup is None:
                raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)

            pid = UUID(principal.user_id)
            user = session.get(User, pid, with_for_update=True, populate_existing=True)
            if user is None or not user.is_active:
                raise ForbiddenError("Tài khoản không hoạt động.")
            self._authz.validate_principal(session, principal)

            doc = session.get(Document, ver_lookup.document_id, with_for_update=True)
            if doc is None or not self._authz.can_manage_document(session, principal, doc.id):
                raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)
            if user.role != "admin" and ver_lookup.uploaded_by != pid:
                raise NotFoundError("Không tìm thấy tác vụ.", code=DomainErrorCode.JOB_NOT_FOUND)

            versions = list(
                session.scalars(
                    select(DocumentVersion)
                    .where(DocumentVersion.document_id == doc.id)
                    .order_by(DocumentVersion.id.asc())
                    .with_for_update()
                ).all()
            )
            latest_ver = max(versions, key=lambda v: v.version_number)
            if latest_ver.id != ver_lookup.id:
                raise ConflictError(
                    "Chỉ được phép thử lại phiên bản mới nhất của tài liệu.",
                    code=DomainErrorCode.VERSION_NOT_LATEST,
                )

            job = session.get(IngestionJob, job_id, with_for_update=True)
            assert job is not None
            successor = session.scalar(
                select(IngestionJob).where(IngestionJob.retry_of_job_id == job.id).with_for_update()
            )
            if successor is not None:
                return {
                    "document_id": doc.id,
                    "version_id": latest_ver.id,
                    "job_id": successor.id,
                    "status": successor.status,
                    "replayed": True,
                }

            if job.status != "FAILED" or not job.is_retriable or latest_ver.status != "FAILED":
                raise ConflictError(
                    "Tác vụ hiện tại không thể thử lại.",
                    code=DomainErrorCode.JOB_NOT_RETRIABLE,
                )

            # Verify original binary hash before queuing retry (§6.1.1)
            try:
                self._storage.read_final_bytes(
                    latest_ver.storage_key, expected_sha256=latest_ver.sha256
                )
            except ValueError as exc:
                raise ConflictError(
                    "Tệp gốc không khớp checksum.",
                    code=DomainErrorCode.STORAGE_HASH_MISMATCH,
                ) from exc

            now = _db_now(session)
            new_job_id = uuid4()
            latest_ver.status = "UPLOADED"
            new_job = IngestionJob(
                id=new_job_id,
                version_id=latest_ver.id,
                status="QUEUED",
                attempt=0,
                next_run_at=now,
                stage="queued",
                retry_of_job_id=job.id,
            )
            session.add(new_job)
            session.add(
                AuditEvent(
                    id=uuid4(),
                    actor_id=UUID(principal.user_id),
                    action="ingestion_job_retried",
                    target_type="ingestion_job",
                    target_id=new_job_id,
                    result="success",
                    request_id=request_id or uuid4(),
                    metadata_safe={"retry_of_job_id": str(job.id)},
                )
            )
            session.flush()
            return {
                "document_id": doc.id,
                "version_id": latest_ver.id,
                "job_id": new_job_id,
                "status": "QUEUED",
                "replayed": False,
            }
        except DBAPIError as exc:
            _handle_lock_timeout(exc)
            raise
