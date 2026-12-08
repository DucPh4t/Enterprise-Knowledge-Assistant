"""Unit & security tests for Phase 1 ingestion: parsers, subprocess, chunker, SEC22/SEC37."""

from __future__ import annotations

import io
import unicodedata
import zipfile
from datetime import date
from pathlib import Path
from uuid import UUID

import pytest
from docx import Document
from docx.oxml import OxmlElement
from PIL import Image
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image as RLImage
from reportlab.platypus import Paragraph, SimpleDocTemplate

from app.ingestion.chunker import ChunkConfig, WhitespaceTokenizer, chunk_document
from app.ingestion.models import (
    IngestionError,
    IngestionErrorCode,
    Locator,
    ManifestEntry,
    ParsedBlock,
    ParsedDocument,
    derive_chunk_id,
    derive_document_id,
    derive_version_id,
)
from app.ingestion.parsers.base import ParseLimits
from app.ingestion.pipeline import (
    ingest_single_file,
    select_active_versions,
    validate_manifest_consistency,
)
from app.ingestion.subprocess_runner import parse_file_direct, parse_file_isolated
from app.ingestion.validation import validate_file_for_ingestion
from app.providers.embedding import FakeEmbeddingProvider

TEST_NS = UUID("7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01")


def test_deterministic_ids_match_spec() -> None:
    doc_id = derive_document_id(TEST_NS, "HR-LEAVE-007")
    ver_id = derive_version_id(doc_id, 2)
    chunk_0 = derive_chunk_id(ver_id, 0)
    chunk_1 = derive_chunk_id(ver_id, 1)

    assert doc_id == derive_document_id(TEST_NS, "HR-LEAVE-007")
    assert ver_id == derive_version_id(doc_id, 2)
    assert chunk_0 != chunk_1


def test_docx_xml_order_tables_tracked_changes_and_ignored_parts(tmp_path: Path) -> None:
    docx_path = tmp_path / "sample.docx"
    doc = Document()
    doc.sections[0].header.paragraphs[0].text = "Confidential Header"

    doc.add_heading("1. Chính sách nghỉ phép", level=1)
    p = doc.add_paragraph("Nhân viên được nghỉ ")
    # Add tracked insertion (kept) and tracked deletion (excluded)
    ins = OxmlElement("w:ins")
    ins_r = OxmlElement("w:r")
    ins_t = OxmlElement("w:t")
    ins_t.text = "12 ngày/năm"
    ins_r.append(ins_t)
    ins.append(ins_r)
    p._p.append(ins)

    dele = OxmlElement("w:del")
    del_r = OxmlElement("w:r")
    del_t = OxmlElement("w:delText")
    del_t.text = "10 ngày/năm"
    del_r.append(del_t)
    dele.append(del_r)
    p._p.append(dele)

    # Table interleaved between paragraphs
    tbl = doc.add_table(rows=2, cols=2)
    tbl.cell(0, 0).text = "Loại phép"
    tbl.cell(0, 1).text = "Số ngày"
    tbl.cell(1, 0).text = "Phép năm"
    tbl.cell(1, 1).text = "12"

    doc.add_paragraph("Áp dụng cho mã HR-LEAVE-007.")
    doc.save(str(docx_path))

    parsed = parse_file_direct(docx_path)
    assert "DOCX_IGNORED_PARTS" in parsed.warnings
    assert len(parsed.blocks) == 4
    assert all(b.locator.page is None for b in parsed.blocks)
    assert [b.locator.paragraph_start for b in parsed.blocks] == [1, 2, 3, 4]
    assert "12 ngày/năm" in parsed.blocks[1].text
    assert "10 ngày/năm" not in parsed.blocks[1].text
    assert parsed.blocks[2].text == "Loại phép: Phép năm | Số ngày: 12"
    assert parsed.blocks[2].locator.section == "1. Chính sách nghỉ phép"
    assert "HR-LEAVE-007" in parsed.blocks[3].text


