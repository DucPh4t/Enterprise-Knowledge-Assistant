# Phase 4 — Persistence, Shared Model Sidecar, Real `AuthorizationService` & PG Job Queue

## 1. Summary

Phase 4 replaces the in-memory/file-backed MVP persistence with PostgreSQL 16 (`eka`), Redis 7, UUID-keyed private local storage, a shared loopback `model-service` sidecar (`ADR-0005`), PostgreSQL-backed `AuthorizationService`, `SKIP LOCKED` ingestion workers with conditional heartbeats and generation fencing (`ADR-0006`), bounded final-sweep reconciliation, `H0` multi-turn contextual retrieval, and §10 HTTP API routes.

### Review Blocker Remediations
- **Milvus generation isolation:** Primary key `vector_id` now uses `UUID5(generation_id, str(chunk_id))` (`generation_vector_id` in [milvus_store.py](../../backend/app/retrieval/milvus_store.py)) so upserts within a generation are idempotent and distinct generations never overwrite each other.
- **Physical inference slot retention:** [model_service_main.py](../../backend/app/model_service_main.py) (`PriorityInferenceScheduler.run`) wraps `asyncio.to_thread(...)` in an uncancelled task via `asyncio.shield`, retaining the physical concurrency slot until the worker thread exits even if the HTTP caller disconnects/cancels; `acquire` also cleans up cancelled waiters via `asyncio.shield`.
- **Chat pre-LLM authz checkpoint & full-turn deadline:** [chat.py](../../backend/app/services/chat.py) enforces the DB-anchored `req_deadline` across retrieval, reranking, pre-LLM checkpoint, `asyncio.wait_for(..., min(LLM_TIMEOUT_SECONDS, remaining))`, validation, and completion, and runs `_verify_pre_llm_checkpoint` (principal, `auth_version`, active generation, direct + history chunks) outside DB locks before LLM dispatch.
- **Job & document metadata isolation:** `GET /jobs/{job_id}` in [documents.py](../../backend/app/api/v1/documents.py) requires `can_manage_document` (returning `404 JOB_NOT_FOUND` otherwise); `GET /documents` and `GET /documents/{id}` hide pending initial uploads and non-ready replacement versions from non-managers.
- **Unified NUL sanitization:** [worker.py](../../backend/app/workers/worker.py) sanitizes `\x00` on `ParsedDocument` blocks/sections immediately after `parse_file_isolated(...)` before `chunk_document`, `text_hash`, embedding, PG `Chunk` persistence, and Milvus upsert, without mutating original binaries.

## 2. Measured Live Results

### 2.1 Migration & Idempotent Seed (`A04-1`)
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

## 3. Verification & Acceptance Matrix (`A04-1`–`A04-24`)

- `make lint`: `PASS` (`ruff check`, `ruff format --check` on 81 files, `mypy app` strict on 68 source files).
- `make test` (`ALLOW_EXTERNAL_LLM=false`): `PASS` (`71 passed`).
- `make test-integration` (`ALLOW_EXTERNAL_LLM=false`, `-m "integration_core or milvus"`, isolated per-test PG schema + isolated Milvus collection): `PASS` (`12 passed`).

| Gate | SPEC Requirement | Evidence | Status |
|---|---|---|---|
| `A04-1` | Migrations + seed + worker + model-service run | `alembic` round-trip + `make seed` x2 (`52` versions, `893` chunks) | PASS |
| `A04-2` | End-to-end ingestion & persisted chat | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-3` | Staging/failed/superseded excluded from retrieval/download | `test_end_to_end_upload_worker_download_chat_and_acl`, `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-4` | Retry idempotent, no duplicate chunks | `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-5` | Failed replacement keeps old `READY` active | `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-6` | Delete during job cannot republish & nulls `active_version_id` | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-7` | Stale lease reclaim & late-worker fencing (`SEC26`, `SEC56`) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-8` | Dev auth bypass blocked outside `development`/`test` | `test_dev_auth_bypass_blocked_in_production_and_when_disabled`, `test_http_routes_reject_missing_dev_auth_outside_dev_mode` | PASS |
| `A04-9` | Schema invariants, `messages.seq`/`turn_index` order & provenance | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-10` | Subprocess parser timeout/OOM isolation | Phase 1 `test_subprocess_runner` + `worker.py` `parse_file_isolated` | PASS |
| `A04-11` | Concurrent uploads/retries & older/nonretriable rejection (`SEC44`–`SEC46`) | Sequential `VERSION_IN_PROGRESS` / `JOB_NOT_RETRIABLE` verified in `test_failed_replacement_keeps_old_ready_and_retry_flow`; parallel multi-request race stress test not yet run | PARTIAL |
| `A04-12` | Chat deadline expiry & fenced completion (`SEC47`, `SEC58`) | `test_chat_pending_expiry_and_completion_fencing`, `test_chat_revoke_between_history_load_and_llm_dispatch_and_deadline_expiry` | PASS |
| `A04-13` | `upload_leases` & orphan cleanup safe (`SEC57`) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-14` | Readiness independent of DeepSeek API/external network | `test_health_ready_offline_and_liveness`, `test_health_ready_returns_503_normalized_error_when_infra_unavailable` | PASS |
| `A04-15` | User/global DB admission & soft-delete fencing (`SEC48`, `SEC52`) | `test_chat_pending_expiry_and_completion_fencing` | PASS |
| `A04-16` | Generation cleanup incl. failed/abandoned, late-write isolation, PG chunks intact | `test_milvus_two_generations_and_late_write_isolation`, `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-17` | Lock-order concurrency | Lock order enforced in `locks.py`/`documents.py`/`worker.py`/`chat.py`; parallel lock-contention stress test not yet run | PARTIAL |
| `A04-18` | Expired heartbeat & generation fencing (PG + Milvus) | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup`, `test_milvus_two_generations_and_late_write_isolation` | PASS |
| `A04-19` | Finalize/cleanup race & auth recheck | `acquire_storage_key_lock` + `test_chat_revoke_between_history_load_and_llm_dispatch_and_deadline_expiry` | PASS |
| `A04-20` | Model-service bounds/physical concurrency & interactive priority | `test_model_service_physical_slot_retained_on_caller_cancellation`, `test_model_service_priority_queue_dequeues_interactive_before_ingest`, live RSS `2692.3 MB` & interactive `p95=513.1 ms` | PASS |
| `A04-21` | Separate request deadline & provenance union | `test_chat_revoke_between_history_load_and_llm_dispatch_and_deadline_expiry`, `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-22` | H0 backend (active-gen scope, current-ACL recheck, topic-shift, `SEC78`) | `test_end_to_end_upload_worker_download_chat_and_acl`, `test_chat_revoke_between_history_load_and_llm_dispatch_and_deadline_expiry` | PASS |
| `A04-23` | Public `turn_index` ordering; raw `seq` never exposed | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-24` | Bounded final generation sweep & write fencing before each Milvus batch | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup`, `test_nul_sanitization_hash_and_retry_consistency` | PASS |
