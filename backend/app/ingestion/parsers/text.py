"""Markdown and plain-text UTF-8 parsers with exact 1-based line ranges (§5.2)."""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from app.ingestion.models import (
    IngestionError,
    IngestionErrorCode,
    Locator,
    ParsedBlock,
    ParsedDocument,
)
from app.ingestion.parsers.base import ParseLimits

_MD_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")


class TextDocumentParser:
    """Parses UTF-8 Markdown (.md) and plain text (.txt) into line-range blocks."""

    parser_version: str = "text-1.0"

    def __init__(self, *, is_markdown: bool) -> None:
        self._is_markdown = is_markdown

    def parse(self, path: Path, limits: ParseLimits) -> ParsedDocument:
        raw_bytes = path.read_bytes()
        if b"\x00" in raw_bytes:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
                message="Tệp văn bản chứa byte NUL không hợp lệ.",
                status_code=415,
            )
        try:
            text = unicodedata.normalize("NFC", raw_bytes.decode("utf-8-sig"))
        except UnicodeDecodeError as exc:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE,
                message="Tệp văn bản không phải UTF-8 hợp lệ.",
                status_code=415,
            ) from exc

        if len(text.encode("utf-8")) > limits.max_extracted_text_bytes:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.PARSE_FAILED,
                message="Tổng dung lượng văn bản vượt giới hạn cho phép.",
                status_code=422,
            )

        lines = text.splitlines()
        blocks: list[ParsedBlock] = []
        current_section: str | None = None
        buf_lines: list[str] = []
        buf_start: int | None = None
        buf_end: int | None = None

        def _flush() -> None:
            nonlocal buf_lines, buf_start, buf_end
            if buf_lines and buf_start is not None and buf_end is not None:
                block_text = "\n".join(buf_lines).strip()
                if block_text:
                    blocks.append(
                        ParsedBlock(
                            text=block_text,
                            locator=Locator(
                                page=None,
                                section=current_section,
                                line_start=buf_start,
                                line_end=buf_end,
                            ),
                            heading=current_section,
                        )
                    )
            buf_lines = []
            buf_start = None
            buf_end = None

        for line_no, raw_line in enumerate(lines, start=1):
            stripped = raw_line.strip()
            if not stripped:
                _flush()
                continue

            if self._is_markdown:
                match = _MD_HEADING_RE.match(stripped)
                if match:
                    _flush()
                    current_section = match.group(2).strip()
                    blocks.append(
                        ParsedBlock(
                            text=current_section,
                            locator=Locator(
                                page=None,
                                section=current_section,
                                line_start=line_no,
                                line_end=line_no,
                            ),
                            heading=current_section,
                        )
                    )
                    continue

            if buf_start is None:
                buf_start = line_no
            buf_end = line_no
            buf_lines.append(raw_line.rstrip())

        _flush()

        if not blocks:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.PARSE_FAILED,
                message="Tệp văn bản rỗng không có nội dung.",
                status_code=422,
            )

        return ParsedDocument(
            blocks=blocks,
            warnings=[],
            parser_version=self.parser_version,
            page_count=None,
        )