def test_markdown_and_txt_line_range_locators(tmp_path: Path) -> None:
    md_path = tmp_path / "runbook.md"
    md_path.write_text(
        "# Deployment Guide\n\nFirst paragraph line.\nSecond line.\n\n"
        "## Rollback\n\nRollback steps.\n",
        encoding="utf-8",
    )
    parsed_md = parse_file_direct(md_path)
    assert parsed_md.blocks[0].locator.line_start == 1
    assert parsed_md.blocks[1].locator.line_start == 3
    assert parsed_md.blocks[1].locator.line_end == 4
    assert parsed_md.blocks[1].locator.section == "Deployment Guide"
    assert parsed_md.blocks[3].locator.section == "Rollback"
    assert parsed_md.blocks[3].locator.line_start == 8

    txt_path = tmp_path / "faq.txt"
    txt_path.write_text("Line one\nLine two\n\nLine four\n", encoding="utf-8")
    parsed_txt = parse_file_direct(txt_path)
    assert len(parsed_txt.blocks) == 2
    assert parsed_txt.blocks[0].locator.line_start == 1
    assert parsed_txt.blocks[0].locator.line_end == 2
    assert parsed_txt.blocks[1].locator.line_start == 4
    assert parsed_txt.blocks[1].locator.line_end == 4


def test_sec22_and_sec37_validation_rejects_malicious_inputs(tmp_path: Path) -> None:
    # 1. Path traversal filename
    valid_txt = tmp_path / "ok.txt"
    valid_txt.write_text("hello", encoding="utf-8")
    with pytest.raises(IngestionError) as exc_trav:
        validate_file_for_ingestion(valid_txt, original_filename="../evil.txt")
    assert exc_trav.value.status_code == 415

    # 2. Fake PDF (plain text with .pdf extension)
    fake_pdf = tmp_path / "fake.pdf"
    fake_pdf.write_text("not a pdf", encoding="utf-8")
    with pytest.raises(IngestionError) as exc_pdf:
        validate_file_for_ingestion(fake_pdf)
    assert exc_pdf.value.status_code == 415
    assert exc_pdf.value.ingestion_code == IngestionErrorCode.UNSUPPORTED_MEDIA_TYPE

    # 3. Fake DOCX ZIP missing Office XML entries
    fake_docx = tmp_path / "fake.docx"
    with zipfile.ZipFile(fake_docx, "w") as zf:
        zf.writestr("readme.txt", "not office")
    with pytest.raises(IngestionError) as exc_docx:
        validate_file_for_ingestion(fake_docx)
    assert exc_docx.value.status_code == 415

    # 4. Non-UTF-8 / NUL byte text file
    bad_txt = tmp_path / "bad.txt"
    bad_txt.write_bytes(b"hello \x00 \xff\xfe")
    with pytest.raises(IngestionError) as exc_utf8:
        validate_file_for_ingestion(bad_txt)
    assert exc_utf8.value.status_code == 415

    # 5. Zip bomb DOCX exceeding uncompressed cap
    bomb = tmp_path / "bomb.docx"
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", b"<Types>wordprocessingml</Types>")
        zf.writestr("word/document.xml", b"X" * 200_000)
    bomb.write_bytes(buf.getvalue())
    with pytest.raises(IngestionError) as exc_bomb:
        validate_file_for_ingestion(bomb, max_docx_uncompressed_bytes=50_000)
    assert exc_bomb.value.ingestion_code == IngestionErrorCode.PARSE_FAILED

    # 6. Oversize file
    with pytest.raises(IngestionError) as exc_size:
        validate_file_for_ingestion(valid_txt, max_upload_bytes=2)
    assert exc_size.value.status_code == 413


