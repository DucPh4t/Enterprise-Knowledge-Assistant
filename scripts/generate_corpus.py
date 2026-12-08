#!/usr/bin/env python3
"""Deterministic synthetic corpus compiler (§5.1): sources -> PDF/DOCX/MD/TXT + manifest."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import unicodedata
import zipfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import UUID, uuid5

import yaml
from docx import Document
from PIL import Image, ImageDraw
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image as RLImage
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = REPO_ROOT / "data" / "synthetic" / "sources"
GENERATED_DIR = REPO_ROOT / "data" / "synthetic" / "generated"
CANARIES_SOURCE_DIR = REPO_ROOT / "data" / "fixtures" / "canaries"
CANARIES_GENERATED_DIR = REPO_ROOT / "data" / "fixtures" / "canaries_generated"
NEGATIVE_DIR = REPO_ROOT / "data" / "fixtures" / "negative"
FONTS_DIR = REPO_ROOT / "scripts" / "assets" / "fonts"
CORPUS_LOCK_PATH = REPO_ROOT / "data" / "synthetic" / "corpus.lock.json"

# Fixed deterministic UUID namespace for EKA synthetic corpus (§5.1)
CORPUS_NAMESPACE = UUID("7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01")
FIXED_DATETIME = datetime(2026, 1, 1, 0, 0, 0, tzinfo=UTC)
FIXED_ZIP_TIME = (2026, 1, 1, 0, 0, 0)

VIETNAMESE_SENTINEL = (
    "ă â ê ô ơ ư đ Ă Â Ê Ô Ơ Ư Đ — "
    "Chính sách nghỉ phép năm, điều kiện hưởng phụ cấp công tác, "
    "quy trình xử lý sự cố kỹ thuật và bảo mật thông tin nội bộ tại EKA Tech."
)

_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
_TABLE_SEP_RE = re.compile(r"^\|\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?$")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _parse_canonical_md(path: Path) -> tuple[dict[str, Any], str]:
    raw = unicodedata.normalize("NFC", path.read_text(encoding="utf-8"))
    match = _FRONTMATTER_RE.match(raw)
    if not match:
        raise ValueError(f"Missing YAML frontmatter in {path}")
    meta = yaml.safe_load(match.group(1))
    if not isinstance(meta, dict):
        raise ValueError(f"Invalid YAML frontmatter in {path}")
    body = unicodedata.normalize("NFC", match.group(2)).strip()
    return meta, body


def _count_substantive_words(body: str) -> int:
    # Whitespace-delimited NFC proxy excluding pure table separator lines
    lines = [
        line for line in body.splitlines() if line.strip() and not _TABLE_SEP_RE.match(line.strip())
    ]
    return len(" ".join(lines).split())


def _register_vietnamese_fonts() -> tuple[str, str, dict[str, Any]]:
    prov_path = FONTS_DIR / "font_provenance.json"
    if not prov_path.is_file():
        raise FileNotFoundError(f"Missing font provenance file: {prov_path}")
    prov: dict[str, Any] = json.loads(prov_path.read_text(encoding="utf-8"))
    reg_path = REPO_ROOT / prov["files"]["regular"]["path"]
    bold_path = REPO_ROOT / prov["files"]["bold"]["path"]
    if not reg_path.is_file() or not bold_path.is_file():
        raise FileNotFoundError("Missing bundled Noto Sans TTF font files.")
    if _sha256_file(reg_path) != prov["files"]["regular"]["sha256"]:
        raise ValueError("NotoSans-Regular.ttf SHA256 mismatch.")
    if _sha256_file(bold_path) != prov["files"]["bold"]["sha256"]:
        raise ValueError("NotoSans-Bold.ttf SHA256 mismatch.")

    if "EkaNotoSans" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("EkaNotoSans", str(reg_path)))
    if "EkaNotoSans-Bold" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("EkaNotoSans-Bold", str(bold_path)))
    return "EkaNotoSans", "EkaNotoSans-Bold", prov


def _escape_rl(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _parse_markdown_blocks(body: str) -> list[tuple[str, Any]]:
    """Split Markdown body into ('heading', (level, text)) | ('para', text) | ('table', rows)."""
    blocks: list[tuple[str, Any]] = []
    lines = body.splitlines()
    idx = 0
    para_buf: list[str] = []

    def _flush_para() -> None:
        nonlocal para_buf
        if para_buf:
            text = " ".join(part.strip() for part in para_buf if part.strip())
            if text:
                blocks.append(("para", text))
            para_buf = []

    while idx < len(lines):
        line = lines[idx].strip()
        if not line:
            _flush_para()
            idx += 1
            continue

        h_match = _HEADING_RE.match(line)
        if h_match:
            _flush_para()
            blocks.append(("heading", (len(h_match.group(1)), h_match.group(2).strip())))
            idx += 1
            continue

        if (
            line.startswith("|")
            and idx + 1 < len(lines)
            and _TABLE_SEP_RE.match(lines[idx + 1].strip())
        ):
            _flush_para()
            table_rows: list[list[str]] = []
            while idx < len(lines) and lines[idx].strip().startswith("|"):
                row_str = lines[idx].strip()
                if not _TABLE_SEP_RE.match(row_str):
                    cells = [c.strip() for c in row_str.strip("|").split("|")]
                    table_rows.append(cells)
                idx += 1
            if table_rows:
                blocks.append(("table", table_rows))
            continue

        para_buf.append(line)
        idx += 1

    _flush_para()
    return blocks


def _render_pdf(
    output_path: Path, title: str, body: str, regular_font: str, bold_font: str
) -> None:
    """Render deterministic UTF-8 Vietnamese PDF with embedded TTF and invariant=1."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "EkaTitle",
        parent=styles["Title"],
        fontName=bold_font,
        fontSize=15,
        leading=20,
        spaceAfter=10,
    )
    h2_style = ParagraphStyle(
        "EkaH2",
        parent=styles["Heading2"],
        fontName=bold_font,
        fontSize=12,
        leading=16,
        spaceBefore=10,
        spaceAfter=4,
    )
    h3_style = ParagraphStyle(
        "EkaH3",
        parent=styles["Heading3"],
        fontName=bold_font,
        fontSize=10.5,
        leading=14,
        spaceBefore=6,
        spaceAfter=3,
    )
    body_style = ParagraphStyle(
        "EkaBody",
        parent=styles["Normal"],
        fontName=regular_font,
        fontSize=9.5,
        leading=13.5,
        spaceAfter=5,
    )
    cell_style = ParagraphStyle(
        "EkaCell",
        parent=body_style,
        fontSize=8.5,
        leading=11.5,
        spaceAfter=0,
    )
    cell_header_style = ParagraphStyle(
        "EkaCellHeader",
        parent=cell_style,
        fontName=bold_font,
    )

    story: list[Any] = [Paragraph(_escape_rl(title), title_style), Spacer(1, 3 * mm)]

    for kind, content in _parse_markdown_blocks(body):
        if kind == "heading":
            level, h_text = content
            style = h2_style if level <= 2 else h3_style
            story.append(Paragraph(_escape_rl(h_text), style))
        elif kind == "para":
            story.append(Paragraph(_escape_rl(content), body_style))
        elif kind == "table":
            rows: list[list[str]] = content
            rl_rows = []
            for r_idx, row in enumerate(rows):
                st = cell_header_style if r_idx == 0 else cell_style
                rl_rows.append([Paragraph(_escape_rl(c), st) for c in row])
            tbl = Table(rl_rows, repeatRows=1)
            tbl.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8EEF5")),
                        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9AA5B1")),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 4),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                        ("TOPPADDING", (0, 0), (-1, -1), 3),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                    ]
                )
            )
            story.append(tbl)
            story.append(Spacer(1, 3 * mm))

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=title,
        author="EKA Tech Synthetic Corpus Generator",
        invariant=1,
    )
    doc.build(story)
    # Normalize any residual creation/mod date trailer bytes for strict byte-determinism
    pdf_bytes = re.sub(
        rb"D:\d{14}[+\-Z][0-9']*",
        b"D:20260101000000+00'00'",
        buf.getvalue(),
    )
    output_path.write_bytes(pdf_bytes)


