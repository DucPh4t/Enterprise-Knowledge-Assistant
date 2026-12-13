# Changelog

All notable changes to Enterprise Knowledge Assistant (EKA) are documented here.

## [1.0] — 2026-12-13

- Owner explicitly accepted Phase8 and Phase0–8 completion, including ADR0009,
  ADR0010, worker memory pressure/swap and conditional cloud feasibility limits.
- Final release requires nine successful checks on the exact finalization head;
  PR7 merge/main synchronization and annotated phase-8-complete/v1.0 tags are
  authorized. Actual receipts are published in the PR/Actions/tags and handoff.
- Added architecture and safe start/login/manual-demo guidance. The owner will
  record the real portfolio video later; no placeholder link or fabricated video.
- Preserve all Phase7 measurements, annotations and historical execution evidence.
  No inference calls, benchmark reruns, public cloud deployment or Phase9.

The sections below are chronological implementation records and retain the scope
and pending/complete state at the time each change was made.


### Phase 8 — Approved final live verification and release model selection

- Completed3synthetic real DeepSeek Flash cases through deployed real BGE/Milvus/R3,
  ACL, validated SSE and exact citations.4/5totalHTTPattempts includingmetadata,
  0retries; per-attempt durable reservations; estimated off-peakUSD0.000207372.
  Egress closed and tested without another provider call. No Luna/Phase7 rerun.
- Owner approved explicit release model/thinking env after current API metadata;
  optional provider thinking setting preserves historical absent/default payload.
  Exact payload equality to all3captured actual requests verified offline. ADR0010.
- Recorded ten native LinuxARM64 services on shared two-vCPU affinity: warm idle
  3.49GiB, sampled retrieval/rerank peak4.49GiB, with swap and worker pressure disclosed.
  Cloud2OCPU/12GB assessment is conditional, not a measured cloud result.
- Preserved original282/627archive bindings and231raw Phase7 files; no regrading,
  threshold/config retuning, merge, tag or public deploy. Final CI/owner review separate.

### Phase 8 — Private deployment, operations and security remediation

- Added nonroot multi-stage images, private deployment Compose, same-origin
  Nginx/SSE/TLS boundaries, explicit migrations/bootstrap and cached model service.
- Added closed-label private metrics, failure/staleness alerts, bounded DB-only
  deadlock retry and isolated backup/restore with ACL/binary/index verification.
- Added clean packaged browser/restore CI, native Linux amd64/arm64 SDK checks,
  full dependency-group audit and exact-source secret-finding classification.
- Removed the vulnerable orjson distribution using the reviewed upstream
  meteorjson compatibility extra; retained PyMilvus/Milvus and retrieval contracts.
  Upgraded deployed Pillow to its official security-fixed release. The original
  PyMilvus dependency-name metadata exception remains explicit in ADR0009.
- Closed a Linux CPU audit coverage gap: official source/hash-bound advisory identity
  lookup and strict exact-package/zero-skip validation; retain original incomplete scan.
- Preserved frozen corpus/benchmark, annotations, raw evidence and Phase7 results.
  No inference API or benchmark rerun. User selected MIT. Implementation awaits
  final CI/owner review; live smoke, merge, tag and public deployment are not done.

### Phase 7 — Final evaluation and canonical evaluator

- Recorded actual user T8 acceptance after final source/gate checks; sole official
  judge cx/gpt-6-luna through9Router/CodexOAuth. C/F/CR secondary, human primary;
  CP UNRELIABLE and AR recorded DEV-only diagnostic. No further model calls.
- Consolidated all retrieval/human/judge/multi-turn/security/latency/resource
  evidence with exact denominators and paired uncertainty. Generation CIs include0.
- Migrated to evaluation/ragas and one run_ragas.py CLI; removed obsolete
  provider/scorer/pilot/duplicate entrypoint code after dependency review.
- Archived627historical files and all282protected original hashes before cleanup;
  explicit before/after migration mapping preserves raw outputs/annotations and
  original execution fingerprints. No Git-history rewrite or merge.
- Added canonical migration/source-tamper tests and offline audit targets; final
  regression/build details in [release report](docs/results/phase7-final/acceptance-report.md).

### Phase 7 — Human evaluation and budget accounting

- Recorded explicit user acceptance on 2026-12-12 with the documented limits and authorized PR #5 merge after final-head CI; frozen inputs, measurements and all 210 human ratings remain unchanged.

- Reconciled A07-1–16 evidence without retuning or regrading: clean full-ranking R0–R5 replay, independently recomputed660 positives, real shared-sidecar/Chromium SSE timing (35/35 success), and canonical-versus-PG NUL projection proofs. Exported a separate reproducible supplement; cost estimate $0.010808. Added the offline browser probe to CI.

