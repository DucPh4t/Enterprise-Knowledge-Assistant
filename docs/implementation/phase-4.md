# Phase 4 — Persistence, Shared Model Sidecar, Real `AuthorizationService` & PG Job Queue

## 1. Summary

Phase 4 replaces the in-memory/file-backed MVP persistence with PostgreSQL 16 (`eka`), Redis 7, UUID-keyed private local storage, a shared loopback `model-service` sidecar (`ADR-0005`), PostgreSQL-backed `AuthorizationService`, `SKIP LOCKED` ingestion workers with conditional heartbeats and generation fencing (`ADR-0006`), bounded final-sweep reconciliation, `H0` multi-turn contextual retrieval, and §10 HTTP API routes.

### Review Blocker Remediations

- **Milvus generation isolation:** Primary key `vector_id` now uses `UUID5(generation_id, str(chunk_id))` (`generation_vector_id` in [milvus_store.py](../../backend/app/retrieval/milvus_store.py)) so upserts within a generation are idempotent and distinct generations never overwrite each other.
- **Physical inference slot retention:** [model_service_main.py](../../backend/app/model_service_main.py) (`PriorityInferenceScheduler.run`) wraps `asyncio.to_thread(...)` in an uncancelled task via `asyncio.shield`, retaining the physical concurrency slot until the worker thread exits even if the HTTP caller disconnects/cancels; `acquire` also cleans up cancelled waiters via `asyncio.shield`.
- **Chat pre-LLM authz checkpoint & full-turn deadline:** [chat.py](../../backend/app/services/chat.py) enforces the DB-anchored `req_deadline` across retrieval, reranking, pre-LLM checkpoint, `asyncio.wait_for(..., min(LLM_TIMEOUT_SECONDS, remaining))`, validation, and completion, and runs `_verify_pre_llm_checkpoint` (principal, `auth_version`, active generation, direct + history chunks) outside DB locks before LLM dispatch.
- **Job & document metadata isolation:** `GET /jobs/{job_id}` in [documents.py](../../backend/app/api/v1/documents.py) requires `can_manage_document` (returning `404 JOB_NOT_FOUND` otherwise); `GET /documents` and `GET /documents/{id}` hide pending initial uploads and non-ready replacement versions from non-managers.
- **Unified NUL sanitization:** [worker.py](../../backend/app/workers/worker.py) sanitizes `\x00` on `ParsedDocument` blocks/sections immediately after `parse_file_isolated(...)` before `chunk_document`, `text_hash`, embedding, PG `Chunk` persistence, and Milvus upsert, without mutating original binaries.

### Follow-up acceptance work (2026-12-09)

- Resolved principals carry the actual database `auth_version`. Chat compares the same snapshot during history loading, before LLM dispatch and before completion; stable version-2 users succeed and mid-turn changes fail closed.
- Blocking reservation, retrieval, hydration, reranking, context construction, authorization and completion work runs outside the API event loop. After reservation the monotonic budget is re-anchored to the current database clock, preserving the original absolute deadline. Generation and blocking stages consume the remaining budget.
- Timeout responses do not wait for failure persistence behind a late completion's admission lock. Conditional `pending -> failed` persistence starts immediately in a separate executor operation, retains a future and consumes/logs eventual failures. The existing database deadline/status fence rejects late completion. Lock and statement timeouts bound server-side DB operations; they do not bound connection establishment or pool checkout.
- Chat uses `effective_chat_max_inflight_global`, including the default `low_memory=1` / `full_stack=2` profile policy. Lock contention returns `409 RESOURCE_BUSY`; server statement cancellation returns `503 SERVICE_UNAVAILABLE`.
- Upload authorization consults the current database role after waiting for locks, including manager-to-employee revocation. Locked user rows are explicitly refreshed, including when the Session retains a preloaded ORM identity. Chunk hydration and document deletion/retry also use the current database role; inactive or demoted administrators cannot rely on an old Principal. Final generation cleanup uses the configured `generation_final_sweep_margin_seconds`.
- The integration fixture sets `search_path` outside a transaction, so the first rollback on a concurrent connection cannot revert test operations to `public`. A regression checks both connection isolation and rollback.
- Added real PG/Milvus interleavings for simultaneous uploads/retries, obsolete/permanent retry denial, foreground lock waits, background `SKIP LOCKED`, both finalize/orphan-cleanup orderings, authorization revocation, and fencing between the first 64 and remaining chunks of a 130-chunk replacement. Final cleanup preserves immutable PG history and every published generation's vectors.
- Added successful three-turn H0 coverage: follow-up evidence reuse, topic shift, database sequence order, uncited/transitive provenance and redaction after access to an inherited source is revoked. Admission coverage checks same-conversation, per-user and global limits, plus deletion during generation.

