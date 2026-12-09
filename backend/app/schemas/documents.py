"""Pydantic schemas for Document and Ingestion Job HTTP API (§10)."""

from __future__ import annotations

from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DocumentUploadMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(..., min_length=1, max_length=200)
    group_ids: list[UUID] = Field(..., min_length=1)
    effective_from: date | None = None


class VersionUploadMetadata(BaseModel):
    model_config = ConfigDict(extra="forbid")

    effective_from: date | None = None


class DocumentPatchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(..., min_length=1, max_length=200)


class DocumentAcceptResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    document_id: UUID
    version_id: UUID
    job_id: UUID
    status: str


class DocumentVersionSummary(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    version_number: int
    status: str
    original_filename: str
    mime: str
    size_bytes: int
    effective_from: date
    created_at: datetime


class DocumentResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    title: str
    status: str
    owner_id: UUID
    active_version_id: UUID | None
    group_ids: list[UUID]
    created_at: datetime
    latest_version: DocumentVersionSummary | None = None
    latest_version_id: UUID | None = None
    latest_version_status: str | None = None
    latest_job_id: UUID | None = None
    can_retry: bool = False


class DocumentListResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[DocumentResponse]
    total: int
    next_cursor: str | None = None


class JobStatusResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    version_id: UUID
    document_id: UUID
    status: str
    attempt: int
    max_attempts: int
    is_retriable: bool
    error_code: str | None = None
    error_detail_safe: str | None = None
    created_at: datetime
    started_at: datetime | None = None
    finished_at: datetime | None = None


class JobRetryResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    job_id: UUID
    version_id: UUID
    status: str
