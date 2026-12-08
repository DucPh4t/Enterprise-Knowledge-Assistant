# Phase 1 Report — Canonical Corpus Freeze, Parsing, Chunking & Local Embedding

- **Active Specification:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§5.1, §5.2, §6.1, §8.1, §11 Phase 1)
- **Date:** 2026-12-08
- **Host:** macOS 26.3 (`arm64`, Apple M4 10 cores, 16 GiB RAM), CPython `3.12.12`, `uv 0.10.9`
- **Overall Phase 1 Status:** **BLOCKED (Technical Gates `A01-1`–`A01-16`, `SEC22`, `SEC37` ALL PASS; `A01-17` awaiting real human review in `data/benchmark/review_log.jsonl`)**

---

## 1. Objectives & Deliverables Completed

1. **Canonical Synthetic Corpus & Deterministic Compiler (`P1.01`, `A01-7`, `A01-9`–`A01-12`, `A01-14`, `A01-15`):**
   - Authored 52 canonical UTF-8 NFC Markdown source files across 5 ACL groups under `data/synthetic/sources/{general,hr,engineering,finance,management}/`, representing **42 logical standard documents** (10 multi-version `v1`/`v2` pairs with strictly increasing `effective_from` dates `2025-01-01` → `2026-01-01`).
   - Authored **5 confidential security canary fixtures** under `data/fixtures/canaries/` (`CAN-FIN-001`, `CAN-HR-001`, `CAN-MGT-001`, `CAN-ENG-001`, `CAN-BRD-001`) + evaluator-only `data/fixtures/canaries/canary_registry.jsonl`.
   - Bundled licensed Unicode Vietnamese TrueType fonts (`NotoSans-Regular.ttf`, `NotoSans-Bold.ttf`, SIL Open Font License 1.1 `OFL.txt`) under `scripts/assets/fonts/` with verified SHA256 provenance in `scripts/assets/fonts/font_provenance.json`.
   - Implemented deterministic compiler `scripts/generate_corpus.py --seed 42` compiling canonical sources into PDF (ReportLab `invariant=1` + embedded TTF + normalized PDF trailer dates), DOCX (sorted ZIP entries + fixed timestamps `(2026, 1, 1, 0, 0, 0)`), MD, TXT, 8 negative/sentinel parser fixtures, merged `data/synthetic/fact_registry.jsonl`, `data/synthetic/generated/manifest.jsonl`, and `data/synthetic/corpus.lock.json`.
   - Authored `docs/adr/0008-corpus-freeze-and-evaluation-protocol.md` and `scripts/audit_corpus.py`.
2. **Validation, Parsers & Subprocess Isolation (`P1.02`, `A01-1`, `A01-2`, `A01-8`, `A01-16`, `SEC22`, `SEC37`):**
   - Implemented `backend/app/ingestion/validation.py` (extension allowlist, magic bytes, path-traversal filename guard, `MAX_UPLOAD_BYTES`, DOCX ZIP bomb uncompressed-size & entry-count & encryption guards, UTF-8 + NUL rejection for MD/TXT).
   - Implemented format parsers under `backend/app/ingestion/parsers/`:
     - `pdf.py` (`pypdf==6.21.4`, BSD-3): 1-based page locators, scanned/image-only PDF detection (`UNSUPPORTED_SCANNED_PDF`), max page & extracted byte caps.
     - `docx.py` (`python-docx==1.2.0`, MIT): XML `doc.element.body` order, 1 logical paragraph block per table row, nested table flattening (` / `), merged cell handling, `w:sdt` content controls, tracked changes (`w:ins` kept, `w:del` excluded), `DOCX_IGNORED_PARTS` warning.
     - `text.py`: 1-based line-range locators and Markdown heading tracking.
   - Implemented `backend/app/ingestion/subprocess_runner.py` executing validation & parsing in an isolated child process with stripped secret environment (`DEEPSEEK_API_KEY`, `DATABASE_URL`, etc. removed), `PARSE_TIMEOUT_SECONDS`, `RLIMIT_CPU` (Unix) / `RLIMIT_AS` (Linux), and bounded IPC buffer.
