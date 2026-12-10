# Phase 6 implementation plan

> For agentic workers: use subagent-driven-development for independent backend and browser tasks; root owns integration and acceptance. Execute the authorized SPEC, with RED/GREEN regressions and a whole-branch review before delivery.

Goal: Vietnamese web product with strict multi-tab auth, document lifecycle, citations and validated-answer SSE.

Architecture: React/TypeScript and TanStack Query access only same-origin `/api` through Vite. Tokens live in memory; Web Locks serialize refresh/logout and BroadcastChannel coordinates active tabs. SSE reuses the existing persisted ChatService and reauthorizes every delivery batch.

Spec: `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` §9.2, §10–10.2, P6.01–P6.07, A06-1–A06-15, §13.1. This document implements the existing approved specification; it does not amend it.

## Global constraints

- Base: merged Phase5 PR#3, main147feac5ae5afce42bb9df5185c7016725442c87; branch codex/phase6-frontend.
- Preserve frozen corpus/benchmark/review_log, selected retrieval configuration and SPEC. No TEST evaluation/tuning or external paid LLM calls.
- Fixed API prefix `/api/v1`; Vite `/api` proxy to localhost8000. React Router routes `/login`, `/chat`, `/chat/:conversationId`, `/documents`, `/admin/users`.
- Refresh/access credentials never enter web storage, URLs, logs or persisted query caches. SessionStorage may hold only unsent question draft and return route; clear user-specific caches on logout/user switch.
- Strict Web Locks refresh/logout, BroadcastChannel memory-only token/logout sharing, page-load refresh once, explicit re-login/429/Retry-After notices and draft preservation. Unsupported coordination requires explicit login, never an unsafe rotation fallback.
- SSE order meta → progress → delta → citations → done; heartbeats independent of blocking inference. Persist and validate before any delta. Fresh generation requires current sources; historical replay may start stale/redacted. Mid-delivery revoke/change emits error, clears partial UI, never done.
- One CitationItem Pydantic/TS contract across transports. Safe plain text rendering is allowed by P6.02. Authenticated pinned downloads with RFC5987 filenames.
- Browser/security tests use disposable real PG/Redis/Milvus with fake LLM; no shared database reset, migration or seed. Local real-model sidecar checks must be separately identified from fake-model E2E.

## Review focus

1. A refresh response lost or logout racing refresh cannot restore a logged-out session; account-switch events clear old queries and streams.
2. UTF8/frame splits, EOF without done, cancellation and revocation erase unsafe partial text and recover via persisted IDs without duplicate turns.
3. F5 restores owned pending/failed documents using server job metadata; management controls require current role/ACL and handle403/404.
4. Revoked uncited/inherited sources redact whole answers; historical stale replay is distinct from newly superseded generation.
5. Malicious answers, titles and filenames render inert; keyboard/focus/mobile access works and credentials never appear in browser storage.

## Shared frontend interfaces

`src/lib/types.ts` exports User, Group, CitationItem, MessageItem, Conversation, DocumentItem, Job and normalized ApiError. User has id/email/display_name/role/groups. MessageItem mirrors backend history/response names and CitationItem source_path.

`src/lib/auth.ts` exports singleton `auth`: stable subscribe/getSnapshot for useSyncExternalStore; snapshot `{user: User|null, ready:boolean, notice:string|null, epoch:number}`; async start/login(email,password)/logout; request<T>(path,init?) and fetch(path,init?) use bearer memory and same-origin cookies; onClear(callback) returns unsubscribe; dispose for tests. ApiError exposes status/code/retryAfter/details. Prefix paths are `/api/v1/...`.

`src/lib/sse.ts` exports parseSSE(ReadableStream<Uint8Array>, signal?) async generator of `{event:string,data:unknown}`; readValidatedStream(response,onEvent,signal?) enforces framing/order/terminal rules and throws normalized errors. The UI owns visible partial state and aborts/clears it on any security or incomplete-delivery error.

### Task 1: Backend validated SSE and shared citations (P6.04)

Files: backend/app/services/chat.py, new services/chat_stream.py, api/v1/conversations.py, api/deps.py, schemas/conversations.py; unit/integration stream tests; docs/adr/0004-validated-answer-sse-and-no-rag-cache.md.

