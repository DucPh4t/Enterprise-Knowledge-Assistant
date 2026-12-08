# ADR-0001: Source of Truth, Private Storage, and Modular Monolith Boundaries

- **Status:** Accepted (Phase 0)
- **Date:** 2026-12-08
- **Spec Reference:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` §2.1 (ADR-001), §3.0, §6

## Context

Enterprise Knowledge Assistant (EKA) handles multi-group document access control (ACL), document versioning, ingestion lifecycle jobs, and provenance-tracked chat history. Relying on a vector database as the source of truth for permissions or document text creates stale-access risks, revocation races, and rebuild fragility.

## Decision

1. **PostgreSQL as the single authoritative source of truth:** Users, refresh sessions, groups, documents, versions, document ACLs, chunks, upload leases, ingestion jobs, index generations, conversations, messages, `message_sources` provenance, feedback, and audit events live in PostgreSQL.
2. **Milvus as a rebuildable, generation-scoped index:** Milvus stores attempt-scoped vector generations (`index_generation_id`) and returns only IDs/scores; authoritative chunk text and permissions are always rechecked in PostgreSQL before reranking, LLM dispatch, or delivery.
3. **Private UUID-addressed binary storage:** Uploaded files are stored under private `STORAGE_ROOT` (repo-relative `./.local/storage/documents` on host, `/data/documents` volume in Docker Compose) addressed strictly by server-generated UUIDs. Original user filenames are never used as filesystem paths and no static folder is exposed.
4. **Modular monolith + dedicated internal boundaries:** FastAPI API, shared local `model-service` sidecar (Phase 4+), PostgreSQL `SKIP LOCKED` ingestion worker, and maintenance reconciler share typed domain schemas and `AuthorizationService` without leaking business logic into API routers or React components.

## Consequences

- ACL changes never require re-embedding documents.
- Vector index corruption or model upgrades can be recovered deterministically from PostgreSQL (`cli/rebuild.py`).
- Host development never touches `/data` on macOS read-only root filesystems.