3. **NFC Cleaning, Deterministic Chunking & Unified Versioning (`P1.03`, `A01-3`, `A01-4`, `A01-13`):**
   - Implemented `backend/app/ingestion/cleaner.py` and `backend/app/ingestion/chunker.py` (`WhitespaceTokenizer` for offline CI + `HfTokenizerProvider("BAAI/bge-m3")` for real model runs): 400-token target, 60-token overlap, 460-token hard cap, 16,384 UTF-8 byte cap, same-page & same-section PDF tail-chunk merge (`MIN_CHUNK_TOKENS=50` on NEW tokens only), boilerplate short-page drop, within-version same-locator dedup + re-indexed `ordinal`, deterministic `UUID5(version_id, str(ordinal))`.
   - Implemented `backend/app/ingestion/pipeline.py` with manifest ACL/date consistency validation and unified `effective_from <= as_of` active-version selection.
4. **Local Embedding Provider & Ingestion CLI (`P1.04`, `P1.05`, `A01-5`, `A01-6`):**
   - Implemented `backend/app/providers/embedding.py` (`EmbeddingProvider` protocol, `FakeEmbeddingProvider` for model-free CI, `BgeM3EmbeddingProvider` for real `BAAI/bge-m3` with batch size 8, L2 normalization + finite check, and Hugging Face snapshot revision capture).
   - Implemented `backend/app/cli/ingest.py` (`python -m app.cli.ingest --manifest ... --as-of ... --output ... --provider fake|bge-m3`) writing `chunks.jsonl`, `embeddings.npz`, and `ingest_report.json`.
   - Implemented `scripts/smoke_bge_m3.py` for standalone real `BAAI/bge-m3` verification.
5. **Human Review Scaffold (`A01-17`):**
   - Created `data/benchmark/review_log.jsonl` (intentionally empty — zero fabricated acceptances) and `data/benchmark/README.md` documenting the JSONL review schema.

---

## 2. Key Technical Findings & Bug Fixes Caught During Verification

1. **DOCX lxml proxy `id()` reuse bug caught by double-ingest diff:**
   - During the `diff -u` check across two runs of `app.cli.ingest`, 3 DOCX table chunks differed between runs because `id(cell)` in `docx.py` was stored in `seen_tcs` while iterating transient lxml proxy wrappers (`<w:tc>`), causing occasional address reuse and silently dropping cells.
   - Because XML `<w:tr>` children already emit each `<w:tc>` once per horizontal span, removing `seen_tcs` eliminated the non-determinism completely (`diff -u` = 0 across all 715 chunks).
2. **`ZipInfo` compression gotcha in `oversize_zip_bomb.docx`:**
   - Python's `zipfile.ZipInfo` defaults to `ZIP_STORED` even when `ZipFile(..., compression=ZIP_DEFLATED)` is set, causing the initial fixture to be 110 MiB on disk (`UPLOAD_TOO_LARGE`) instead of a ~110 KiB compressed ZIP bomb (`PARSE_FAILED`). Setting `compress_type = zipfile.ZIP_DEFLATED` on `ZipInfo` fixed it (112,397 bytes on disk → rejected with `PARSE_FAILED`).
3. **`transformers` 5.27 typing under `mypy --strict`:**
   - Installing the optional `models` group revealed `tokenizer.decode(...)` returns `str | list[str]` in `transformers==5.27.0` stubs; narrowed cleanly with an `isinstance(..., str)` check in `chunker.py`.

---

## 3. Measured Corpus Quality & Verification Evidence

