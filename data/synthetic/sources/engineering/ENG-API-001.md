---
fixture_id: ENG-API-001
title: "Internal REST API Design, Versioning and Rate Limiting Standard"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-API-001: Internal REST API Design, Versioning and Rate Limiting Standard

**Document Code:** ENG-API-001  
**Owner:** Core Backend Architecture Guild (EKA Tech)  
**Scope:** All internal and partner-facing HTTP/JSON REST APIs exposed through the EKA API Gateway (`api.internal.eka.tech` and `api.eka.tech`), including FastAPI backend services, ingestion control planes, and admin endpoints.  
**Related Policies:** ENG-GIT-001 (Git Branching, Code Review and CI Standards), ENG-OBS-001 (Monitoring, Logging and Alerting Standard), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook).

## 1. Purpose and Design Philosophy

This standard establishes uniform conventions for URL versioning, cursor-based pagination, idempotent write operations, endpoint deprecation lifecycles, structured error payloads, and rate limiting across all EKA Tech REST services. Consistent API contracts eliminate client-side parsing hacks, allow Envoy gateway policies to apply uniformly across microservices, and guarantee safe retries during transient network blips or canary rollouts (`ENG-DEP-002`).

Every service MUST publish an OpenAPI 3.1 schema validated in CI (`eka-api lint --spec openapi.yaml`). Pull requests that introduce breaking schema changes without a major version bump are rejected automatically by `oasdiff` (`API-VER-409`).

## 2. URL Path Versioning and Lifecycle Governance

### 2.1 URL Versioning Standard (`/api/v1`)

All EKA Tech HTTP REST endpoints MUST use explicit **URL path versioning** prefixed with `/api/v<major>`, starting at **`/api/v1`** (for example, `GET /api/v1/documents`, `POST /api/v1/queries`). Header-based versioning (`Accept: application/vnd.eka.v1+json`) and query-string versioning (`?version=1`) are prohibited because they complicate CDN/Envoy routing rules, access log aggregation, and browser debugging.

- **Additive Changes (Non-Breaking):** Adding optional request fields, new response attributes, or new enum values tolerated by clients may ship within `/api/v1` without bumping the major version.
- **Breaking Changes:** Removing or renaming fields, tightening validation bounds, changing field data types, or altering authorization semantics MUST be introduced under a new major prefix (`/api/v2`) while `/api/v1` continues serving existing consumers.

### 2.2 Deprecation Notice Window (`90 Days` Minimum)

Before any `/api/v1` endpoint, query parameter, or response field may be removed or sunsetted, the owning squad MUST provide a minimum **90-day deprecation notice** (`API-DEP-090`) through all three mandatory channels:

1. **HTTP Response Headers:** Emit RFC 8594 compliant headers on every response from the deprecated route:
   - `Deprecation: true`
   - `Sunset: <HTTP-date at least 90 days in the future>`
   - `Link: </api/v2/documents>; rel="successor-version"`
2. **Developer Changelog & Slack Broadcast:** Publish migration examples in `#eng-api-announcements` and the internal API portal at least 90 calendar days before sunset.
3. **Consumer Telemetry Tracking:** Monitor remaining callers via Prometheus label `deprecated_route="/api/v1/..."` and proactively file migration tickets for any internal service still invoking the route at day 60.

## 3. Resource Naming, Payloads, and Cursor Pagination

Endpoints use plural lowercase kebab-case nouns (`/api/v1/document-versions`, `/api/v1/access-groups`), UTF-8 JSON payloads with `snake_case` field names, and ISO-8601 UTC timestamps ending in `Z` (`2026-01-15T08:30:00Z`).

### 3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)

All collection endpoints (`GET /api/v1/<resources>`) MUST implement **opaque cursor-based pagination** rather than SQL `OFFSET/LIMIT` pagination. Offset pagination degrades linearly on large tables (`document_chunks`, `audit_events`) and causes duplicate or skipped rows when concurrent inserts occur.

Pagination query parameters and bounds:

