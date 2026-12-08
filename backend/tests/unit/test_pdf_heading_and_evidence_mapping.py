"""Regression tests for PDF heading detection and multi-chunk sufficient-set mapping."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any
from uuid import NAMESPACE_URL, uuid5

from app.ingestion.chunker import ChunkConfig, WhitespaceTokenizer, chunk_document
from app.ingestion.models import Locator, ParsedBlock, ParsedDocument, derive_version_id
from app.ingestion.parsers.pdf import _detect_heading

REPO_ROOT = Path(__file__).resolve().parents[3]


def _load_freeze_module() -> Any:
    spec = importlib.util.spec_from_file_location(
        "freeze_benchmark", REPO_ROOT / "scripts" / "freeze_benchmark.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_pdf_detect_heading_ignores_numeric_table_cells_and_prose() -> None:
    """Numeric table cells, currencies, and wrapped prose numbers must not split sections."""
    assert _detect_heading("130 USD/ngày") is None
    assert _detect_heading("15.000.000 VND/năm") is None
    assert _detect_heading("3.000.000 VND/năm") is None
    assert _detect_heading("14 ngày làm việc so với ngày xuất cảnh.") is None
    assert _detect_heading("12 giờ trở lên tính 1,0 ngày.") is None

    assert _detect_heading("1. Mục tiêu và phạm vi") == "1. Mục tiêu và phạm vi"
    assert _detect_heading("3.2 Bảng hạn mức công tác phí") == "3.2 Bảng hạn mức công tác phí"
    assert _detect_heading("Điều 4: Quy định bảo mật") == "Điều 4: Quy định bảo mật"
    assert _detect_heading("Section 2: Access Control") == "Section 2: Access Control"


def test_pdf_table_cells_stay_together_without_false_heading_splits() -> None:
    """Table lines starting with numbers stay in the same section block and merge cleanly."""
    doc_id = uuid5(NAMESPACE_URL, "SYN-DOC")
    ver_id = derive_version_id(doc_id, 1)
    parsed = ParsedDocument(
        blocks=[
            ParsedBlock(
                text=(
                    "3.2 Bảng phụ cấp mẫu\n"
                    "Khu vực Alpha\n"
                    "130 USD/ngày\n"
                    "280 USD/đêm\n"
                    "Khu vực Beta\n"
                    "95 USD/ngày\n"
                    "210 USD/đêm"
                ),
                locator=Locator(page=1, section="3.2 Bảng phụ cấp mẫu"),
                heading="3.2 Bảng phụ cấp mẫu",
            )
        ],
        warnings=[],
        parser_version="pypdf-1.0",
        page_count=1,
    )
    chunks, _ = chunk_document(
        parsed,
        document_id=doc_id,
        version_id=ver_id,
        tokenizer=WhitespaceTokenizer(),
        config=ChunkConfig(),
    )
    assert len(chunks) == 1
    assert "Khu vực Alpha" in chunks[0].text
    assert "130 USD/ngày" in chunks[0].text
    assert "280 USD/đêm" in chunks[0].text


def test_multi_chunk_sufficient_set_mapping_and_coverage_semantics() -> None:
    """Evidence spanning two contiguous chunks maps to [c1, c2]; partial set is NOT covered."""
    fb = _load_freeze_module()
    ver_id = "ver-syn-001"
    manifest_by_fv = {
        ("SYN-001", 1): {
            "fixture_id": "SYN-001",
            "version": 1,
            "version_id": ver_id,
            "document_id": "doc-syn-001",
            "group_slugs": ["engineering"],
            "language": "en",
        },
        ("SYN-002", 1): {
            "fixture_id": "SYN-002",
            "version": 1,
            "version_id": "ver-syn-002",
            "document_id": "doc-syn-002",
            "group_slugs": ["all"],
            "language": "en",
        },
    }
    chunks_by_ver = {
        ver_id: [
            {
                "chunk_id": "c1",
                "ordinal": 0,
                "text": "2.1 Policy\nApprove international travel tickets at least",
                "locator": {"page": 1, "section": "2.1 Policy"},
            },
            {
                "chunk_id": "c2",
                "ordinal": 1,
                "text": "2.1 Policy\n14 business days before departure.",
                "locator": {"page": 1, "section": "2.1 Policy"},
            },
            {
                "chunk_id": "c3",
                "ordinal": 2,
                "text": "3.1 Table\nRegion South\n130 USD/day",
                "locator": {"page": 2, "section": "3.1 Table"},
            },
        ],
        "ver-syn-002": [
            {
                "chunk_id": "c_alt",
                "ordinal": 0,
                "text": (
                    "Equivalent rule: international travel requires 14 business days "
                    "advance booking."
                ),
                "locator": {"page": 1, "section": "1. Summary"},
            }
        ],
    }

    # 1. Cross-chunk evidence maps to [c1, c2]
    ev_cross = {
        "evidence_id": "E1",
        "fixture_id": "SYN-001",
        "version": 1,
        "evidence_text": (
            "Approve international travel tickets at least 14 business days before departure."
        ),
    }
    sets = fb._map_evidence_to_sufficient_sets(ev_cross, manifest_by_fv, chunks_by_ver)
    assert sets == [["c1", "c2"]]

    # 2. Partial set {c1} is NOT covered; full set {c1, c2} & OR alternative {c_alt} ARE covered
    sufficient_sets = [["c1", "c2"], ["c_alt"]]
    assert not any(set(s).issubset({"c1"}) for s in sufficient_sets)
    assert any(set(s).issubset({"c1", "c2"}) for s in sufficient_sets)
    assert any(set(s).issubset({"c_alt"}) for s in sufficient_sets)

    # 3. Wrong row association is rejected (Region North 130 USD/day != Region South 130 USD/day)
    ev_wrong_row = {
        "evidence_id": "E2",
        "fixture_id": "SYN-001",
        "version": 1,
        "evidence_text": "Region North 130 USD/day",
    }
    assert fb._map_evidence_to_sufficient_sets(ev_wrong_row, manifest_by_fv, chunks_by_ver) == []

    # 4. Version mismatch / ACL mismatch rejected
    ev_wrong_ver = {
        "evidence_id": "E3",
        "fixture_id": "SYN-001",
        "version": 2,
        "evidence_text": "14 business days before departure.",
    }
    assert fb._map_evidence_to_sufficient_sets(ev_wrong_ver, manifest_by_fv, chunks_by_ver) == []

    principals = {"emp": {"role": "employee", "group_slugs": ["all"]}}
    assert not fb._is_authorized("emp", principals, ["engineering"])
