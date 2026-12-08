"""End-to-end local ingestion pipeline and manifest active-version resolution."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from uuid import UUID

from app.ingestion.chunker import ChunkConfig, TokenizerProvider, chunk_document
from app.ingestion.models import ChunkRecord, ManifestEntry
from app.ingestion.parsers.base import ParseLimits
from app.ingestion.subprocess_runner import parse_file_direct, parse_file_isolated


def load_manifest(manifest_path: Path) -> list[ManifestEntry]:
    """Load and validate all rows from manifest.jsonl."""
    entries: list[ManifestEntry] = []
    for raw_line in manifest_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        entries.append(ManifestEntry.model_validate(json.loads(line)))
    return entries


def validate_manifest_consistency(entries: list[ManifestEntry]) -> None:
    """Enforce §5.1 ACL/date/identity invariants across logical document versions (A01-14)."""
    by_fixture: dict[str, list[ManifestEntry]] = {}
    seen_pairs: set[tuple[str, int]] = set()
    for entry in entries:
        pair = (entry.fixture_id, entry.version)
        if pair in seen_pairs:
            raise ValueError(f"Duplicate (fixture_id, version) in manifest: {pair}")
        seen_pairs.add(pair)
        by_fixture.setdefault(entry.fixture_id, []).append(entry)

    for fixture_id, versions in by_fixture.items():
        ordered = sorted(versions, key=lambda e: e.version)
        expected_doc_id = ordered[0].document_id
        expected_acl = sorted(ordered[0].group_slugs)
        prev_effective: date | None = None
        for item in ordered:
            if item.document_id != expected_doc_id:
                raise ValueError(f"Mismatched document_id across versions of {fixture_id}")
            if sorted(item.group_slugs) != expected_acl:
                raise ValueError(f"ACL mismatch across versions of {fixture_id}")
            if prev_effective is not None and item.effective_from < prev_effective:
                raise ValueError(
                    f"Non-monotonic effective_from for {fixture_id} v{item.version}: "
                    f"{item.effective_from} < {prev_effective}"
                )
            prev_effective = item.effective_from


def select_active_versions(
    entries: list[ManifestEntry],
    *,
    as_of: date,
    include_kinds: frozenset[str] = frozenset({"standard", "short_reference"}),
) -> list[ManifestEntry]:
    """Unified §5.1 rule: highest version with effective_from <= as_of per logical document."""
    eligible: dict[str, list[ManifestEntry]] = {}
    for entry in entries:
        if entry.fixture_kind not in include_kinds:
            continue
        if entry.effective_from <= as_of:
            eligible.setdefault(entry.fixture_id, []).append(entry)

    active: list[ManifestEntry] = []
    for fixture_id in sorted(eligible):
        best = max(eligible[fixture_id], key=lambda e: e.version)
        active.append(best)
    return active


def ingest_single_file(
    file_path: Path,
    *,
    document_id: UUID,
    version_id: UUID,
    tokenizer: TokenizerProvider,
    chunk_config: ChunkConfig | None = None,
    parse_limits: ParseLimits | None = None,
    use_subprocess: bool = True,
    parse_timeout_seconds: int = 30,
    parse_max_memory_mb: int = 512,
) -> tuple[list[ChunkRecord], list[str], str]:
    """Validate, parse, clean, and chunk a single document."""
    if use_subprocess:
        parsed = parse_file_isolated(
            file_path,
            limits=parse_limits,
            timeout_seconds=parse_timeout_seconds,
            max_memory_mb=parse_max_memory_mb,
        )
    else:
        parsed = parse_file_direct(file_path, limits=parse_limits)

    chunks, warnings = chunk_document(
        parsed,
        document_id=document_id,
        version_id=version_id,
        tokenizer=tokenizer,
        config=chunk_config,
    )
    return chunks, warnings, parsed.parser_version