def test_isolated_subprocess_parser_and_utf8_vietnamese_chunking(tmp_path: Path) -> None:
    md_path = tmp_path / "vi_policy.md"
    paragraphs = [
        (
            f"Điều {idx}: Nhân viên chính thức tại EKA Tech (nhóm bậc {idx}) được hưởng "
            f"đầy đủ quyền lợi nghỉ phép năm theo mã HR-LEAVE-{idx:03d} với {12 + (idx % 5)} "
            f"ngày nghỉ mỗi năm và phụ cấp ăn trưa {60 + idx}.000 VND cho mọi ca làm việc."
        )
        for idx in range(1, 35)
    ]
    md_path.write_text(
        "## 1. Quy định chung\n\n" + "\n\n".join(paragraphs) + "\n",
        encoding="utf-8",
    )

    doc_id = derive_document_id(TEST_NS, "VI-TEST-001")
    ver_id = derive_version_id(doc_id, 1)
    chunks, warnings, parser_ver = ingest_single_file(
        md_path,
        document_id=doc_id,
        version_id=ver_id,
        tokenizer=WhitespaceTokenizer(),
        chunk_config=ChunkConfig(
            chunk_size_tokens=200,
            chunk_overlap_tokens=30,
            hard_max_tokens=260,
        ),
        use_subprocess=True,
        parse_timeout_seconds=15,
    )
    assert parser_ver == "text-1.0"
    assert warnings == []
    assert len(chunks) >= 3
    for idx, ch in enumerate(chunks):
        assert ch.ordinal == idx
        assert ch.chunk_id == derive_chunk_id(ver_id, idx)
        assert ch.token_count <= 260
        assert ch.byte_length <= 16_384
        assert "HR-LEAVE-" in ch.text
    assert any("HR-LEAVE-007" in ch.text for ch in chunks)


def test_chunker_pdf_tail_merge_short_page_and_utf8_byte_cap() -> None:
    doc_id = derive_document_id(TEST_NS, "PDF-EDGE-001")
    ver_id = derive_version_id(doc_id, 1)
    tok = WhitespaceTokenizer()

    # Page 1: boilerplate short page -> dropped with warning
    # Page 2: 370 tokens + 25 trailing tokens -> merged on same page (< 460)
    # Page 3: meaningful short page (20 tokens) -> kept, NOT merged across page boundary!
    parsed = ParsedDocument(
        blocks=[
            ParsedBlock(text="Trang 1 / 3", locator=Locator(page=1, section=None)),
            ParsedBlock(
                text=" ".join(f"word{i}" for i in range(370)),
                locator=Locator(page=2, section="1. Section"),
                heading="1. Section",
            ),
            ParsedBlock(
                text=" ".join(f"tail{i}" for i in range(25)),
                locator=Locator(page=2, section="1. Section"),
                heading="1. Section",
            ),
            ParsedBlock(
                text="Điều khoản hiệu lực: Áp dụng từ ngày 01/01/2026 cho toàn bộ nhân sự.",
                locator=Locator(page=3, section="2. Hiệu lực"),
                heading="2. Hiệu lực",
            ),
        ],
        warnings=[],
        parser_version="pypdf-1.0",
        page_count=3,
    )

    chunks, warnings = chunk_document(
        parsed,
        document_id=doc_id,
        version_id=ver_id,
        tokenizer=tok,
        config=ChunkConfig(chunk_size_tokens=400, chunk_overlap_tokens=60, min_chunk_tokens=50),
    )
    assert "SHORT_PAGE_DROPPED:1" in warnings
    page2_chunks = [c for c in chunks if c.locator.page == 2]
    page3_chunks = [c for c in chunks if c.locator.page == 3]
    assert len(page2_chunks) == 1
    assert "tail24" in page2_chunks[0].text
    assert len(page3_chunks) == 1
    assert page3_chunks[0].locator.page == 3

    # Verify strict UTF-8 byte cap enforcement on dense multibyte Vietnamese string
    dense_vi = ParsedDocument(
        blocks=[
            ParsedBlock(
                text=("nghỉ phép điều kiện hưởng phụ cấp đường đi đúng đắn " * 400).strip(),
                locator=Locator(page=1, section="1. Dense"),
                heading="1. Dense",
            )
        ],
        warnings=[],
        parser_version="pypdf-1.0",
        page_count=1,
    )
    byte_chunks, _ = chunk_document(
        dense_vi,
        document_id=doc_id,
        version_id=ver_id,
        tokenizer=tok,
        config=ChunkConfig(max_utf8_bytes=2048, chunk_size_tokens=400, hard_max_tokens=460),
    )
    assert len(byte_chunks) >= 2
    assert all(len(c.text.encode("utf-8")) <= 2048 for c in byte_chunks)