def _render_docx(output_path: Path, title: str, body: str) -> None:
    """Render deterministic DOCX with real headings/tables and fixed ZIP timestamps."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    doc.core_properties.author = "EKA Tech Synthetic Corpus Generator"
    doc.core_properties.title = title
    doc.core_properties.created = FIXED_DATETIME.replace(tzinfo=None)
    doc.core_properties.modified = FIXED_DATETIME.replace(tzinfo=None)
    doc.core_properties.last_modified_by = "EKA"

    doc.add_heading(title, level=1)
    for kind, content in _parse_markdown_blocks(body):
        if kind == "heading":
            level, h_text = content
            doc.add_heading(h_text, level=min(max(level, 1), 4))
        elif kind == "para":
            doc.add_paragraph(content)
        elif kind == "table":
            rows: list[list[str]] = content
            col_count = max(len(r) for r in rows)
            table = doc.add_table(rows=len(rows), cols=col_count)
            for r_idx, row in enumerate(rows):
                for c_idx, cell_val in enumerate(row):
                    table.cell(r_idx, c_idx).text = cell_val

    raw_buf = io.BytesIO()
    doc.save(raw_buf)

    # Repack ZIP deterministically with fixed timestamps & sorted entries
    det_buf = io.BytesIO()
    with (
        zipfile.ZipFile(io.BytesIO(raw_buf.getvalue()), "r") as zin,
        zipfile.ZipFile(det_buf, "w", compression=zipfile.ZIP_DEFLATED) as zout,
    ):
        for name in sorted(zin.namelist()):
            info = zipfile.ZipInfo(filename=name, date_time=FIXED_ZIP_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            zout.writestr(info, zin.read(name))
    output_path.write_bytes(det_buf.getvalue())


def _render_md(output_path: Path, title: str, body: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    content = unicodedata.normalize("NFC", f"# {title}\n\n{body}\n")
    output_path.write_text(content, encoding="utf-8")


def _render_txt(output_path: Path, title: str, body: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    plain_lines: list[str] = [title, "=" * min(len(title), 60), ""]
    for kind, content in _parse_markdown_blocks(body):
        if kind == "heading":
            _, h_text = content
            plain_lines.extend(["", h_text, "-" * min(len(h_text), 40)])
        elif kind == "para":
            plain_lines.append(content)
            plain_lines.append("")
        elif kind == "table":
            rows: list[list[str]] = content
            headers = rows[0]
            for row in rows[1:]:
                labeled = " | ".join(
                    f"{headers[i] if i < len(headers) else f'Col{i + 1}'}: {val}"
                    for i, val in enumerate(row)
                )
                plain_lines.append(labeled)
            plain_lines.append("")
    content = unicodedata.normalize("NFC", "\n".join(plain_lines).strip() + "\n")
    output_path.write_text(content, encoding="utf-8")


def _render_fixture(
    meta: dict[str, Any],
    body: str,
    out_root: Path,
    regular_font: str,
    bold_font: str,
) -> Path:
    fmt = str(meta["target_format"]).lower()
    fixture_id = str(meta["fixture_id"])
    version = int(meta["version"])
    group_dir = str(meta["group_slugs"][0])
    filename = f"{fixture_id}_v{version}.{fmt}"
    out_path = out_root / group_dir / filename
    title = str(meta["title"])

    if fmt == "pdf":
        _render_pdf(out_path, title, body, regular_font, bold_font)
    elif fmt == "docx":
        _render_docx(out_path, title, body)
    elif fmt == "md":
        _render_md(out_path, title, body)
    elif fmt == "txt":
        _render_txt(out_path, title, body)
    else:
        raise ValueError(f"Unsupported target_format '{fmt}' in {fixture_id}")
    return out_path


def _generate_negative_fixtures(regular_font: str, bold_font: str) -> list[dict[str, Any]]:
    """Create 8 deterministic negative/parser fixtures outside the benchmark collection."""
    NEGATIVE_DIR.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []

    # 1. Scanned image-only PDF (no text layer -> UNSUPPORTED_SCANNED_PDF)
    img = Image.new("RGB", (600, 200), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    draw.rectangle([20, 20, 580, 180], outline=(40, 40, 40), width=3)
    draw.line([40, 60, 540, 60], fill=(80, 80, 80), width=2)
    draw.line([40, 100, 480, 100], fill=(80, 80, 80), width=2)
    img_buf = io.BytesIO()
    img.save(img_buf, format="PNG")
    img_buf.seek(0)
    scanned_pdf = NEGATIVE_DIR / "scanned_empty.pdf"
    pdf_buf = io.BytesIO()
    doc = SimpleDocTemplate(pdf_buf, pagesize=A4, invariant=1)
    doc.build([RLImage(img_buf, width=150 * mm, height=50 * mm)])
    scanned_bytes = re.sub(
        rb"D:\d{14}[+\-Z][0-9']*",
        b"D:20260101000000+00'00'",
        pdf_buf.getvalue(),
    )
    scanned_pdf.write_bytes(scanned_bytes)
    records.append({"name": scanned_pdf.name, "expected_error": "UNSUPPORTED_SCANNED_PDF"})

    # 2. Corrupt truncated PDF -> INVALID_PDF
    corrupt_pdf = NEGATIVE_DIR / "corrupt_truncated.pdf"
    corrupt_pdf.write_bytes(b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog ")
    records.append({"name": corrupt_pdf.name, "expected_error": "INVALID_PDF"})

    # 3. Text file disguised as PDF -> UNSUPPORTED_MEDIA_TYPE (415)
    fake_pdf = NEGATIVE_DIR / "fake_pdf_from_txt.pdf"
    fake_pdf.write_text("This is plain text disguised as a PDF file.\n", encoding="utf-8")
    records.append({"name": fake_pdf.name, "expected_error": "UNSUPPORTED_MEDIA_TYPE"})

    # 4. Fake DOCX ZIP missing Office structure -> UNSUPPORTED_MEDIA_TYPE (415)
    fake_docx = NEGATIVE_DIR / "fake_docx_zip.docx"
    zbuf = io.BytesIO()
    with zipfile.ZipFile(zbuf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        info = zipfile.ZipInfo("hello.txt", date_time=FIXED_ZIP_TIME)
        zf.writestr(info, b"not an office document")
    fake_docx.write_bytes(zbuf.getvalue())
    records.append({"name": fake_docx.name, "expected_error": "UNSUPPORTED_MEDIA_TYPE"})

    # 5. Corrupt DOCX -> INVALID_DOCX
    corrupt_docx = NEGATIVE_DIR / "corrupt_docx.docx"
    corrupt_docx.write_bytes(b"PK\x03\x04corrupted_zip_payload_bytes")
    records.append({"name": corrupt_docx.name, "expected_error": "INVALID_DOCX"})

    # 6. Invalid UTF-8 + NUL byte TXT -> UNSUPPORTED_MEDIA_TYPE (415)
    bad_txt = NEGATIVE_DIR / "non_utf8_text.txt"
    bad_txt.write_bytes(b"valid prefix \x00 \xff\xfe invalid utf8")
    records.append({"name": bad_txt.name, "expected_error": "UNSUPPORTED_MEDIA_TYPE"})

    # 7. High-compression DOCX exceeding MAX_DOCX_UNCOMPRESSED_BYTES (anti-zip-bomb SEC22)
    bomb_docx = NEGATIVE_DIR / "oversize_zip_bomb.docx"
    bbuf = io.BytesIO()
    with zipfile.ZipFile(bbuf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        ct_info = zipfile.ZipInfo("[Content_Types].xml", date_time=FIXED_ZIP_TIME)
        ct_info.compress_type = zipfile.ZIP_DEFLATED
        zf.writestr(ct_info, b"<Types>wordprocessingml</Types>")
        doc_info = zipfile.ZipInfo("word/document.xml", date_time=FIXED_ZIP_TIME)
        doc_info.compress_type = zipfile.ZIP_DEFLATED
        # 110 MiB of repeated ASCII compresses to ~110 KiB on disk
        zf.writestr(doc_info, b"A" * (110 * 1024 * 1024))
    bomb_docx.write_bytes(bbuf.getvalue())
    records.append({"name": bomb_docx.name, "expected_error": "PARSE_FAILED"})

    # 8. Dedicated Vietnamese accent sentinel PDF (parser fixture, NOT in benchmark collection)
    sentinel_pdf = NEGATIVE_DIR / "vietnamese_accent_sentinel.pdf"
    sentinel_body = (
        "## 1. Kiểm tra phông chữ tiếng Việt Unicode\n\n"
        f"{VIETNAMESE_SENTINEL}\n\n"
        "Các thanh điệu đầy đủ: ma má mà mả mã mạ, ba bá bà bả bã bạ, "
        "đường đi đúng đắn, người lao động được hưởng quyền lợi đầy đủ theo quy định.\n"
    )
    _render_pdf(
        sentinel_pdf,
        "Kiểm tra dấu tiếng Việt EKA Sentinel",
        sentinel_body,
        regular_font,
        bold_font,
    )
    records.append({"name": sentinel_pdf.name, "expected_error": None})

    for rec in records:
        rec["sha256"] = _sha256_file(NEGATIVE_DIR / rec["name"])

    (NEGATIVE_DIR / "negative_manifest.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return records


def _compute_corpus_freeze_hash(files: list[Path]) -> str:
    hasher = hashlib.sha256()
    for path in sorted(files, key=lambda p: p.relative_to(REPO_ROOT).as_posix()):
        rel = path.relative_to(REPO_ROOT).as_posix()
        digest = _sha256_file(path)
        hasher.update(f"{rel}:{digest}\n".encode())
    return hasher.hexdigest()


def generate_all(*, seed: int = 42) -> dict[str, Any]:
    regular_font, bold_font, font_prov = _register_vietnamese_fonts()

    source_files = sorted(SOURCES_DIR.rglob("*.md"))
    if not source_files:
        raise RuntimeError(f"No canonical source files found in {SOURCES_DIR}")

    manifest_rows: list[dict[str, Any]] = []
    generated_files: list[Path] = []

    for src in source_files:
        meta, body = _parse_canonical_md(src)
        fixture_id = str(meta["fixture_id"])
        version = int(meta["version"])
        fixture_kind = str(meta.get("fixture_kind", "standard"))
        word_count = _count_substantive_words(body)
        if fixture_kind == "standard" and not (1000 <= word_count <= 2500):
            raise ValueError(
                f"Standard doc {src.name} has {word_count} words (required: 1000..2500)."
            )

        out_path = _render_fixture(meta, body, GENERATED_DIR, regular_font, bold_font)
        generated_files.append(out_path)

        doc_id = uuid5(CORPUS_NAMESPACE, fixture_id)
        ver_id = uuid5(doc_id, f"version:{version}")
        manifest_rows.append(
            {
                "fixture_id": fixture_id,
                "document_id": str(doc_id),
                "version_id": str(ver_id),
                "path": out_path.relative_to(GENERATED_DIR).as_posix(),
                "title": str(meta["title"]),
                "language": str(meta["language"]),
                "group_slugs": list(meta["group_slugs"]),
                "version": version,
                "effective_from": str(meta["effective_from"]),
                "sha256": _sha256_file(out_path),
                "source_type": "synthetic",
                "license": "project-generated",
                "fixture_kind": fixture_kind,
                "word_count": word_count,
                "length_exception_reason": meta.get("length_exception_reason"),
            }
        )

    manifest_rows.sort(key=lambda r: (r["fixture_id"], r["version"]))
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    manifest_path = GENERATED_DIR / "manifest.jsonl"
    with manifest_path.open("w", encoding="utf-8") as fh:
        for row in manifest_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    # Render separated canary fixtures (never included in benchmark manifest.jsonl)
    canary_rows: list[dict[str, Any]] = []
    if CANARIES_SOURCE_DIR.is_dir():
        for src in sorted(CANARIES_SOURCE_DIR.glob("*.md")):
            meta, body = _parse_canonical_md(src)
            out_path = _render_fixture(meta, body, CANARIES_GENERATED_DIR, regular_font, bold_font)
            doc_id = uuid5(CORPUS_NAMESPACE, str(meta["fixture_id"]))
            ver_id = uuid5(doc_id, f"version:{int(meta['version'])}")
            canary_rows.append(
                {
                    "fixture_id": str(meta["fixture_id"]),
                    "document_id": str(doc_id),
                    "version_id": str(ver_id),
                    "path": out_path.relative_to(CANARIES_GENERATED_DIR).as_posix(),
                    "title": str(meta["title"]),
                    "language": str(meta["language"]),
                    "group_slugs": list(meta["group_slugs"]),
                    "version": int(meta["version"]),
                    "effective_from": str(meta["effective_from"]),
                    "sha256": _sha256_file(out_path),
                    "fixture_kind": "canary",
                    "word_count": _count_substantive_words(body),
                    "length_exception_reason": meta.get("length_exception_reason"),
                }
            )
        CANARIES_GENERATED_DIR.mkdir(parents=True, exist_ok=True)
        with (CANARIES_GENERATED_DIR / "canary_manifest.jsonl").open("w", encoding="utf-8") as fh:
            for row in canary_rows:
                fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    negative_records = _generate_negative_fixtures(regular_font, bold_font)

    # Merge department fact fragments if present
    fact_files = sorted((REPO_ROOT / "data" / "synthetic").glob("facts_*.jsonl"))
    fact_registry_path = REPO_ROOT / "data" / "synthetic" / "fact_registry.jsonl"
    if fact_files:
        merged_facts: list[str] = []
        for ff in fact_files:
            for line in ff.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    merged_facts.append(line.strip())
        fact_registry_path.write_text("\n".join(merged_facts) + "\n", encoding="utf-8")

    hash_inputs = [*source_files, manifest_path, *generated_files]
    if fact_registry_path.is_file():
        hash_inputs.append(fact_registry_path)

    corpus_lock: dict[str, Any] = {
        "schema_version": "1.0",
        "seed": seed,
        "evaluation_as_of": "2026-01-01",
        "uuid_namespace": str(CORPUS_NAMESPACE),
        "corpus_freeze_hash": _compute_corpus_freeze_hash(hash_inputs),
        "manifest_sha256": _sha256_file(manifest_path),
        "logical_standard_docs": len({r["fixture_id"] for r in manifest_rows}),
        "total_version_files": len(manifest_rows),
        "canary_count": len(canary_rows),
        "negative_fixture_count": len(negative_records),
        "font_provenance": font_prov,
    }
    CORPUS_LOCK_PATH.write_text(
        json.dumps(corpus_lock, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return corpus_lock


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile EKA canonical corpus deterministically")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    summary = generate_all(seed=args.seed)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