No corpus/benchmark files, human-review decisions or SPEC were changed. No corpus rebuild, benchmark retrieval/tuning, TEST evaluation or external LLM call was performed. Integration uploads are disposable fixtures in isolated schemas, collections and storage directories.

## 2. Measured Live Results

### 2.1 Migration & Idempotent Seed (`A04-1`)

Historical evidence retained from the initial implementation; migrations and the shared seed were not rerun during this remediation.

- `alembic upgrade head && alembic downgrade base && alembic upgrade head` against PostgreSQL 16 (`127.0.0.1:5432/eka`): `PASS` (exit code 0).
- `make seed` against live `model-service` + PostgreSQL + Milvus:
  - Seeded all `52` synthetic corpus versions (`42 READY`, `10 SUPERSEDED`, `893` chunks).
  - Second `make seed` run confirmed idempotency: `Seeded 0 new document versions.`

### 2.2 Shared `model-service` Single-Copy RAM & Priority Lanes (`A04-20`)

Measured against `uvicorn app.model_service_main:app_factory` (`127.0.0.1:8001`, `cpu`, `float32`, `batch_size=8`) under `26` concurrent `lane="ingest"` batches (`208` chunk embeddings) and `10` `lane="interactive"` embed + rerank requests:
- Single-copy RSS (`BAAI/bge-m3` only): `1548.4 MB`
- Single-copy RSS (`BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3`): `2692.3 MB`
- Interactive embed (`lane="interactive"`): `p50 = 199.3 ms`, `p95 = 206.8 ms`
- Interactive rerank (`lane="interactive"`, 5 passages): `p50 = 260.0 ms`, `p95 = 317.3 ms`
- Combined interactive embed + rerank: `p50 = 462.0 ms`, `p95 = 513.1 ms`

The workload above contains concurrent embedding batches, rather than a full parse-to-publish ingestion running alongside chat retrieval. It supports the reported RAM and lane measurements; the full-ingestion retrieval-latency portion of `A04-20` remains unverified. The sidecar was not running during the follow-up checks, so no real-model measurement was rerun.

## 3. Verification & Acceptance Matrix (`A04-1`–`A04-24`)

Validated implementation: `1c5be79`; the files used for these local checks match that commit.

- `make lint`: `PASS` (`ruff check`, `ruff format --check` on 84 files, `mypy app` strict on 68 source files).
- `make test` (`ALLOW_EXTERNAL_LLM=false`): `PASS` (`72 passed in 2.29s`).
- `make test-integration` (`ALLOW_EXTERNAL_LLM=false`, `-m "integration_core or milvus"`, isolated per-test PG schema + isolated Milvus collection): `PASS` (`48 passed in 510.20s`: 4 Milvus + 44 Phase 4 cases, including 23 explicit race cases).

