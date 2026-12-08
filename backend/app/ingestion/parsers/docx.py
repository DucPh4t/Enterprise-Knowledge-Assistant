"""DOCX XML-order parser implementing §5.2 logical block & table edge-case rules."""

from __future__ import annotations

import unicodedata
from pathlib import Path
from typing import Any

from docx import Document
from docx.opc.exceptions import PackageNotFoundError

from app.ingestion.models import (
    IngestionError,
    IngestionErrorCode,
    Locator,
    ParsedBlock,
    ParsedDocument,
)
from app.ingestion.parsers.base import ParseLimits

_W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _tag(local: str) -> str:
    return f"{{{_W_NS}}}{local}"


def _extract_paragraph_text(p_elem: Any) -> str:
    """Extract paragraph text keeping w:ins and excluding w:del and w:txbxContent."""
    parts: list[str] = []

    def _walk(node: Any) -> None:
        tag = node.tag
        if tag in {_tag("del"), _tag("delText"), _tag("txbxContent"), _tag("instrText")}:
            return
        if tag == _tag("t") and node.text:
            parts.append(node.text)
            return
        if tag == _tag("tab"):
            parts.append(" ")
            return
        if tag in {_tag("br"), _tag("cr")}:
            parts.append("\n")
            return
        for child in node:
            _walk(child)

    _walk(p_elem)
    return unicodedata.normalize("NFC", "".join(parts)).strip()


def _is_heading_paragraph(p_elem: Any) -> bool:
    ppr = p_elem.find(_tag("pPr"))
    if ppr is None:
        return False
    pstyle = ppr.find(_tag("pStyle"))
    if pstyle is None:
        return False
    val = str(pstyle.get(_tag("val"), "")).lower()
    return val.startswith("heading") or val == "title"


def _extract_cell_text(tc_elem: Any) -> str:
    """Extract cell text, flattening nested tables with ' / ' and respecting tracked changes."""
    segments: list[str] = []
    for child in tc_elem:
        if child.tag == _tag("p"):
            txt = _extract_paragraph_text(child)
            if txt:
                segments.append(txt)
        elif child.tag == _tag("tbl"):
            nested_rows = _extract_raw_table_rows(child)
            nested_flat = " / ".join(" | ".join(r) for r in nested_rows if any(r))
            if nested_flat:
                segments.append(nested_flat)
        elif child.tag == _tag("sdt"):
            sdt_content = child.find(_tag("sdtContent"))
            if sdt_content is not None:
                for sub in sdt_content:
                    if sub.tag == _tag("p"):
                        txt = _extract_paragraph_text(sub)
                        if txt:
                            segments.append(txt)
    return " ".join(segments).strip()


def _is_vmerge_continuation(tc_elem: Any) -> bool:
    tcpr = tc_elem.find(_tag("tcPr"))
    if tcpr is None:
        return False
    vmerge = tcpr.find(_tag("vMerge"))
    if vmerge is None:
        return False
    val = vmerge.get(_tag("val"))
    return val is None or str(val).lower() == "continue"


def _extract_raw_table_rows(tbl_elem: Any) -> list[list[str]]:
    rows: list[list[str]] = []
    for child in tbl_elem:
        if child.tag != _tag("tr"):
            continue
        row_cells: list[str] = []
        for cell in child:
            if cell.tag != _tag("tc"):
                continue
            if _is_vmerge_continuation(cell):
                row_cells.append("")
            else:
                row_cells.append(_extract_cell_text(cell))
        if any(c.strip() for c in row_cells):
            rows.append(row_cells)
    return rows