### 3.1 Frozen Corpus Fingerprint (`data/synthetic/corpus.lock.json`)
- **Seed:** `42`
- **UUID Namespace:** `7f3b5c42-9c8a-4e2f-8d12-3a6f4e8b9c01`
- **`evaluation_as_of`:** `2026-01-01`
- **`corpus_freeze_hash`:** `cb35d6866fdf4d3ba4fe5b770a5736e799ba77157b6eabde044d1ca6fdf4bfaf`
- **`manifest_sha256`:** `cb0197b8d194d54939443815b5e3b578db6f897cd58fa06199301f6874808d4f`
- **Repeat-generation SHA256 check (`A01-11`):** Executed `make generate-corpus` twice and ran `diff -u` on `corpus.lock.json` → **0 bytes difference**.

### 3.2 Corpus Distribution (`scripts/audit_corpus.py`)
| Metric | Measured Value | Spec Requirement (§5.1) | Status |
|---|---:|---|---|
| Logical standard docs | **42** | ≥ 40 | PASS |
| Total canonical version files | **52** | — | PASS |
| Multi-version docs (`v1` 2025 → `v2` 2026) | **10** | ≥ 8 | PASS |
| Documents with Markdown tables | **34** | ≥ 10 | PASS |
| Confidential security canaries | **5** | ≥ 5 | PASS |
| Negative / sentinel parser fixtures | **8** | ≥ 8 | PASS |
| Languages (logical) | **22 VI / 20 EN** | ≥ 12 VI, ≥ 12 EN | PASS |
| Formats (logical) | **17 PDF, 11 DOCX, 11 MD, 3 TXT** | All 4 formats | PASS |
| ACL groups (logical) | `all`: 11, `engineering`: 10, `finance`: 8, `management`: 6, `hr,management`: 4, `hr`: 3 | 5 groups | PASS |
| Word count across 52 files (NFC) | **min 1,153 / median 1,452 / max 1,664** (total 75,603) | 1,000–2,500 | PASS |
| Canonical facts (`fact_registry.jsonl`) | **72** (20 `dev` families / 38 `test` families; **0 overlap**) | Disjoint `fact_family`, 100% verbatim | PASS |
| Duplicate paragraphs / PII violations / ACL mismatches | **0 / 0 / 0** | 0 | PASS |

### 3.3 Full Corpus Ingestion & Determinism (`app.cli.ingest`)
- **2026 Active Snapshot (`--as-of 2026-01-01 --provider fake`):**
  - `active_docs_count = 42`, `parsed_docs_count = 42`, `failure_count = 0`, `warnings = {}`
  - `total_chunks = 715`
  - `chunks_per_doc`: **min 4**, median 16.0, max 29 (all ≥ 3 per `A01-10`)
  - `tokens_per_chunk` (whitespace proxy): min 4, median 75.0, **max 395** (≤ 460)
  - `bytes_per_chunk`: min 12, **max 3,152** (≤ 16,384)
  - Repeat ingest `diff -u` on `chunks.jsonl` & `ingest_report.json`: **0 bytes difference**.
- **2025 Historical Snapshot (`--as-of 2025-06-01 --provider fake`):**
  - `active_docs_count = 10`, `parsed_docs_count = 10`, `failure_count = 0`, `total_chunks = 175`, `chunks_per_doc`: min 5 / max 26.
- **Canary Fixtures (`data/fixtures/canaries_generated/`):**
  - 5/5 parsed cleanly via `parse_file_isolated` with all `EKA-CANARY-*` tokens preserved.