| Gate | SPEC Requirement | Evidence | Status |
|---|---|---|---|
| `A04-1` | Migrations + seed + worker + model-service run | `alembic` round-trip + `make seed` x2 (`52` versions, `893` chunks) | PASS |
| `A04-2` | End-to-end ingestion & persisted chat | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-3` | Staging/failed/superseded excluded from retrieval/download | `test_failed_replacement_keeps_old_ready_and_retry_flow` verifies scope/download exclusion; `test_worker_is_fenced_between_milvus_batches_and_final_sweep_preserves_history` verifies real staging and superseded generation scope | PASS |
| `A04-4` | Retry idempotent, no duplicate chunks | `test_simultaneous_manual_retries_share_one_successor` simulates a lost Milvus acknowledgement, races manual retries and verifies identical PG chunks and fresh generation publication | PASS |
| `A04-5` | Failed replacement keeps old `READY` active | `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-6` | Delete during job cannot republish & nulls active_version_id | `test_worker_is_fenced_between_milvus_batches_and_final_sweep_preserves_history[document-deleted]` | PASS |
| `A04-7` | Stale lease reclaim & late-worker fencing (`SEC26`, `SEC56`) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-8` | Dev auth bypass blocked outside `development`/`test` | `test_dev_auth_bypass_blocked_in_production_and_when_disabled`, `test_http_routes_reject_missing_dev_auth_outside_dev_mode` | PASS |
| `A04-9` | Schema invariants, messages.seq/turn_index order & full provenance | ORM/migration invariants; `test_h0_followup_topic_shift_transitive_uncited_provenance_and_redaction` asserts database sequence order and complete three-turn provenance | PASS |
| `A04-10` | Subprocess parser timeout/OOM isolation | Existing isolated parser success and mocked timeout/error mapping are covered; actual timeout kill and OOM containment are not established by those tests | PARTIAL |
| `A04-11` | Concurrent uploads/retries & older/nonretriable rejection (SEC44–SEC46) | `test_simultaneous_version_finalization_has_one_pending_version`, `test_simultaneous_manual_retries_share_one_successor`, `test_manual_retry_rejects_obsolete_or_permanent_failure` | PASS |
| `A04-12` | Chat deadline expiry & fenced completion (SEC47, SEC58) | `test_blocking_models_do_not_block_event_loop_or_exceed_turn_deadline` covers retrieval, reranking and completion contention; `test_chat_pending_expiry_and_completion_fencing` covers stale pending expiry | PASS |
| `A04-13` | `upload_leases` & orphan cleanup safe (`SEC57`) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-14` | Readiness independent of DeepSeek API/external network | `test_health_ready_offline_and_liveness`, `test_health_ready_returns_503_normalized_error_when_infra_unavailable` | PASS |
| `A04-15` | User/global DB admission & soft-delete fencing (SEC48, SEC52) | `test_per_user_global_admission_and_delete_during_generation` covers explicit and default low-memory capacity, rejected admissions and deletion during an active generation | PASS |
| `A04-16` | Generation cleanup, late-write isolation, historical PG chunks intact | Two batch-fencing interleavings verify late writes, final sweep, immutable PG history and published vector sets; `test_generation_cleanup_preserves_live_staging_vectors` protects live staging | PASS |
| `A04-17` | Lock-order concurrency | Real `pg_blocking_pids` evidence in four foreground mutation cases, background `SKIP LOCKED`, storage finalize/cleanup races and chat admission contention | PASS |
| `A04-18` | Expired heartbeat and generation fencing (PG + Milvus) | Real between-batch expired-lease regression rejects heartbeat and stale publication, then a fresh generation publishes successfully | PASS |
| `A04-19` | Finalize/cleanup race & auth recheck | Both storage-lock orderings and live/expired leases; six revocation cases cover inactive user, group removal and role downgrade for new document/replacement | PASS |
| `A04-20` | Model-service bounds/physical concurrency, priority and p95 during full ingestion | Physical cancellation/queue tests and historical RAM/embedding-batch measurements pass; real chat retrieval p95 during a full ingestion remains outstanding | PARTIAL |
| `A04-21` | Separate request deadline & provenance union | Slow-stage deadline regressions and successful three-turn uncited/transitive provenance assertions | PASS |
| `A04-22` | H0 backend, active-generation scope, current ACL, topic shift, SEC78 | `test_h0_followup_topic_shift_transitive_uncited_provenance_and_redaction`, pre-LLM revocation and real staging/superseded scope assertions | PASS |
| `A04-23` | Public `turn_index` ordering; raw `seq` never exposed | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-24` | Bounded final generation sweep & write fencing before each Milvus batch | 130-chunk lease-loss/delete interleavings stop after the first 64 vectors; late write is removed by final sweep, configured margin is honored and tombstone/history/published vectors persist | PASS |

## 4. Remaining acceptance work

Phase 4 remains in progress and PR #2 remains Draft. The original six review blockers have regression coverage; this does not constitute complete Phase 4 acceptance.

- `A04-10`: demonstrate an actual parser-child timeout/termination and memory-exhaustion containment, including the platform limitation that `RLIMIT_AS` is applied only on Linux.
- `A04-20`: measure chat retrieval p95 with the real shared model sidecar while a complete ingestion job runs. Preserve the existing RAM/batch-lane measurements as separate evidence.

Do not merge or advance to Phase 5 until those acceptance portions are verified. No change to SPEC is required.
