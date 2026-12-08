"""Typed domain models for document parsing, chunking, and ingestion manifests."""

from __future__ import annotations

from datetime import date
from enum import StrEnum
from uuid import UUID, uuid5

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.core.errors import DomainError, DomainErrorCode


class IngestionErrorCode(StrEnum):
    """Specific ingestion/parsing failure codes matching §5.2 & §6.1."""

    UNSUPPORTED_SCANNED_PDF = "UNSUPPORTED_SCANNED_PDF"
    INVALID_PDF = "INVALID_PDF"
    INVALID_DOCX = "INVALID_DOCX"
    PARSE_TIMEOUT = "PARSE_TIMEOUT"
    PARSE_FAILED = "PARSE_FAILED"
    UNSUPPORTED_MEDIA_TYPE = "UNSUPPORTED_MEDIA_TYPE"
    UPLOAD_TOO_LARGE = "UPLOAD_TOO_LARGE"


class IngestionError(DomainError):
    """Structured error raised during validation, parsing, or chunking."""

    def __init__(
        self,
        *,
        ingestion_code: IngestionErrorCode,
        message: str,
        status_code: int = 422,
        is_retriable: bool = False,
    ) -> None:
        domain_map = {
            IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE: DomainErrorCode.UNSUPPORTED_MEDIA_TYPE,
            IngestionErrorCode.UPLOAD_TOO_LARGE: DomainErrorCode.UPLOAD_TOO_LARGE,
        }
        super().__init__(
            code=domain_map.get(ingestion_code, DomainErrorCode.VALIDATION_ERROR),
            message=message,
            status_code=status_code,
            details={"ingestion_error_code": ingestion_code.value, "is_retriable": is_retriable},
        )
        self.ingestion_code = ingestion_code
        self.is_retriable = is_retriable


class Locator(BaseModel):
    """Stable citation locator matching CitationItem range invariants (§5.2, §10.1)."""

    model_config = ConfigDict(extra="forbid")

    page: int | None = Field(default=None, ge=1)
    section: str | None = None
    line_start: int | None = Field(default=None, ge=1)
    line_end: int | None = Field(default=None, ge=1)
    paragraph_start: int | None = Field(default=None, ge=1)
    paragraph_end: int | None = Field(default=None, ge=1)

    @model_validator(mode="after")
    def _validate_ranges(self) -> Locator:
        if (self.line_start is None) != (self.line_end is None):
            raise ValueError("line_start and line_end must both be set or both be null.")
        if (
            self.line_start is not None
            and self.line_end is not None
            and self.line_start > self.line_end
        ):
            raise ValueError("line_start must be <= line_end.")

        if (self.paragraph_start is None) != (self.paragraph_end is None):
            raise ValueError("paragraph_start and paragraph_end must both be set or both be null.")
        if (
            self.paragraph_start is not None
            and self.paragraph_end is not None
            and self.paragraph_start > self.paragraph_end
        ):
            raise ValueError("paragraph_start must be <= paragraph_end.")

        if self.page is None and self.line_start is None and self.paragraph_start is None:
            raise ValueError(
                "At least one locator anchor (page, line range, or paragraph range) is required."
            )
        return self


class ParsedBlock(BaseModel):
    """Atomic extracted text block paired with its stable locator."""

    model_config = ConfigDict(extra="forbid")

    text: str
    locator: Locator
    heading: str | None = None


class ParsedDocument(BaseModel):
    """Output of a document parser run."""

    model_config = ConfigDict(extra="forbid")

    blocks: list[ParsedBlock]
    warnings: list[str] = Field(default_factory=list)
    parser_version: str
    page_count: int | None = None


class ChunkRecord(BaseModel):
    """Deterministic, immutable chunk produced by the chunking pipeline."""

    model_config = ConfigDict(extra="forbid")

    chunk_id: UUID
    document_id: UUID
    version_id: UUID
    ordinal: int = Field(ge=0)
    text: str
    text_hash: str
    locator: Locator
    token_count: int = Field(ge=1)
    byte_length: int = Field(ge=1)
    parser_version: str
    chunker_version: str


class ManifestEntry(BaseModel):
    """Row schema for data/synthetic/generated/manifest.jsonl (§5.1)."""

    model_config = ConfigDict(extra="forbid")

    fixture_id: str
    document_id: UUID
    version_id: UUID
    path: str
    title: str
    language: str
    group_slugs: list[str] = Field(min_length=1)
    version: int = Field(ge=1)
    effective_from: date
    sha256: str
    source_type: str = "synthetic"
    license: str = "project-generated"
    fixture_kind: str = "standard"
    word_count: int = Field(ge=0)
    length_exception_reason: str | None = None


def derive_document_id(namespace: UUID, fixture_id: str) -> UUID:
    """Deterministic document UUID per §5.1."""
    return uuid5(namespace, fixture_id)


def derive_version_id(document_id: UUID, version: int) -> UUID:
    """Deterministic version UUID per §5.1."""
    return uuid5(document_id, f"version:{version}")


def derive_chunk_id(version_id: UUID, ordinal: int) -> UUID:
    """Deterministic chunk UUID per §5.1."""
    return uuid5(version_id, str(ordinal))