def test_manifest_consistency_and_unified_active_version_selection() -> None:
    doc_id = derive_document_id(TEST_NS, "HR-LEAVE-007")
    v1 = ManifestEntry(
        fixture_id="HR-LEAVE-007",
        document_id=doc_id,
        version_id=derive_version_id(doc_id, 1),
        path="all/HR-LEAVE-007_v1.pdf",
        title="Leave Policy",
        language="vi",
        group_slugs=["all"],
        version=1,
        effective_from=date(2025, 1, 1),
        sha256="a" * 64,
        word_count=1200,
    )
    v2 = ManifestEntry(
        fixture_id="HR-LEAVE-007",
        document_id=doc_id,
        version_id=derive_version_id(doc_id, 2),
        path="all/HR-LEAVE-007_v2.pdf",
        title="Leave Policy",
        language="vi",
        group_slugs=["all"],
        version=2,
        effective_from=date(2026, 1, 1),
        sha256="b" * 64,
        word_count=1300,
    )
    validate_manifest_consistency([v1, v2])

    active_2025 = select_active_versions([v1, v2], as_of=date(2025, 6, 1))
    assert len(active_2025) == 1
    assert active_2025[0].version == 1

    active_2026 = select_active_versions([v1, v2], as_of=date(2026, 1, 1))
    assert len(active_2026) == 1
    assert active_2026[0].version == 2

    # Mismatched ACL across versions must fail validation
    bad_v2 = v2.model_copy(update={"group_slugs": ["hr"]})
    with pytest.raises(ValueError, match="ACL mismatch"):
        validate_manifest_consistency([v1, bad_v2])


def test_fake_embedding_provider_produces_finite_normalized_1024d_vectors() -> None:
    provider = FakeEmbeddingProvider()
    vecs = provider.embed_documents(["Chính sách nghỉ phép", "Deployment runbook"])
    assert len(vecs) == 2
    assert len(vecs[0]) == 1024
    assert provider.embed_query("Chính sách nghỉ phép") == vecs[0]


def test_subprocess_runner_handles_invalid_pdf_error_cleanly(tmp_path: Path) -> None:
    corrupt_pdf = tmp_path / "corrupt.pdf"
    corrupt_pdf.write_bytes(b"%PDF-1.4\n1 0 obj\n<< /Broken ")
    with pytest.raises(IngestionError) as exc_info:
        parse_file_isolated(corrupt_pdf, limits=ParseLimits(), timeout_seconds=10)
    assert exc_info.value.ingestion_code == IngestionErrorCode.INVALID_PDF
    assert exc_info.value.is_retriable is False