Interfaces: consumes existing ChatService post_message/reservation/failure/completion and authz. Produces POST messages/stream with existing request schema, early reservation metadata/progress, cancellation fencing and per-batch fresh read authorization. Rate limit stream as chat. All citation fields match existing CitationItem domain contract.

- [ ] Write failing tests for framing, order, auth/body before headers, independent heartbeat, disconnect, shared citation schema, current vs stale replay, post-commit revoke/change/deletion, no done after error.
- [ ] Reuse pipeline; expose the smallest internal callbacks/reservation hook necessary; preserve existing post_message callers and all idempotency/deadline/failure behavior.
- [ ] Run unit suite and isolated PG/Milvus targeted stream tests, lint/typecheck; report exact evidence. No raw tokens/text in logs.
- [ ] Review task diff for SPEC and code quality; fix concrete findings and commit scoped files.

### Task 2: Browser scaffold, auth and transport (P6.01, P6.04)

Files: frontend package/lock/TS/Vite/Vitest configuration, src/lib/types.ts, auth.ts, sse.ts, related unit tests. Root handles Playwright configuration and CI; UI task owns src/main.tsx, App.tsx, pages, components and CSS.

Interfaces: shared interfaces above; Vite npm dev localhost5173 and proxy, npm build/typecheck/test scripts. TS strict and locked dependencies.

- [ ] Write failing tests for split UTF8/CRLF frames, error/abort/EOF and stream ordering; auth refresh coalescing, lock recheck, logout fencing, BroadcastChannel sync, unsupported browser fallback, safe retry and no token persistence.
- [ ] Implement shared contracts and memory-only auth; never automatically retry network-failed POST mutations; allow one401 refresh retry before mutation with same request ID.
- [ ] Run npm tests/typecheck and review task diff; fix findings and commit scoped files.

### Task 3: Vietnamese product UI (P6.02, P6.03, P6.05, P6.07)

Files: frontend/src/main.tsx, App.tsx, pages/, components/, styles.css, index.html, UI unit tests if meaningful. Consume Task2 contracts without editing its library files.

- [ ] Implement role-aware routes, in-memory auth boundary and clear TanStack caches/abort streams on session changes. Plain text rendering; accessible controls, restrained light layout, blue/teal accents, clear loading/error/empty states and mobile sidebar.
- [ ] Chat history/title/sidebar, normalized SSE partial/error handling, preserve client_request_id on ambiguous delivery, new ID after explicit failed INTERRUPTED, source drawer and authenticated downloads, feedback, stale/redacted views.
- [ ] Documents upload/version/title/ACL/delete and server-backed polling/retry restoration after reload. Admin users role/active/groups/create and last-admin errors. Unauthorized URL/API states do not show old content.
- [ ] Preserve unsent draft on forced re-login/429 and restore route after login; never expose another user's draft. No optional H1 implementation; retain H0.
- [ ] Verify build/typecheck, UI behaviors and browser accessibility; review scoped diff and commit.

### Task 4: Real-infrastructure browser acceptance and delivery (P6.06)

Files: backend/tests/e2e/server.py, frontend/e2e/, playwright.config.ts, Makefile, .github/workflows/, .gitignore, docs/implementation/phase-6.md, docs/STATUS.md, CHANGELOG.md.

- [ ] Create disposable-schema/collection E2E server fixture with real AuthService/Redis/worker and fake model providers; never mount test reset hooks in production app. Fresh fixtures and bounded teardown.
- [ ] Playwright employee Q&A/citation/download/abstain, manager upload→job→reload→ask/version/retry, admin revoke→redaction and user administration, multi-tab refresh/reload/logout, expired bearer logout, cross-user404, safe output/no credential storage, interrupted/incomplete recovery, explicit forced-login/429 draft retention and mobile/keyboard checks.
- [ ] Verify backend lint/unit/integration, frontend typecheck/unit/build and real-infrastructure browser tests. Run isolated shared real-model sidecar manager flow if local cached models/service permit; record actual conditions.
- [ ] Map A06-1–A06-15 and due SEC cases to evidence; get independent whole-branch review and fix regressions. Push branch and create Draft PR; verify exact-head CI. Do not merge Phase6 without separate instruction.
