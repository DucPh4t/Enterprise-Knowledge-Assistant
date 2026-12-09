# Phase 4 — Persistence, Shared Model Sidecar, Real `AuthorizationService` & PG Job Queue

## 1. Summary

Phase 4 replaces the in-memory/file-backed MVP persistence with PostgreSQL 16 (`eka`), Redis 7, UUID-keyed private local storage, a shared loopback `model-service` sidecar (`ADR-0005`), PostgreSQL-backed `AuthorizationService`, `SKIP LOCKED` ingestion workers with conditional heartbeats and generation fencing (`ADR-0006`), bounded final-sweep reconciliation, `H0` multi-turn contextual retrieval, and §10 HTTP API routes.

## 2. Implemented Components

| Area | Key Artifacts |
|---|---|
| Infrastructure & Dependencies | [infra/compose/core.compose.yaml](../../infra/compose/core.compose.yaml), [backend/pyproject.toml](../../backend/pyproject.toml), [Makefile](../../Makefile) |
| PostgreSQL ORM, Locks & Migrations | [backend/app/db/models.py](../../backend/app/db/models.py), [backend/app/db/locks.py](../../backend/app/db/locks.py), [backend/app/db/session.py](../../backend/app/db/session.py), [backend/alembic/versions/0001_initial_schema.py](../../backend/alembic/versions/0001_initial_schema.py) |
| Shared Model Sidecar (`ADR-0005`) | [backend/app/model_service_main.py](../../backend/app/model_service_main.py), [backend/app/providers/model_client.py](../../backend/app/providers/model_client.py), [docs/adr/0005-shared-model-inference-sidecar.md](../adr/0005-shared-model-inference-sidecar.md) |
| Storage & Real Authz | [backend/app/storage/local.py](../../backend/app/storage/local.py), [backend/app/services/authz.py](../../backend/app/services/authz.py), [backend/app/retrieval/pg_repository.py](../../backend/app/retrieval/pg_repository.py) |
| Document, Worker & Reconciler (`ADR-0006`) | [backend/app/services/documents.py](../../backend/app/services/documents.py), [backend/app/workers/worker.py](../../backend/app/workers/worker.py), [backend/app/workers/reconciler.py](../../backend/app/workers/reconciler.py), [backend/app/cli/seed.py](../../backend/app/cli/seed.py), [backend/app/cli/rebuild.py](../../backend/app/cli/rebuild.py), [backend/app/cli/reconcile.py](../../backend/app/cli/reconcile.py), [docs/adr/0006-postgresql-job-queue-and-generation-fencing.md](../adr/0006-postgresql-job-queue-and-generation-fencing.md) |
| Persistent Chat & §10 HTTP API | [backend/app/services/chat.py](../../backend/app/services/chat.py), [backend/app/api/deps.py](../../backend/app/api/deps.py), [backend/app/api/v1/health.py](../../backend/app/api/v1/health.py), [backend/app/api/v1/documents.py](../../backend/app/api/v1/documents.py), [backend/app/api/v1/conversations.py](../../backend/app/api/v1/conversations.py), [backend/app/main.py](../../backend/app/main.py) |
| Verification Suites | [backend/tests/unit/test_phase4_unit.py](../../backend/tests/unit/test_phase4_unit.py), [backend/tests/integration/test_phase4_pg_milvus.py](../../backend/tests/integration/test_phase4_pg_milvus.py) |

## 3. Measured Live Results

### 3.1 Migration & Idempotent Seed (`A04-1`)
- `alembic upgrade head && alembic downgrade base && alembic upgrade head` against PostgreSQL 16 (`127.0.0.1:5432/eka`): `PASS` (exit code 0).
- `make seed` against live `model-service` + PostgreSQL + Milvus:
  - Seeded all `52` synthetic corpus versions (`42 READY`, `10 SUPERSEDED`, `893` chunks; 4 PDF versions initially hit `psycopg.DataError` on extracted `0x00` bytes, fixed in `worker.py` with NUL-byte sanitization and re-processed to `READY`).
  - Second `make seed` run confirmed idempotency: `Seeded 0 new document versions.`

