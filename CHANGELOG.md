# Changelog

All notable changes to Enterprise Knowledge Assistant (EKA) are documented here.

## [Unreleased]

### Phase 0 — Bootstrap, Environment & Compatibility Audit
- Initialized repository layout, `.gitignore`, `.env.example`, `README.md`, `Makefile`, and PR CI workflow (`.github/workflows/ci.yml`).
- Added Python 3.12 backend package (`backend/pyproject.toml`, `backend/uv.lock`) with Ruff, mypy (strict), and pytest.
- Implemented typed Settings with §3.0 normative startup configuration validation (`app/core/config.py`), HTTP correlation IDs (`app/core/ids.py`), structured JSON redacting logger (`app/core/logging.py`), centralized domain error hierarchy (`app/core/errors.py`), FastAPI app factory (`app/main.py`), `/api/v1/health/live` (200), and stub `/api/v1/health/ready` (503).
- Added read-only `scripts/doctor.py`, `docs/adr/0001-source-of-truth-and-storage.md`, `docs/STATUS.md`, and `docs/implementation/phase-0.md`.

### Phase 1 — Canonical Corpus Freeze, Parsing, Chunking & Local Embedding
- Authored 52 canonical synthetic corpus source files (42 logical standard docs across 5 ACL groups, 10 multi-version pairs, 22 VI / 20 EN, 34 table docs) under `data/synthetic/sources/`, 5 confidential security canaries under `data/fixtures/canaries/`, and 72 verbatim canonical facts across disjoint `dev`/`test` `fact_family` clusters (`data/synthetic/fact_registry.jsonl`).
- Bundled SIL OFL-1.1 Noto Sans TrueType fonts (`scripts/assets/fonts/`) and implemented deterministic corpus compiler (`scripts/generate_corpus.py --seed 42`) producing reproducible PDF/DOCX/MD/TXT files, 8 negative/sentinel fixtures, `manifest.jsonl`, and `data/synthetic/corpus.lock.json`.
- Implemented ingestion validation (`SEC22`), `pypdf`/`python-docx`/Markdown/TXT parsers, isolated subprocess runner (`SEC37`), NFC cleaner, deterministic section/page chunker with PDF tail-chunk merging and `UUID5` IDs, `FakeEmbeddingProvider` & `BgeM3EmbeddingProvider`, and `app.cli.ingest`.
- Added `scripts/audit_corpus.py`, `scripts/smoke_bge_m3.py`, `data/benchmark/review_log.jsonl` scaffold (`A01-17`), `docs/adr/0008-corpus-freeze-and-evaluation-protocol.md`, and `docs/implementation/phase-1.md`.
