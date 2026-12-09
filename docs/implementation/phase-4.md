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

The initial workload above contains concurrent embedding batches. It is retained as separate historical RAM/lane evidence; the full-ingestion acceptance measurement follows.

### 2.3 Real chat retrieval during complete ingestion (`A04-20`)

On 2026-12-09, a dedicated loopback sidecar ran cached BGE-M3 revision `5617a9f61b028005a4858fdac845db406aefb181` and BGE-Reranker-v2-m3 revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e` offline. Hardware: Apple M4, 10 logical CPUs, 16 GiB host RAM, Docker VM 8,217,448,448 bytes. The sidecar used CPU float32, two OMP/MKL threads, one inference slot and batches of eight. Runtime flags, package versions and cached weight SHA-256 values are recorded in the verification supplement.

- Actual `ChatService.post_message` R3 path, with five warm-ups followed by 30 distinct uncached requests at chat concurrency one. Independent conversations keep history length constant. Fixed settings: dense/sparse top-k 30, fusion 20, RRF k 60, context top-k 5; no configuration selection or benchmark questions.
- A real worker parsed and chunked a disposable 1,024-section Markdown upload, embedded every chunk through the same HTTP sidecar, persisted immutable PG chunks, wrote all fenced Milvus batches and published the generation. Final state: job `SUCCEEDED`, version `READY`, generation `PUBLISHED`; 1,024 background + 24 initial fixture vectors.
- Every measured chat started and completed while the job was `RUNNING`. Independent timestamp validation also confirms **30/30 whole turns inside the actual background embedding window**, rather than just a pending job or publication period.
- Local retrieval duration is measured from chat admission through the completed pre-LLM context/authorization checkpoint. **p50 4,605.6 ms; p95 6,274.2 ms; max 6,327.1 ms**. Conversation creation and external generation are excluded. The actual existing chat path performs both retriever and context reranking; the probe preserves that behavior.
- Maximum sidecar RSS sampled after each chat: **2,509.0 MiB**. This is sampled resident memory, not a continuous process peak or an estimate of model weight size. The 30-query p95 is descriptive for this machine/workload; `A04-20` requires measurement/reporting and defines no numerical latency SLO.
- Fake LLM completes the local persistence path without any external LLM call. Corpus/benchmark splits are not read. Isolation uses fresh generated schema/collection names and a pytest temporary storage directory. Fixture teardown attempts to drop only its own schema/collection; the dedicated sidecar was stopped after completion. The measurement artifact does not certify removal of every temporary file.

Raw artifact: [phase4-model-latency.json](../results/phase4-model-latency.json), SHA-256 `95fb665ff3c2a0d5ef41954bfb2a28609522ee77c08ed6d3b041370ca005253d`. Independent verification: [phase4-model-verification.json](../results/phase4-model-verification.json). The artifact records base commit `5cebdd7`, `git_dirty=true`, all 68 app source hashes and the unchanged measurement harness hash; all hashes were checked against the measurement version `315a1df`. Later pre-merge HTTP and RPC boundary fixes are recorded below; the measured artifact and its hashes remain unchanged.

Repeat with a dedicated offline sidecar started using the recorded launch/flags, then from `backend`:

```sh
ALLOW_EXTERNAL_LLM=false HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  EKA_ACCEPTANCE_MODEL_PID=<dedicated-sidecar-pid> \
  .venv/bin/python -m pytest -s -m real_models -p no:cacheprovider \
  tests/acceptance/test_phase4_model_latency.py