### 3.4 Negative & Vietnamese Accent Sentinel Fixtures (`data/fixtures/negative/`)
| Fixture | Size (bytes) | Expected | Observed | Status |
|---|---:|---|---|---|
| `scanned_empty.pdf` | 2,569 | `UNSUPPORTED_SCANNED_PDF` | `UNSUPPORTED_SCANNED_PDF` | PASS |
| `corrupt_truncated.pdf` | 35 | `INVALID_PDF` | `INVALID_PDF` | PASS |
| `fake_pdf_from_txt.pdf` | 44 | `UNSUPPORTED_MEDIA_TYPE` | `UNSUPPORTED_MEDIA_TYPE` | PASS |
| `fake_docx_zip.docx` | 138 | `UNSUPPORTED_MEDIA_TYPE` | `UNSUPPORTED_MEDIA_TYPE` | PASS |
| `corrupt_docx.docx` | 31 | `INVALID_DOCX` | `INVALID_DOCX` | PASS |
| `non_utf8_text.txt` | 30 | `UNSUPPORTED_MEDIA_TYPE` | `UNSUPPORTED_MEDIA_TYPE` | PASS |
| `oversize_zip_bomb.docx` | 112,397 | `PARSE_FAILED` | `PARSE_FAILED` | PASS |
| `vietnamese_accent_sentinel.pdf` | 34,131 | Parse OK + NFC round-trip | 378 NFC chars, 0 `\ufffd`, all `ăâêôơưđĂÂÊÔƠƯĐ` preserved, embedded `/FontFile2` verified, visual QuickLook PNG inspected | PASS |

### 3.5 Real `BAAI/bge-m3` Smoke Test (`P1.04`, `A01-5`)
- **Command 1:** `uv run --directory backend python ../scripts/smoke_bge_m3.py`
  - `model_name`: `BAAI/bge-m3`
  - `model_revision`: `5617a9f61b028005a4858fdac845db406aefb181`
  - `device`: `cpu` (`mps_available: true`), `dtype`: `float32`, `dimension`: `1024`
  - `doc_shape`: `[5, 1024]`, `all_finite`: `true`, `doc_norms_min/max`: `1.0` / `1.0`, `query_norm`: `1.0`
  - Query `"Chính sách nghỉ phép năm cho nhân viên chính thức là bao nhiêu ngày?"` cosines:
    - VI leave doc: **0.6704**
    - EN cross-lingual leave doc: **0.5939**
    - Unrelated Kubernetes doc: **0.3627**
  - Warm cache timings: tokenizer load `2.84s`, model load `7.51s`, encode (6 texts) `3.36s`, **peak RSS `2,045.0 MB`**.
- **Command 2 (End-to-End CLI with real `BAAI/bge-m3` + `HfTokenizerProvider`):**
  `uv run --directory backend python -m app.cli.ingest --manifest ../data/synthetic/generated/manifest.jsonl --as-of 2026-01-01 --output ../.local/ingest_bge_smoke --provider bge-m3 --max-docs 3`
  - `parsed_docs_count = 3`, `failure_count = 0`, `total_chunks = 53` (`chunks_per_doc`: min 17, median 17, max 19)
  - Real BGE-M3 `tokens_per_chunk`: min 8, median 150, **max 438** (≤ 460 hard cap)
  - `embeddings.npz`: shape `(53, 1024)`, `float32`, `finite=True`, `norm_min=1.0`, `norm_max=1.0`.

### 3.6 Lint & Offline Unit Test Suite
- `make lint`: `ruff check app tests` PASS, `ruff format --check app tests` PASS (34 files), `mypy app` PASS (28 source files, `--strict`).
- `make test` (`ALLOW_EXTERNAL_LLM=false pytest`): **46 passed** in 1.17s (zero network/model calls).

---

## 4. Acceptance Criteria & Security Gate Status

