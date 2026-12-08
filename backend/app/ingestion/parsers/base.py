"""Base parser protocol and limits configuration."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from app.ingestion.models import ParsedDocument


@dataclass(frozen=True)
class ParseLimits:
    """Resource and content bounds enforced by all parsers (§3, §5.2)."""

    max_upload_bytes: int = 20_971_520
    max_document_pages: int = 200
    max_docx_uncompressed_bytes: int = 104_857_600
    max_docx_zip_entries: int = 2000
    max_extracted_text_bytes: int = 10_485_760


class DocumentParser(Protocol):
    """Protocol implemented by every format-specific document parser."""

    parser_version: str

    def parse(self, path: Path, limits: ParseLimits) -> ParsedDocument: ...