- Recorded all 210 explicitly user-scored outputs in separate copies and audit logs; preserved the original blinded packets, frozen benchmark and model outputs. Added reproducible per-mode summaries, planned/N/A/error denominators, strict conversation success, previous-turn conditional quality failure and paired cluster bootstrap intervals. All human intervals include zero; no TEST tuning occurred.
- Registered unresolved usage per outbound HTTP attempt, including retries, timeout/cancellation and missing or invalid usage. Preserve known cost plus unresolved reserves through later successful calls and runner completion; persist state changes and distinguish preflight rejection.
- Final PR review: prevent evaluation runners from overwriting existing run directories before setup or paid calls, reject path traversal run IDs and stop deprecated paid runners before setup. Honor the configured per-run cost ceiling alongside the CLI cap and cumulative ledger balance; add offline regression coverage.
- Exported reviewed scores and provenance in the shareable artifact bundle. Phase 7 remains under final review, unmerged; no additional paid inference was run.

### Phase 6 — Vietnamese frontend and validated-answer SSE

- Added Vite/React/TypeScript, React Router and TanStack Query with same-origin API proxy, Vietnamese chat/document/admin routes, source drawer, feedback and authenticated RFC5987 downloads.
- Added in-memory Web Locks/BroadcastChannel authentication, per-tab mutation ordering, cache/stream cleanup on session changes and owner-scoped draft/idempotency recovery across navigation, reload and forced re-login.
- Added validated-answer SSE on the existing chat pipeline, early metadata/progress/independent heartbeats, per-frame live authorization, historical stale/redacted replay and disconnect/deadline completion fences. Shared CitationItem and conversation cursor contracts span transports.
- Added actual-infrastructure Playwright and PG/Redis/Milvus SSE regressions, controlled browser security cases, mobile/keyboard/axe checks, CI browser infrastructure and separately recorded real shared BGE sidecar smoke flows with fake generation.
- Final independent review fixed pending-turn draft overwrite, Unicode title/question boundaries, auth DB connection retention, provenance-flush completion races and the CI integration glob. Phase6 remains on a review branch and is not merged.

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

### Phase 2 — Naive RAG from Scratch, DeepSeek API Verification & Benchmark Freeze
- Implemented RAG domain contracts (`app/domain/rag.py`), file-backed `FileBackedChunkRepository` & `ManifestAccessPolicy` (`app/retrieval/repository.py`), and exact cosine `NumpyDenseRetriever` with mandatory `RetrievalScope` allowlist & deterministic tie-breaking (`app/retrieval/dense.py`).
- Implemented direct `httpx` `DeepSeekLLMProvider` (`response_format=json_object`, `ALLOW_EXTERNAL_LLM` kill-switch `SEC30`, `CostTracker`, bounded 429/5xx backoff, `504 LLM_TIMEOUT`), offline `FakeLLMProvider` (`app/providers/llm.py`), and `docs/adr/0003-deepseek-llm-and-no-langchain.md`.
- Implemented versioned `reference_date` prompts (`app/generation/prompts.py`), priority-ordered context budget dropping oldest history first (`app/generation/context.py`), strict citation normalizer/validator (`app/generation/citations.py`, `SEC21`, `SEC55`), `RAGService` (`app/services/rag.py`), and `app.cli.query`.
- Drafted and mechanically froze 50 `dev` + 150 `test` single-turn questions, exact BGE-M3 chunk `gold_mapping.jsonl` (0 unmappable positives, 0 `fact_family` overlap), 60-query `generation_subset.json`, and 5 `dev` + 15 `test` multi-turn conversations (`data/benchmark/benchmark.lock.json`), plus `scripts/freeze_benchmark.py`, `scripts/run_dev_baseline.py`, `scripts/smoke_deepseek.py`, and `docs/implementation/phase-2.md`.

### Phase 3 — Milvus Retrieval Verification

- Verified four integration scenarios against Milvus 2.6.11 and matched all 750 chunk IDs and content hashes in an isolated `FLAT` collection.
- Recorded the fixed-configuration dev comparison in `docs/implementation/phase-3.md`. Tuning and sign-off await Phase 1 and Phase 2 human review.
- Added R4 (Dense + Reranker) and R5 (BM25 + Reranker), tested branch routing and ACL checks, and measured the matched R0–R5 dev baseline.
- Revised corpus policies and benchmark labels after automated pre-review. Rebuilt the BGE-M3 index and benchmark lock, repaired split overlap, and verified the updated R0 dev baseline. Human review remains pending.

