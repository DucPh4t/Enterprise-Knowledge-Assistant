# Phase 4 Implementation Plan — Persistence, Shared Model Sidecar, Real `AuthorizationService` & PG Job Queue

- **Active Specification:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§3.0, §3.1, §6, §8.1, §8.4, §9.1, §10, §11 Phase 4, §14)
- **Base Commit (`main`):** `52653a6df13d8cc805e62e12adec211410db4080`
- **Branch:** `codex/phase4-persistence`

---

## 1. Dependency-Ordered Implementation Steps

1. **Step 1 — Infra, Dependencies, SQLAlchemy ORM & Alembic Migrations (`P4.01`, `P4.05`, `A04-1`, `A04-9`, `A04-23`):**
   - Add `sqlalchemy>=2.0`, `psycopg[binary]>=3.2`, `alembic>=1.14`, `redis>=5.2`, `python-multipart>=0.0.20` to `backend/pyproject.toml` and lock with `uv lock`.
   - Add `infra/compose/core.compose.yaml` (PostgreSQL 16 + Redis 7 on loopback `127.0.0.1:5432` / `127.0.0.1:6379`) and wire `make infra-up`, `make infra-down`, `make migrate`, `make seed`, `make model-service`, `make worker`, `make reconciler`, `make api`, `make test-integration-core`, `make test-integration`.
   - Implement `backend/app/db/session.py`, `backend/app/db/models.py`, and Alembic initial migration covering all §6 tables (`users`, `groups`, `user_groups`, `documents`, `document_acl`, `document_versions`, `upload_leases`, `chunks`, `ingestion_jobs`, `index_generations`, `refresh_sessions`, `conversations`, `messages`, `message_sources`, `feedback`, `audit_events`), `messages.seq` `BIGINT GENERATED ALWAYS AS IDENTITY`, `messages.turn_index`, partial unique indexes (`uq_doc_pending_version`, `uq_doc_ready_version`, `uq_version_live_job`, `uq_version_published_generation`, `uq_conversation_pending_assistant`, `refresh_sessions`, `index_generations`), and composite FKs (`documents(id, active_version_id)`, `document_versions(id, active_index_generation_id)`).
   - Implement `backend/app/cli/seed.py` (idempotent system `all` group + dev fixture principals + frozen corpus seeding via service/ingestion pipeline).

2. **Step 2 — Shared Model Sidecar (`P4.02`, `A04-20`, `ADR-0005`):**
   - Implement `backend/app/model_service_main.py` (`POST /internal/v1/embed`, `POST /internal/v1/rerank`, `GET /internal/health/live`, `GET /internal/metadata`) with loopback bind, `MODEL_BATCH_SIZE=8`, bounded body/queue, physical concurrency slot (`MODEL_INFERENCE_CONCURRENCY=1`), and two priority lanes (`interactive` always dequeued before `ingest`; `MODEL_SERVICE_MAX_QUEUE_WAIT_SECONDS` -> `503 MODEL_SERVICE_BUSY`).
   - Implement `HttpEmbeddingProvider` & `HttpRerankerProvider` in `backend/app/providers/model_client.py` conforming to `EmbeddingProvider` and `Reranker` protocols.
   - Author `docs/adr/0005-shared-model-inference-sidecar.md` and measure single-copy RAM + interactive p95 under concurrent full ingestion.

3. **Step 3 — Private Storage, Upload Leases, Real `AuthorizationService` & Dev Extractor (`P4.03A–C`, `A04-8`, `A04-13`, `A04-19`, `SEC18`, `SEC57`):**
   - Implement `LocalPrivateStorageProvider` (`backend/app/storage/local.py`) with atomic temp-stream write, SHA-256 verification, symlink-traversal guard, and private UUID keys.
   - Implement upload lease creation, bounded streaming, and storage-key advisory-lock finalization (`P4.03B`).
   - Implement real PostgreSQL-backed `AuthorizationService` (`backend/app/services/authz.py`) per §9.1 (`all` system group implicit union, `can_manage_document`, `404` anti-enumeration, `auth_version` / `is_active` checks) + Phase 4-only dev principal extractor (`ALLOW_DEV_AUTH_BYPASS=true` blocked outside `development`/`test`).