```

This opt-in real-model test is outside the regular integration directory and is not added to model-free CI.

### 2.4 Real parser timeout and memory containment (`A04-10`)

[phase4-parser-acceptance.json](../results/phase4-parser-acceptance.json) records actual OS-level child behavior and production source hashes:

- Timeout: a test-only observer stops the real parser at function entry with `SIGSTOP`. The unmodified production runner reaches its two-second timeout, kills/reaps the child and returns nonretriable `PARSE_TIMEOUT` (422). PID absence and a subsequent successful parse are asserted on macOS and Linux.
- Linux memory: a natural 2.4 MB valid UTF-8 file with 200,000 blocks exceeds the configured **128 MiB `RLIMIT_AS`** in the unmodified parser. The child exits with actual `MemoryError`, the parent safely returns nonretriable `PARSE_FAILED` (422), the child is absent and the next parse succeeds. An independent real-child repeat captures the diagnostic even when memory exhaustion prevents error-envelope serialization.
- The disposable Linux container used a pinned Python image, pinned parser dependencies, one CPU, a 512 MiB container cap, no host mounts and no cgroup OOM kill; it was removed. Native macOS intentionally skips address-space enforcement. The production default remains 512 MiB; the lower probe limit demonstrates the configurable OS boundary without changing defaults.
- Separate real PG/Milvus worker cases inject a hang and a crash on macOS, establishing both persisted error paths: `FAILED` job/version, `ABANDONED` generation, no published chunks/active version, manual retry 409 and next healthy upload `READY`. These crash cases are not presented as a Linux worker OOM end-to-end test.

Reproduce Linux isolation from the repository root:

```sh
python3 scripts/verify_parser_isolation_linux.py --output /tmp/parser-linux.json
```

Linux isolation run: **2 passed**. Native unit suite: **73 passed, 1 Linux-only skip**. The two worker error-path integration cases also passed on the live isolated PG/Milvus fixtures.

## 3. Verification & Acceptance Matrix (`A04-1`–`A04-24`)

The model/parser measurement snapshot is `315a1df`, with app implementation from `5cebdd7`. Final pre-merge review additionally corrected public error replay/retry, bounded Milvus RPCs and the upload boundary. Their focused RED/GREEN regressions and final validation supplement the preserved measurement artifacts.

The final local commands used `UV_NO_SYNC=1` to reuse the installed locked environment; no dependency changes were made.

- `make lint`: `PASS` (`ruff check`, `ruff format --check` on 93 files, `mypy app` strict on 69 source files).
- `make test` (`ALLOW_EXTERNAL_LLM=false`): `PASS` (`88 passed, 1 Linux-only skip in 5.44s`).
- `make test-integration` (`ALLOW_EXTERNAL_LLM=false`, `-m "integration_core or milvus"`, isolated per-test PG schema + isolated Milvus collection): `PASS` (`56 passed`, including six HTTP failure/retry regressions); four additional final upload deadline PG/filesystem cases passed separately. Earlier full 50-case run is retained in history.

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
| `A04-10` | Subprocess parser timeout/OOM isolation | Real child timeout/kill/reap on macOS/Linux; natural Linux RLIMIT_AS memory exhaustion, safe error mapping/recovery; persisted worker timeout/crash cases; §2.4 and raw evidence | PASS |
| `A04-11` | Concurrent uploads/retries & older/nonretriable rejection (SEC44–SEC46) | `test_simultaneous_version_finalization_has_one_pending_version`, `test_simultaneous_manual_retries_share_one_successor`, `test_manual_retry_rejects_obsolete_or_permanent_failure` | PASS |
| `A04-12` | Chat deadline expiry & fenced completion (SEC47, SEC58) | `test_blocking_models_do_not_block_event_loop_or_exceed_turn_deadline` covers retrieval, reranking and completion contention; `test_chat_pending_expiry_and_completion_fencing` covers stale pending expiry | PASS |
| `A04-13` | `upload_leases` & orphan cleanup safe (`SEC57`) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-14` | Readiness independent of DeepSeek API/external network | `test_health_ready_offline_and_liveness`, `test_health_ready_returns_503_normalized_error_when_infra_unavailable` | PASS |
| `A04-15` | User/global DB admission & soft-delete fencing (SEC48, SEC52) | `test_per_user_global_admission_and_delete_during_generation` covers explicit and default low-memory capacity, rejected admissions and deletion during an active generation | PASS |
| `A04-16` | Generation cleanup, late-write isolation, historical PG chunks intact | Two batch-fencing interleavings verify late writes, final sweep, immutable PG history and published vector sets; `test_generation_cleanup_preserves_live_staging_vectors` protects live staging | PASS |
| `A04-17` | Lock-order concurrency | Real `pg_blocking_pids` evidence in four foreground mutation cases, background `SKIP LOCKED`, storage finalize/cleanup races and chat admission contention | PASS |
| `A04-18` | Expired heartbeat and generation fencing (PG + Milvus) | Real between-batch expired-lease regression rejects heartbeat and stale publication, then a fresh generation publishes successfully | PASS |
| `A04-19` | Finalize/cleanup race & auth recheck | Both storage-lock orderings and live/expired leases; six revocation cases cover inactive user, group removal and role downgrade for new document/replacement | PASS |
| `A04-20` | Model-service bounds/physical concurrency, priority and p95 during full ingestion | Physical cancellation/queue tests; real shared-model full-ingestion 30-query measurement and overlap/hash verification (§2.3); p95 6,274.2 ms | PASS |
| `A04-21` | Separate request deadline & provenance union | Slow-stage deadline regressions and successful three-turn uncited/transitive provenance assertions | PASS |
| `A04-22` | H0 backend, active-generation scope, current ACL, topic shift, SEC78 | `test_h0_followup_topic_shift_transitive_uncited_provenance_and_redaction`, pre-LLM revocation and real staging/superseded scope assertions | PASS |
| `A04-23` | Public `turn_index` ordering; raw `seq` never exposed | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-24` | Bounded final generation sweep & write fencing before each Milvus batch | 130-chunk lease-loss/delete interleavings stop after the first 64 vectors; late write is removed by final sweep, configured margin is honored and tombstone/history/published vectors persist | PASS |

## 4. Acceptance status

All `A04-1`–`A04-24` have recorded acceptance evidence. The two previously partial portions are covered by the real parser and full-ingestion measurements above. Final regression verification passed. Pre-merge review fixes: failed replay uses the original public HTTP mapping and message ID; malformed generation gets one bounded correction retry and final 502; Milvus upsert/flush/delete explicitly receive the configured RPC timeout; upload ASGI byte caps and multipart limits run before spooling, with deadline checks before promotion and commit. Ten real-ASGI cases, four real-PG upload deadline fences, six HTTP replay/retry cases and five RPC-forwarding cases passed. Whole SDK flush duration is finite but may exceed one per-RPC timeout. Upload timeout maps to existing `409 RESOURCE_BUSY`; synchronous calls cannot be preempted mid-call, so finalization uses explicit deadline fences. Rollback after file promotion can leave an unreferenced orphan for the existing reconciler. Acceptance probes and raw evidence are committed in `f3822aa`; PR #2 remains Draft for final review. No merge or Phase 5 work is performed here.

Corpora, benchmark locks/labels, review_log and SPEC are unchanged. The acceptance artifacts contain disposable synthetic fixtures and runtime measurements only.

CI portability follow-up: actual memory-exhaustion testing is opt-in via `EKA_PARSER_MEMORY_PROBE=1` in the pinned Linux container script. The generic GitHub uv CPython runner timed out during the diagnostic repeat under constrained address space; ordinary unit CI skips that environment-sensitive memory probe while retaining actual child timeout coverage. Pinned Linux timeout/OOM acceptance evidence remains unchanged.