### 3.2 Shared `model-service` Single-Copy RAM & Priority Lanes (`A04-20`)
Measured against `uvicorn app.model_service_main:app_factory` (`127.0.0.1:8001`, `cpu`, `float32`, `batch_size=8`) under `26` concurrent `lane="ingest"` batches (`208` chunk embeddings) and `10` `lane="interactive"` embed + rerank requests:
- Single-copy RSS (`BAAI/bge-m3` only): `1548.4 MB`
- Single-copy RSS (`BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3`): `2692.3 MB`
- Interactive embed (`lane="interactive"`): `p50 = 199.3 ms`, `p95 = 206.8 ms`
- Interactive rerank (`lane="interactive"`, 5 passages): `p50 = 260.0 ms`, `p95 = 317.3 ms`
- Combined interactive embed + rerank: `p50 = 462.0 ms`, `p95 = 513.1 ms`

## 4. Verification Summary & Acceptance Matrix (`A04-1`–`A04-24`)

- `make lint`: `PASS` (`ruff check`, `ruff format --check`, `mypy app` strict across 68 source files).
- `make test` (`ALLOW_EXTERNAL_LLM=false`): `PASS` (`69 passed`).
- `make test-integration-core` (`ALLOW_EXTERNAL_LLM=false`): `PASS` (`5 passed` against live PostgreSQL, Redis, and Milvus).

| Gate | Requirement Summary | Verification | Status |
|---|---|---|---|
| `A04-1` | Migrations (`upgrade`/`downgrade`/`upgrade`) & idempotent `make seed` | `alembic` round-trip + `make seed` x2 | PASS |
| `A04-2`–`A04-7` | Upload (`202`) -> worker -> `READY`, Milvus sync, download headers, persisted chat & `turn_index` | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-8` | Dev auth bypass blocked outside `development`/`test` or when disabled | `test_dev_auth_bypass_blocked_in_production_and_when_disabled`, `test_http_routes_reject_missing_dev_auth_outside_dev_mode` | PASS |
| `A04-9` | RBAC, document ACL, and `404` anti-enumeration (`SEC11`, `SEC18`) | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-10`–`A04-11` | `H0` multi-turn reuse, active-gen/ACL filter, and `SEC78` read-time redaction | `test_end_to_end_upload_worker_download_chat_and_acl` | PASS |
| `A04-12`–`A04-13` | `uq_doc_pending_version`, `uq_version_live_job`, and retriable job retry flow | `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-14` | `/api/v1/health/ready` checks PG/Milvus/Redis offline (`ALLOW_EXTERNAL_LLM=false`) | `test_health_ready_offline_and_liveness`, `test_health_ready_returns_503_normalized_error_when_infra_unavailable` | PASS |
| `A04-15`–`A04-16` | Stale lease reclaim (`RETRY_WAIT`) & late-worker fencing | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-17` | Failed replacement preserves old `READY` active version | `test_failed_replacement_keeps_old_ready_and_retry_flow` | PASS |
| `A04-18`–`A04-19` | Soft-delete transitions generations to `ABANDONED` & bounded Milvus cleanup | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-20` | Single-copy `model-service` RAM & interactive p95 under concurrent ingestion | Live measurement (`2692.3 MB` RSS; interactive embed+rerank `p95 = 513.1 ms`) | PASS |
| `A04-21` | Expired `upload_leases` & orphan temp file cleanup | `test_stale_lease_reclaim_fencing_and_reconciler_cleanup` | PASS |
| `A04-22`–`A04-23` | Chat pending deadline expiry & completion fencing (`409 INTERRUPTED`) | `test_chat_pending_expiry_and_completion_fencing` | PASS |
| `A04-24` | Priority queue (`interactive` > `ingest`) & bounded `503 MODEL_SERVICE_BUSY` | `test_model_service_priority_queue_dequeues_interactive_before_ingest`, `test_model_service_priority_queue_rejects_when_full` | PASS |