def _serialize_table_rows(tbl_elem: Any) -> list[str]:
    """Serialize each non-empty table row into one labeled block string."""
    raw_rows = _extract_raw_table_rows(tbl_elem)
    if not raw_rows:
        return []

    first_row = raw_rows[0]
    has_header = (
        len(raw_rows) >= 2
        and all(cell.strip() for cell in first_row)
        and len({cell.strip().lower() for cell in first_row}) == len(first_row)
    )

    if has_header:
        headers = [cell.strip() for cell in first_row]
        data_rows = raw_rows[1:]
    else:
        max_cols = max(len(r) for r in raw_rows)
        headers = [f"Col{i}" for i in range(1, max_cols + 1)]
        data_rows = raw_rows

    serialized: list[str] = []
    for row in data_rows:
        pairs: list[str] = []
        for idx, value in enumerate(row):
            label = headers[idx] if idx < len(headers) else f"Col{idx + 1}"
            cleaned_val = value.strip()
            if cleaned_val:
                pairs.append(f"{label}: {cleaned_val}")
        if pairs:
            serialized.append(" | ".join(pairs))
    return serialized


def _detect_ignored_parts(doc: Any) -> bool:
    for section in doc.sections:
        for part in (section.header, section.footer):
            if part is not None and any(p.text.strip() for p in part.paragraphs):
                return True
    body = doc.element.body
    if body.findall(f".//{_tag('txbxContent')}"):
        return True
    for rel in doc.part.rels.values():
        reltype = str(rel.reltype).lower()
        if "footnotes" in reltype or "endnotes" in reltype:
            return True
    return False


class DocxDocumentParser:
    """XML-order DOCX parser with deterministic 1-based logical paragraph indexing."""

    parser_version: str = "python-docx-1.0"

    def parse(self, path: Path, limits: ParseLimits) -> ParsedDocument:
        try:
            doc = Document(str(path))
        except (PackageNotFoundError, OSError, ValueError, KeyError) as exc:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.INVALID_DOCX,
                message="Không thể đọc cấu trúc tệp DOCX (tệp hỏng hoặc không hợp lệ).",
                status_code=422,
            ) from exc

        blocks: list[ParsedBlock] = []
        warnings: list[str] = []
        if _detect_ignored_parts(doc):
            warnings.append("DOCX_IGNORED_PARTS")

        current_section: str | None = None
        para_idx = 0
        total_bytes = 0

        def _append_block(text: str, heading: str | None) -> None:
            nonlocal para_idx, total_bytes
            cleaned = text.strip()
            if not cleaned:
                return
            total_bytes += len(cleaned.encode("utf-8"))
            if total_bytes > limits.max_extracted_text_bytes:
                raise IngestionError(
                    ingestion_code=IngestionErrorCode.PARSE_FAILED,
                    message="Tổng dung lượng văn bản trích xuất từ DOCX vượt giới hạn cho phép.",
                    status_code=422,
                )
            para_idx += 1
            blocks.append(
                ParsedBlock(
                    text=cleaned,
                    locator=Locator(
                        page=None,
                        section=heading,
                        paragraph_start=para_idx,
                        paragraph_end=para_idx,
                    ),
                    heading=heading,
                )
            )

        def _process_element(elem: Any) -> None:
            nonlocal current_section
            tag = elem.tag
            if tag == _tag("p"):
                txt = _extract_paragraph_text(elem)
                if not txt:
                    return
                if _is_heading_paragraph(elem):
                    current_section = txt
                _append_block(txt, current_section)
            elif tag == _tag("tbl"):
                for row_text in _serialize_table_rows(elem):
                    _append_block(row_text, current_section)
            elif tag == _tag("sdt"):
                sdt_content = elem.find(_tag("sdtContent"))
                if sdt_content is not None:
                    for sub in sdt_content:
                        _process_element(sub)

        for child in doc.element.body:
            _process_element(child)

        if not blocks:
            raise IngestionError(
                ingestion_code=IngestionErrorCode.INVALID_DOCX,
                message="Tệp DOCX không chứa văn bản trích xuất được.",
                status_code=422,
            )

        return ParsedDocument(
            blocks=blocks,
            warnings=warnings,
            parser_version=self.parser_version,
            page_count=None,
        )