4. **Step 4 — PG Transactional Job Queue, Fencing, Worker & Reconciler (`P4.03D–I`, `A04-3`–`A04-7`, `A04-10`, `A04-11`, `A04-16`–`A04-19`, `A04-24`, `ADR-0006`):**
   - Implement global lock order (`backend/app/db/locks.py`) and `DocumentService` + `IngestionWorker` (`backend/app/workers/worker.py`) + `Reconciler` (`backend/app/workers/reconciler.py`) + `cli/rebuild.py`.
   - Enforce `FOR UPDATE SKIP LOCKED` candidate selection in background workers, `DB_LOCK_TIMEOUT_SECONDS` -> `409 RESOURCE_BUSY` in user-facing mutations, 15s conditional heartbeat, write fencing before every PG/Milvus batch, isolated `index_generations` namespace (`vector_id = UUID5(generation_id, str(chunk_id))`), manual retry (`POST /jobs/{id}/retry`), soft delete (`DELETE /documents/{id}`), bounded final generation sweep, and orphan file/lease cleanup.
   - Author `docs/adr/0006-postgresql-job-queue-and-generation-fencing.md`.

5. **Step 5 — Persistent Retrieval, `H0` Multi-Turn, Chat Reservation & HTTP API (`P4.04`, `A04-2`, `A04-12`, `A04-14`, `A04-15`, `A04-21`–`A04-23`, `SEC78`):**
   - Implement `PgChunkRepository` & `PgAccessPolicy` (`backend/app/retrieval/pg_repository.py`) replacing file-backed adapters in API runtime.
   - Implement `ConversationService` & `ChatService` (`backend/app/services/chat.py`) with chat-admission advisory lock, `CHAT_MAX_INFLIGHT_PER_USER=1`, `CHAT_MAX_INFLIGHT_GLOBAL`, `request_deadline_at` / `pending_expires_at` (`180+30s`), atomic `turn_index` + `seq` reservation, completion fencing, idempotency replay, **H0** contextual retrieval (§8.4: active-generation + current-ACL check, `HISTORY_CHUNK_REUSE_MAX=5`, transitive `message_sources` union), and read-time `visible`/`stale`/`redacted` projection.
   - Implement §10 HTTP routes (`/health/live`, `/health/ready`, `/documents*`, `/jobs*`, `/conversations*`, `/messages/{id}/feedback`, `/messages/{id}/sources/{label}`) with normalized error envelope and RFC 5987 downloads.

6. **Step 6 — Verification, Integration Tests & Documentation (`P4.06`, `A04-1`–`A04-24`, `SEC*`):**
   - Run `make lint`, `make test` (unit tests with `FakeLLMProvider`), `make test-integration-core` (real PG/Redis), `make test-integration` (real PG/Redis/Milvus), `A04-20` interactive-lane latency measurement under full ingestion.
   - Write `docs/implementation/phase-4.md`, update `docs/STATUS.md` and `CHANGELOG.md`, commit, push, and open Draft PR.

---

## 2. Requirement-to-Component & Test Matrix

| Spec ID | Requirement | Target Module(s) | Verification / Test |
|---|---|---|---|
| `P4.01` / `A04-1,9,23` | PG schema, Alembic, seed, `seq`/`turn_index`, provenance | `app/db/models.py`, `alembic/`, `app/cli/seed.py` | `make migrate`, `make seed`, `test_phase4_schema_and_chat.py` |
| `P4.02` / `A04-20` | Shared `model-service`, interactive priority, RAM footprint | `app/model_service_main.py`, `app/providers/model_client.py`, `docs/adr/0005-*.md` | `test_model_service.py` + live RAM/p95 measurement |
| `P4.03A–B` / `A04-13,19` | Private storage, upload leases, orphan cleanup | `app/storage/local.py`, `app/services/documents.py` | `test_phase4_ingestion_pg.py` (`SEC57`) |
| `P4.03C` / `A04-8` | Real `AuthorizationService`, dev bypass guard | `app/services/authz.py`, `app/api/deps.py` | `test_authz_and_dev_bypass.py` (`SEC18`) |
| `P4.03D–I` / `A04-3..7,10,11,16..19,24` | Lock order, `SKIP LOCKED`, heartbeat, fencing, publish, retry, reconcile | `app/workers/worker.py`, `app/workers/reconciler.py`, `docs/adr/0006-*.md` | `test_phase4_worker_fencing.py`, `test_phase4_integration.py` (`SEC26,44–46,56`) |
| `P4.04` / `A04-2,12,14,15,21,22` | API routes, `/health/ready`, chat deadline/fencing, `H0` multi-turn | `app/api/v1/`, `app/services/chat.py`, `app/retrieval/pg_repository.py` | `test_phase4_chat_h0.py`, `test_phase4_integration.py` (`SEC47,48,52,58,78`) |
