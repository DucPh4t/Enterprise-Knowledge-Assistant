"""Phase 1 ingestion CLI: manifest -> deterministic chunks.jsonl + embeddings.npz + report."""

from __future__ import annotations

import argparse
import json
import statistics
from datetime import date
from pathlib import Path
from typing import Any

import numpy as np

from app.core.config import Settings
from app.ingestion.chunker import (
    ChunkConfig,
    HfTokenizerProvider,
    TokenizerProvider,
    WhitespaceTokenizer,
)
from app.ingestion.models import ChunkRecord, IngestionError
from app.ingestion.parsers.base import ParseLimits
from app.ingestion.pipeline import (
    ingest_single_file,
    load_manifest,
    select_active_versions,
    validate_manifest_consistency,
)
from app.providers.embedding import (
    BgeM3EmbeddingProvider,
    EmbeddingProvider,
    FakeEmbeddingProvider,
)


def _build_tokenizer(provider_kind: str, model_name: str) -> TokenizerProvider:
    if provider_kind == "bge-m3":
        return HfTokenizerProvider(model_name=model_name)
    return WhitespaceTokenizer()


def _build_embedder(provider_kind: str, settings: Settings) -> EmbeddingProvider:
    if provider_kind == "bge-m3":
        return BgeM3EmbeddingProvider(
            model_name=settings.embedding_model,
            device=settings.model_device,
            dtype=settings.model_dtype,
            batch_size=settings.model_batch_size,
        )
    return FakeEmbeddingProvider()