def test_vietnamese_pdf_embedded_ttf_and_nfc_accent_roundtrip(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[3]
    font_path = repo_root / "scripts" / "assets" / "fonts" / "NotoSans-Regular.ttf"
    assert font_path.is_file(), f"Missing bundled font: {font_path}"

    font_name = "TestEkaNotoSans"
    if font_name not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont(font_name, str(font_path)))

    sentinel = (
        "ă â ê ô ơ ư đ Ă Â Ê Ô Ơ Ư Đ — "
        "Chính sách nghỉ phép năm, điều kiện hưởng phụ cấp công tác, "
        "quy trình xử lý sự cố kỹ thuật và bảo mật nội bộ tại EKA Tech."
    )
    pdf_path = tmp_path / "vi_sentinel.pdf"
    style = ParagraphStyle("ViSentinel", fontName=font_name, fontSize=11, leading=16)
    doc = SimpleDocTemplate(str(pdf_path), pagesize=A4, invariant=1)
    doc.build([Paragraph(sentinel, style)])

    # Verify TrueType font is embedded in the PDF resource dictionary
    reader = PdfReader(str(pdf_path))
    raw_pdf_bytes = pdf_path.read_bytes()
    assert len(reader.pages) == 1
    assert b"/FontFile2" in raw_pdf_bytes

    # Verify pypdf extraction preserves every Vietnamese character after NFC
    parsed = parse_file_isolated(pdf_path, limits=ParseLimits(), timeout_seconds=15)
    extracted = unicodedata.normalize("NFC", " ".join(b.text for b in parsed.blocks))
    assert "\ufffd" not in extracted
    for ch in "ăâêôơưđĂÂÊÔƠƯĐ":
        assert ch in extracted, f"Missing Vietnamese character {ch!r} in extracted PDF text"
    assert "Chính sách nghỉ phép năm" in extracted
    assert "quy trình xử lý sự cố kỹ thuật" in extracted


def test_scanned_image_only_pdf_rejected_as_unsupported_scanned_pdf(tmp_path: Path) -> None:
    img = Image.new("RGB", (400, 120), color=(240, 240, 240))
    img_buf = io.BytesIO()
    img.save(img_buf, format="PNG")
    img_buf.seek(0)

    scanned_pdf = tmp_path / "scanned.pdf"
    doc = SimpleDocTemplate(str(scanned_pdf), pagesize=A4, invariant=1)
    doc.build([RLImage(img_buf, width=100 * mm, height=30 * mm)])

    with pytest.raises(IngestionError) as exc_info:
        parse_file_isolated(scanned_pdf, limits=ParseLimits(), timeout_seconds=15)
    assert exc_info.value.ingestion_code == IngestionErrorCode.UNSUPPORTED_SCANNED_PDF
    assert exc_info.value.is_retriable is False


def test_bounded_parser_output_enforces_max_extracted_text_bytes(tmp_path: Path) -> None:
    big_txt = tmp_path / "large.txt"
    big_txt.write_text("Nội dung kiểm thử giới hạn ký tự đầu ra. " * 200, encoding="utf-8")

    with pytest.raises(IngestionError) as exc_info:
        parse_file_isolated(
            big_txt,
            limits=ParseLimits(max_extracted_text_bytes=500),
            timeout_seconds=10,
        )
    assert exc_info.value.ingestion_code == IngestionErrorCode.PARSE_FAILED
    assert exc_info.value.is_retriable is False


def test_subprocess_runner_timeout_and_stripped_secret_env(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import subprocess

    from app.ingestion import subprocess_runner

    monkeypatch.setenv("DEEPSEEK_API_KEY", "sk-secret-do-not-leak")
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:pass@localhost/eka")
    clean_env = subprocess_runner._minimal_subprocess_env()
    assert "DEEPSEEK_API_KEY" not in clean_env
    assert "DATABASE_URL" not in clean_env

    sample = tmp_path / "slow.txt"
    sample.write_text("hello", encoding="utf-8")

    def _raise_timeout(*args: object, **kwargs: object) -> object:
        raise subprocess.TimeoutExpired(cmd=["python"], timeout=1)

    monkeypatch.setattr(subprocess_runner.subprocess, "run", _raise_timeout)
    with pytest.raises(IngestionError) as exc_info:
        parse_file_isolated(sample, timeout_seconds=1)
    assert exc_info.value.ingestion_code == IngestionErrorCode.PARSE_TIMEOUT
    assert exc_info.value.is_retriable is False
