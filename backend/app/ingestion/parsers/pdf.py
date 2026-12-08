"""PDF text extraction using pypdf (BSD-3-Clause; no PyMuPDF)."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import PdfReadError

from app.ingestion.models import (
    IngestionError,
    IngestionErrorCode,
    Locator,
    ParsedBlock,
    ParsedDocument,
)
from app.ingestion.parsers.base import ParseLimits

_HEADING_PATTERN = re.compile(
    r"^(?:(?:\d{1,2}(?:\.\d{1,2})+\.?\s+)|(?:\d{1,2}\.\s+)|(?:Điều\s+\d+[:.\s]+)|(?:Mục\s+\d+[:.\s]+)|(?:Section\s+\d+[:.\s]+))\S.{1,140}$"
)


def _detect_heading(line: str) -> str | None:
    stripped = line.strip()
    if not stripped or len(stripped) > 150:
        return None
    if _HEADING_PATTERN.match(stripped):
        return stripped
    return None


class PdfDocumentParser:
    """Extracts 1-based page blocks from text-based PDFs using pypdf."""

    parser_version: str = "pypdf-1.0"

    def parse(self, path: Path, limits: ParseLimits) -> ParsedDocument:
        try:
            reader = PdfReader(str(path))
        except (PdfReadError, OSError, ValueError) as exc:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.INVALID_PDF,
                message="Không thể đọc cấu trúc tệp PDF (tệp hỏng hoặc không hợp lệ).",
                status_code=422,
            ) from exc

        if reader.is_encrypted:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.INVALID_PDF,
                message="Không hỗ trợ tệp PDF có mật khẩu/mã hóa.",
                status_code=422,
            )

        page_count = len(reader.pages)
        if page_count == 0:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.INVALID_PDF,
                message="Tệp PDF không chứa trang nào.",
                status_code=422,
            )
        if page_count > limits.max_document_pages:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.PARSE_FAILED,
                message=f"Tệp PDF vượt quá giới hạn {limits.max_document_pages} trang.",
                status_code=422,
            )

        blocks: list[ParsedBlock] = []
        warnings: list[str] = []
        current_section: str | None = None
        total_bytes = 0

        for idx, page in enumerate(reader.pages, start=1):
            try:
                raw_text = page.extract_text() or ""
            except Exception as exc:
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.INVALID_PDF,
                    message=f"Lỗi trích xuất văn bản tại trang {idx}.",
                    status_code=422,
                ) from exc

            normalized = unicodedata.normalize("NFC", raw_text).strip()
            if not normalized:
                warnings.append(f"EMPTY_PAGE:{idx}")
                continue

            total_bytes += len(normalized.encode("utf-8"))
            if total_bytes > limits.max_extracted_text_bytes:
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.PARSE_FAILED,
                    message="Tổng dung lượng văn bản trích xuất vượt giới hạn cho phép.",
                    status_code=422,
                )

            # Split page text into section-aware sub-blocks while preserving exact 1-based page
            lines = normalized.splitlines()
            buffer: list[str] = []
            page_section = current_section

            for line in lines:
                detected = _detect_heading(line)
                if detected is not None:
                    if buffer:
                        block_text = "\n".join(buffer).strip()
                        if block_text:
                            blocks.append(
                                ParsedBlock(
                                    text=block_text,
                                    locator=Locator(page=idx, section=page_section),
                                    heading=page_section,
                                )
                            )
                        buffer = []
                    current_section = detected
                    page_section = detected
                    buffer.append(detected)
                else:
                    buffer.append(line)

            if buffer:
                block_text = "\n".join(buffer).strip()
                if block_text:
                    blocks.append(
                        ParsedBlock(
                            text=block_text,
                            locator=Locator(page=idx, section=page_section),
                            heading=page_section,
                        )
                    )

        if not blocks:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.UNSUPPORTED_SCANNED_PDF,
                message="Tệp PDF không có lớp văn bản (PDF scan không được hỗ trợ trong MVP).",
                status_code=422,
            )

        return ParsedDocument(
            blocks=blocks,
            warnings=warnings,
            parser_version=self.parser_version,
            page_count=page_count,
        )