def run_ingest(
    *,
    manifest_path: Path,
    output_dir: Path,
    as_of: date,
    provider_kind: str = "fake",
    use_subprocess: bool = True,
    max_docs: int | None = None,
    settings: Settings | None = None,
) -> dict[str, Any]:
    """Ingest active corpus versions from manifest into chunks.jsonl, embeddings.npz, and report."""
    cfg = settings or Settings(_env_file=None)  # type: ignore[call-arg]
    entries = load_manifest(manifest_path)
    validate_manifest_consistency(entries)
    active_entries = select_active_versions(entries, as_of=as_of)
    if max_docs is not None:
        active_entries = active_entries[:max_docs]

    tokenizer = _build_tokenizer(provider_kind, cfg.embedding_model)
    embedder = _build_embedder(provider_kind, cfg)

    chunk_cfg = ChunkConfig(
        chunk_size_tokens=cfg.chunk_size_tokens,
        chunk_overlap_tokens=cfg.chunk_overlap_tokens,
        min_chunk_tokens=cfg.min_chunk_tokens,
        max_utf8_bytes=cfg.milvus_text_max_bytes,
        max_chunks_per_version=cfg.max_chunks_per_version,
    )
    parse_limits = ParseLimits(
        max_upload_bytes=cfg.max_upload_bytes,
        max_document_pages=cfg.max_document_pages,
        max_docx_uncompressed_bytes=cfg.max_docx_uncompressed_bytes,
        max_docx_zip_entries=cfg.max_docx_zip_entries,
        max_extracted_text_bytes=cfg.max_extracted_text_bytes,
    )

    manifest_base = manifest_path.parent
    all_chunks: list[ChunkRecord] = []
    chunks_per_doc: list[int] = []
    failures: list[dict[str, str]] = []
    all_warnings: dict[str, list[str]] = {}
    lang_counts: dict[str, int] = {}
    kind_counts: dict[str, int] = {}
    word_counts: list[int] = []

    for entry in active_entries:
        file_path = (manifest_base / entry.path).resolve()
        lang_counts[entry.language] = lang_counts.get(entry.language, 0) + 1
        kind_counts[entry.fixture_kind] = kind_counts.get(entry.fixture_kind, 0) + 1
        if entry.fixture_kind == "standard":
            word_counts.append(entry.word_count)
        try:
            doc_chunks, warnings, _ = ingest_single_file(
                file_path,
                document_id=entry.document_id,
                version_id=entry.version_id,
                tokenizer=tokenizer,
                chunk_config=chunk_cfg,
                parse_limits=parse_limits,
                use_subprocess=use_subprocess,
                parse_timeout_seconds=cfg.parse_timeout_seconds,
                parse_max_memory_mb=cfg.parse_max_memory_mb,
            )
            all_chunks.extend(doc_chunks)
            chunks_per_doc.append(len(doc_chunks))
            if warnings:
                all_warnings[entry.fixture_id] = warnings
        except IngestionError as exc:
            failures.append(
                {
                    "fixture_id": entry.fixture_id,
                    "path": entry.path,
                    "error_code": exc.ingestion_code.value,
                    "message": exc.message,
                }
            )

    vectors = embedder.embed_documents([c.text for c in all_chunks])
    output_dir.mkdir(parents=True, exist_ok=True)

    chunks_path = output_dir / "chunks.jsonl"
    with chunks_path.open("w", encoding="utf-8") as fh:
        for chunk in all_chunks:
            fh.write(chunk.model_dump_json() + "\n")

    emb_array = (
        np.asarray(vectors, dtype=np.float32)
        if vectors
        else np.zeros((0, embedder.dimension), dtype=np.float32)
    )
    chunk_ids_arr = np.asarray([str(c.chunk_id) for c in all_chunks], dtype=str)
    version_ids_arr = np.asarray([str(c.version_id) for c in all_chunks], dtype=str)
    np.savez_compressed(
        output_dir / "embeddings.npz",
        embeddings=emb_array,
        chunk_ids=chunk_ids_arr,
        version_ids=version_ids_arr,
    )

    token_counts = [c.token_count for c in all_chunks]
    byte_lengths = [c.byte_length for c in all_chunks]
    report: dict[str, Any] = {
        "as_of": as_of.isoformat(),
        "provider_kind": provider_kind,
        "embedding_model": embedder.model_name,
        "embedding_revision": embedder.model_revision,
        "embedding_dimension": embedder.dimension,
        "tokenizer": tokenizer.name,
        "active_docs_count": len(active_entries),
        "parsed_docs_count": len(chunks_per_doc),
        "failure_count": len(failures),
        "failures": failures,
        "total_chunks": len(all_chunks),
        "chunks_per_doc": {
            "min": min(chunks_per_doc) if chunks_per_doc else 0,
            "median": float(statistics.median(chunks_per_doc)) if chunks_per_doc else 0.0,
            "max": max(chunks_per_doc) if chunks_per_doc else 0,
        },
        "tokens_per_chunk": {
            "min": min(token_counts) if token_counts else 0,
            "median": float(statistics.median(token_counts)) if token_counts else 0.0,
            "max": max(token_counts) if token_counts else 0,
        },
        "bytes_per_chunk": {
            "min": min(byte_lengths) if byte_lengths else 0,
            "max": max(byte_lengths) if byte_lengths else 0,
        },
        "standard_doc_word_counts": {
            "min": min(word_counts) if word_counts else 0,
            "median": float(statistics.median(word_counts)) if word_counts else 0.0,
            "max": max(word_counts) if word_counts else 0,
        },
        "languages": lang_counts,
        "fixture_kinds": kind_counts,
        "warnings": all_warnings,
    }
    (output_dir / "ingest_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="EKA Phase 1 local ingestion CLI")
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date(2026, 1, 1))
    parser.add_argument("--provider", choices=("fake", "bge-m3"), default="fake")
    parser.add_argument("--max-docs", type=int, default=None)
    parser.add_argument("--no-subprocess", action="store_true")
    args = parser.parse_args()

    report = run_ingest(
        manifest_path=args.manifest,
        output_dir=args.output,
        as_of=args.as_of,
        provider_kind=args.provider,
        use_subprocess=not args.no_subprocess,
        max_docs=args.max_docs,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["failure_count"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
