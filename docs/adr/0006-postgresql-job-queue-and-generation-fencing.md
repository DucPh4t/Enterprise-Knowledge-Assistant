# ADR-0006: PostgreSQL Transactional Job Queue (`SKIP LOCKED`) & Generation Fencing

- **Status:** Accepted (Phase 4, `P4.03`, `A04-7`, `A04-17`–`A04-19`, `A04-24`)
- **Date:** 2026-12-09

## Context

Background ingestion workers parse untrusted files, call `model-service`, persist immutable chunks to PostgreSQL, and upsert vectors into Milvus. Concurrent uploads, retries, soft-deletes, and worker lease expirations must never corrupt active retrieval or overwrite published chunks.

## Decision

1. **Global Lock Order (§6.1):** All mutations acquire locks strictly in order: admin-membership advisory lock → storage-key advisory lock → chat-admission advisory lock → user rows (UUID asc) → conversation → document → versions (UUID asc) → jobs → generations → messages.
2. **Background vs. User-Facing Locking:** Background workers (`claim_next_job`, `reclaim_expired_jobs`) select candidate IDs without locks and acquire `Document FOR UPDATE SKIP LOCKED`. User-facing mutations wait up to `DB_LOCK_TIMEOUT_SECONDS` and raise `409 RESOURCE_BUSY`.
3. **Attempt-Scoped Generation Fencing:** Every claimed job creates an independent `index_generations` UUID (`STAGING`), writes Milvus vectors with `vector_id = UUID5(generation_id, str(chunk_id))`, runs a conditional heartbeat (`WHERE id=:job AND status='RUNNING' AND lease_token=:t AND lease_expires_at > clock_timestamp()`) before every PG/Milvus write batch, and atomically publishes `(document, version, generation, job)` in one PG transaction.
4. **Bounded Cleanup:** Retired `ABANDONED` generations are deleted by `index_generation_id` immediately and once more after the final sweep horizon (`final_swept_at`), keeping tombstones without infinite rescanning.

## Consequences

- Late or partitioned workers cannot publish into active `READY` pointers or contaminate active Milvus generations.
- Historical PG `chunks` remain immutable for audit and conversation provenance.