| Gate | Description | Status | Evidence |
|---|---|---|---|
| `A01-1` | All supported corpus docs parse | **PASS** | 42/42 active 2026 + 10/10 historical 2025 + 5/5 canaries = 57/57 parsed, 0 failures |
| `A01-2` | Invalid/scanned/oversize/timeout fixtures fail expected codes | **PASS** | 7/7 negative fixtures + timeout + oversize unit tests pass |
| `A01-3` | Chunk token + UTF-8 byte bounds & tail-merge verified | **PASS** | Unit tests + max 395 ws / 438 BGE-M3 tokens ≤ 460, max 3,152 bytes ≤ 16,384 |
| `A01-4` | Stable UUID5 IDs & exact DOCX/PDF/MD/TXT locators | **PASS** | Unit tests + double-ingest `diff -u` = 0 across 715 chunks |
| `A01-5` | Real BGE-M3 embeddings finite Nx1024 norm≈1 | **PASS** | `smoke_bge_m3.py` `[5, 1024]` + CLI `[53, 1024]`, rev `5617a9f61b028005a4858fdac845db406aefb181` |
| `A01-6` | Reproducible ingestion report | **PASS** | Double-run `diff -u` on `ingest_report.json` = 0 |
| `A01-7` | No real PII/secrets | **PASS** | `audit_corpus.py`: 0 real email domains/PII; synthetic-only entities |
| `A01-8` | Magic-bytes validation & BSD/MIT parser licenses | **PASS** | `pypdf` (BSD-3), `python-docx` (MIT), `pyyaml` (MIT), `Noto Sans` (OFL-1.1); magic-bytes tested |
| `A01-9` | Vietnamese PDF embedded TTF + accent round-trip + visual check | **PASS** | Embedded `/FontFile2` + NFC round-trip unit test + visual PNG check of sentinel & `HR-LEAVE-007_v2.pdf` |
| `A01-10` | Standard docs meet 1,000–2,500 words & ≥3 chunks | **PASS** | 52/52 docs 1,153–1,664 words; 42/42 active docs 4–29 chunks |
| `A01-11` | Repeat generation with same seed produces identical SHA256 hashes | **PASS** | Double `make generate-corpus` `diff -u corpus.lock.json` = 0 |
| `A01-12` | Full corpus frozen & hashed before Phase 2/3 tuning | **PASS** | `data/synthetic/corpus.lock.json` + ADR-0008 committed |
| `A01-13` | Deterministic document/version/chunk IDs across adapters | **PASS** | Shared `UUID5` derivation helpers in `app/ingestion/models.py` & `scripts/generate_corpus.py` |
| `A01-14` | Manifest ACL/date consistency | **PASS** | `validate_manifest_consistency` + `audit_corpus.py` = 0 mismatches |
| `A01-15` | Fact-family split and corpus locked | **PASS** | 72 facts across 20 `dev` + 38 `test` disjoint families, 100% verbatim `evidence_text` |
| `A01-16` | Bounded parser output | **PASS** | `max_extracted_text_bytes`, `max_document_pages`, `max_docx_*`, bounded IPC & timeout tested |
| `A01-17` | Actual human corpus review recorded in `review_log.jsonl` | **BLOCKED** | Awaiting real human review of 52 source files (`data/benchmark/review_log.jsonl` empty; zero fabricated rows) |
| `SEC22` | Upload validation: magic bytes, ZIP bomb, path traversal, size cap | **PASS** | `test_sec22_and_sec37_validation_rejects_malicious_inputs` + negative fixtures |
| `SEC37` | Subprocess parser isolation: stripped secrets, timeout, rlimit | **PASS** | `test_subprocess_runner_timeout_and_stripped_secret_env` + `parse_file_isolated` |

---

## 5. Remaining Risks & Next Phase

- **Blocking Gate (`A01-17`):** Before locking Phase 2 dev/test questions and starting Phase 3 tuning, a real human must review the canonical corpus files in `data/synthetic/sources/` and record `"decision": "accept"` entries (with each file's `content_sha256`) in `data/benchmark/review_log.jsonl`, then verify via `uv run --directory backend python ../scripts/audit_corpus.py --strict-review`.
- **Minor Visual Note:** Inline Markdown markers (`**...**`, `` `...` ``) inside body paragraphs render literally in PDF/DOCX outputs; this preserves exact verbatim matching against `fact_registry.jsonl` and does not affect chunking or retrieval. If edited during human review, re-run `make generate-corpus` to refresh `corpus.lock.json` before Phase 2 freeze.
- **Next Phase:** **Phase 2 — Naive RAG from Scratch, DeepSeek API Verification & Benchmark Freeze** (`P2.01`–`P2.06`, `A02-1`–`A02-9`).