### Phase 4 — Persistence, Shared Model Sidecar, Real `AuthorizationService` & PG Job Queue
- Added PostgreSQL 16 + Redis 7 Compose (`infra/compose/core.compose.yaml`), SQLAlchemy 2.0 ORM (`app/db/models.py`), deterministic advisory locks (`app/db/locks.py`), and Alembic initial schema (`0001_initial_schema`).
- Added shared local `model-service` sidecar (`app/model_service_main.py`, `ADR-0005`) with `interactive` > `ingest` priority scheduler and HTTP embedding/reranker clients (`app/providers/model_client.py`).
- Implemented UUID-keyed private storage (`app/storage/local.py`), PostgreSQL-backed `AuthorizationService` (`app/services/authz.py`), `PgChunkRepository` (`app/retrieval/pg_repository.py`), `DocumentService` (`app/services/documents.py`), `SKIP LOCKED` `IngestionWorker` with write fencing (`app/workers/worker.py`), bounded `Reconciler` (`app/workers/reconciler.py`, `ADR-0006`), and `cli/seed.py`, `cli/rebuild.py`, `cli/reconcile.py`.
- Implemented persistent `ChatService` with admission locking, deadline/completion fencing, `H0` multi-turn retrieval, `message_sources` provenance, and §10 HTTP routes (`app/api/v1/documents.py`, `app/api/v1/conversations.py`, `app/api/v1/health.py`).
- Remediated Phase 4 review blockers: generation-scoped Milvus `vector_id = UUID5(generation_id, str(chunk_id))`, `asyncio.shield` physical inference slot retention on cancellation, pre-LLM authz/active-gen checkpoint and full-turn deadline enforcement in `ChatService`, `can_manage_document` enforcement on `GET /jobs/{id}` and pending/non-ready isolation on document endpoints, and pre-chunking canonical `\x00` sanitization.

- Follow-up Phase 4 fixes: preserve database auth versions, recheck current database roles, bound blocking chat stages without blocking the event loop, respect resource-profile admission defaults, honor configured generation sweep margin, and keep integration schema isolation across rollback. Added real PG/Milvus upload/retry/cleanup/fencing races, multi-turn provenance/redaction and admission/deadline regressions. Corrected acceptance evidence: actual parser timeout/OOM containment and full-ingestion model-service latency remain unverified (`A04-10`, `A04-20`); PR stays Draft.

- Completed the remaining Phase 4 acceptance evidence: real parser child timeout/kill/reap and natural Linux RLIMIT_AS memory exhaustion, persisted worker failure/recovery cases, and 30 uncached real-model chat retrieval measurements during a complete 1,024-chunk ingestion (p95 6,274.2 ms). Added reproducible probes and immutable raw measurements with source/model hashes; native macOS memory-limit and sampled-RSS limitations remain explicit.

- Final Phase 4 pre-merge review: fixed original HTTP mappings on failed idempotent replay, bounded one-shot generation correction, explicit Milvus RPC timeouts, and pre-spooling ASGI/multipart upload caps with finalization deadline fences. Added targeted RED/GREEN regressions; preserved earlier real-model measurement hashes.

### Phase 5 — Authentication and backend administration

- Replaced HTTP dev-user authority with strict HS256 JWT and live session-family/auth-version checks; added pwdlib Argon2id, strict serialized refresh rotation, committed replay revocation, absolute family expiry and idempotent credential-priority logout.
- Added Origin-protected auth endpoints, scoped HttpOnly/Secure cookies, atomic Redis IP/account/family/user limits, live-session fences after document/chat lock waits and a unique active-family migration.
- Added serialized admin user/group/ACL operations, last-active-admin guards, all-family revocation, safe audit records and idempotent bootstrap. Manager-owned pending/failed metadata and document cursors now follow the HTTP contract.
- Added real PostgreSQL/Redis security races and HTTP canary/injection tests; preserved frozen evaluation data and Phase4 tests through a test-only principal adapter.
- Final PR #3 review: applied explicit proxy trust at API launch, removed raw Uvicorn URL/exception logging, mapped configured admin password violations to422, and preserved SEC30's503 through API provider selection. Added regression tests for each issue; PR remains unmerged.

Pre-merge audit: external627-file history archive is not tracked; official evaluator
uses standalone hash-pinned captures. Exhaustive87/225 test reconciliation and
restored safety coverage:62 evaluator cases and215 backend passes +1 opt-in skip.
See [pre-merge evidence](docs/results/phase7-premerge/README.md). Remote CI at the final SHA is required before merge;
no additional inference or experiment and no Phase8 work is authorized.