- `limit`: Optional integer specifying page size. **Default is `20` items** when omitted; **maximum allowed is `100` items** per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` (never silently clamped, so clients discover bugs immediately).
- `cursor`: Optional opaque Base64URL-encoded token representing the deterministic sort tuple (e.g., `(created_at, id)`). Clients must treat cursors as opaque strings and never construct or parse them manually.

Standard paginated response envelope:

```json
{
  "data": [
    {"id": "01945a2c-7f31-7a10-9c44-8e21b9d4c102", "title": "Staging Runbook"}
  ],
  "pagination": {
    "limit": 20,
    "next_cursor": "eyJjcmVhdGVkX2F0IjoiMjAyNi0wMS0xNVQwODozMDowMFoiLCJpZCI6IjAxOTQ1YTJjIn0",
    "has_more": true
  }
}
```

## 4. Idempotency Keys for State-Mutating Requests

Network timeouts, Envoy retries, and mobile client reconnects frequently cause clients to re-transmit `POST` or `PATCH` requests. To prevent duplicate document uploads, double-queued ingestion jobs, or duplicate audit actions, every non-idempotent `POST` endpoint MUST support the **`Idempotency-Key`** HTTP header.

### 4.1 UUID Format and Server Enforcement

- **Key Format:** Clients MUST generate a **UUID** (specifically UUIDv4 or UUIDv7, e.g., `Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000`) per logical user operation. Non-UUID strings are rejected with `HTTP 400` (`API-400-IDEMPOTENCY`).
- **Payload Fingerprint Verification:** The server stores `(tenant_id, principal_id, idempotency_key, request_sha256, status_code, response_body)` in Redis/PostgreSQL for **24 hours**.
  - If the same `Idempotency-Key` arrives with an identical request body hash, the server replays the exact stored status code and response body with header `X-Idempotency-Replayed: true`.
  - If the same `Idempotency-Key` is reused with a *different* request payload, the server rejects the request with `HTTP 422 Unprocessable Entity` (`API-422-IDEMPOTENCY-MISMATCH`).
  - If the original request is still executing in flight, concurrent duplicates receive `HTTP 409 Conflict` (`API-409-IN-PROGRESS`) with `Retry-After: 2`.

## 5. Rate Limiting Tiers and Enforcement Headers

Rate limiting is enforced at the Envoy API Gateway backed by a Redis token-bucket cluster to protect database connections, embedding GPUs, and downstream LLM quotas from runaway scripts or abusive tenants.

### 5.1 Standard API Control and Rate Limit Matrix

| Route Tier | Example Endpoints | Default Rate Limit | Burst Allowance | Key Scope | Rejection Code |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Read / Search** | `GET /api/v1/documents`, `GET /api/v1/groups` | `300 req/min` | `60 req/5s` | Per authenticated principal | `API-429-READ` |
| **RAG Query (LLM)** | `POST /api/v1/queries`, `POST /api/v1/chat/turns` | `30 req/min` | `10 req/10s` | Per principal (`600 req/min` per tenant) | `API-429-QUERY` |
| **Ingestion Write** | `POST /api/v1/documents/upload`, `POST /api/v1/reindex` | `20 req/min` | `5 req/10s` | Per principal (`120 req/min` per tenant) | `API-429-INGEST` |
| **Auth / Token** | `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh` | `10 req/min` | `5 req/30s` | Per client IP + account hash | `API-429-AUTH` |
| **Internal Service-to-Service** | `POST /api/v1/internal/embeddings/batch` | `2,000 req/min` | `400 req/5s` | Per mTLS SPIFFE service identity | `API-429-INTERNAL` |

### 5.2 Rate Limit Response Headers and Retry Behavior

Every API response includes standardized rate-limit telemetry headers:

- `X-RateLimit-Limit`: Maximum requests allowed in the current rolling window.
- `X-RateLimit-Remaining`: Remaining tokens in the current window.
- `X-RateLimit-Reset`: Unix epoch timestamp (seconds) when the bucket refills.

When a caller exceeds its quota, the gateway returns `HTTP 429 Too Many Requests`, sets `Retry-After: <seconds>`, and returns the standard RFC 9457 error body. Internal SDKs (`eka-sdk-python`, `eka-sdk-ts`) automatically honor `Retry-After` with truncated exponential backoff plus jitter (`max_retries=3`).

## 6. Standardized Error Envelope and CLI Validation

All `4xx` and `5xx` responses MUST conform to RFC 9457 (`application/problem+json`) enriched with `error_code` and `trace_id` so support engineers can correlate failures instantaneously in Loki (`ENG-OBS-001`):

```json
{
  "type": "https://docs.internal.eka.tech/errors/API-400-LIMIT",
  "title": "Invalid Pagination Limit",
  "status": 400,
  "detail": "Parameter 'limit' must be between 1 and 100 (received 250).",
  "error_code": "API-400-LIMIT",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

### 6.1 Contract Verification in CI

Before opening a pull request that modifies any FastAPI router or Pydantic response model, engineers must run the local API linter:

```bash
eka-api lint \
  --spec backend/openapi.json \
  --baseline origin/main:backend/openapi.json \
  --check-pagination \
  --check-idempotency \
  --require-version-prefix /api/v1
```

Failure codes `API-VER-409` (breaking contract change), `API-DEP-090` (premature removal before 90-day sunset), `API-400-LIMIT`, and `API-400-IDEMPOTENCY` are enforced automatically in both CI and staging contract tests.
