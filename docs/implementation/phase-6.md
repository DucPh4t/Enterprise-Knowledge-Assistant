# Phase 6 — Vietnamese frontend and validated-answer SSE

Base: Phase5 PR#3 merged at `147feac5ae5afce42bb9df5185c7016725442c87`. Branch: `codex/phase6-frontend`. The original specification and frozen data remain unchanged. This phase is submitted for review; it is not merged by this task.

## Implemented behavior

The React/TypeScript client uses React Router and TanStack Query through the same-origin Vite `/api` proxy. It provides `/login`, `/chat`, `/chat/:conversationId`, `/documents` and `/admin/users`. The Vietnamese workspace includes paginated conversation history, a source drawer, feedback, authenticated version-pinned downloads, stale/redacted views, document upload/version/title/ACL/delete operations, job polling/retry restoration after reload and admin user/group membership controls. Plain JSX text rendering keeps document/model content inert. Native dialogs, accessible labels, keyboard focus restoration and mobile navigation provide the basic accessibility contract.

Access tokens and BroadcastChannel grants stay in memory. Web Locks serialize cross-tab refresh/logout, with a per-tab queue covering explicit mutations even when browser coordination is unavailable. Startup performs the required refresh; a waiting tab consults a peer's replacement grant before rotating again. Unsupported coordination requires explicit login instead of unsafe rotation. Session changes abort old requests and streams and clear query caches. Only owner-scoped draft/return-route and non-authoritative pending request IDs enter sessionStorage; credentials never do. The pending ID survives navigation, F5 and same-user forced re-login, while manual logout and account switching remove it. The client does not retry ambiguous failed POSTs automatically. A definitive failed/INTERRUPTED turn permits a new ID only on explicit retry.

The SSE endpoint uses the existing admission, generation, validation and persistence pipeline. Admission/auth/body failures remain ordinary HTTP errors. Once admitted, metadata exposes the persisted message ID, progress arrives before answer delivery, and independent heartbeats continue during blocking model work. Answer deltas follow a successful fenced commit. Every delta batch, citations and done opens a fresh authorization read for the account/session, conversation and all direct/uncited/inherited sources. Historical replay can start stale or redacted; a new source/permission change terminates delivery with an error and no done. Disconnects cancel pending work; completed messages remain persisted and reauthorized. Provenance inserts flush before the final deadline/status update and cancellation check. Stream authentication releases its DB connection before delivery.

One domain `CitationItem` Pydantic model serves JSON, history, replay, source responses and SSE. The TypeScript counterpart carries the same nested and flat locator fields. The incremental browser parser checks UTF8/framing/order/terminal state, rejects incomplete EOF and clears partial output on terminal failure before recovering persisted history. Redis continues to hold only admission counters; no RAG answer/context cache was added. H0 remains the contextual retrieval baseline; optional H1 was not implemented.

## Acceptance and security mapping

| Gate | Implementation and evidence |
|---|---|
| A06-1 | Real-infrastructure Chromium employee Q&A, cited source expansion and feedback-ready completed view in `product.spec.ts`; inaccessible canary excluded and unauthorized scope abstains. |
| A06-2 | Manager browser upload→pending job→F5→failed/retry→READY→ask→cited snippet in `documents-admin.spec.ts`. Separate live shared-sidecar check runs real BGE embedding/reranking with fake generation; conditions and revisions below. |
| A06-3 | Admin ACL revoke through the real API followed by employee reload produces redacted history without citation controls. |
| A06-4 | Backend stream contracts, per-frame authorization, independent heartbeat, real TCP disconnect and source-flush cancellation/expiry regressions; frontend split UTF8/CRLF/frame, abort, terminal-error and missing-done parser cases. |
| A06-5 | Memory-only auth and no persisted query cache; browser checks web storage and URLs for credentials. SessionStorage recovery records hold user/route/question/request ID only. |
| A06-6 | Drawer rechecks the source endpoint; download uses bearer fetch/blob and pinned version, never token URLs. Real browser download preserves `Chính sách nghỉ phép.md` through RFC5987. |
| A06-7 | Backend same-ID replay/admission regressions; real browser missing-done recovery yields one stored pair; controlled pre-meta network failure retains one ID across navigation/F5/re-login. |
| A06-8 | Aggregate Playwright result is recorded in validation below; production app is exercised with both real infrastructure and clearly identified controlled-response UI cases. |
| A06-9 | `domain.rag.CitationItem` shared by response schemas; exact JSON/SSE/source serialization assertions and one TS interface. |
| A06-10 | Real PG delivery checkpoints stop on ACL/supersession changes; browser gate observes visible partial text then its removal before history recovery; stale answer/source banners and no historic download. |
| A06-11 | Real job polling and server `latest_job_id`/`can_retry` projections restore manager pending/failed state after reload; retry reaches READY and is queryable. |
| A06-12 | Real cookie/JWT expired-bearer logout and two-tab reload/refresh/logout; auth unit races cover obsolete401, session epoch and unavailable coordination. |
| A06-13 | Explicit interrupted-turn retry uses a new request ID; newer unsent draft survives reconciliation of the old failed turn. |
| A06-14 | Due SEC12/14/16/24/33/42/51/54/59/74 coverage is detailed below; later Phase7 evaluation and real-model adversarial quality are not claimed here. |
| A06-15 | Real login plus controlled refresh429 shows Retry-After and preserves draft/route through login; no token persistence or silent rotation fallback. |

| Security cases due in Phase6 | Evidence |
|---|---|
| SEC12 | Cross-user conversation URL and stored content denied even to another admin; backend source/conversation ownership regressions retained. |
| SEC14, SEC16, SEC33 | Real PG revoke-after-delta/citations terminates with ACCESS_REVOKED and no done, leaves completed DB state and reauthorizes redacted history. Controlled browser gate verifies partial removal before the history request is released. |
| SEC24 | Controlled browser HTML-shaped answer, source title, document title and filename remain literal; zero probe DOM elements or image requests. Plain text rendering is intentional. |
| SEC42 | Real PG supersession checks stop delivery with SOURCE_VERSION_CHANGED; controlled browser test clears partial output then displays the authorized stale result. |
| SEC51 | Browser session logout using an expired bearer and valid refresh cookie returns204; reload requires login. |
| SEC54 | Real manager pending/failed F5/retry flow plus retained PG owner-without-ACL and foreign-manager metadata regressions. |
| SEC59 | Two actual tabs reload concurrently and share refreshed in-memory authority; logout clears both. Strict backend lost-response/replay tests remain in the combined suite. |
| SEC74 | Backend historical stale/redacted replay assertions; controlled browser retries the same ID and renders the old source with stale markers and no pinned download. |

Controlled browser responses test the real React app, parser and DOM behavior; they are not evidence of server authorization. Server security evidence comes from separate actual PostgreSQL/Milvus/Redis tests and the actual-infrastructure product browser flows.

## Validation

Latest verified offline run: Ruff/format on123 files, strict mypy on80 app sources and TypeScript pass; backend `148 passed, 1 skipped`; frontend `45 passed`; production build passes. The skipped case is the existing opt-in pinned Linux parser memory probe, not a Phase6 test failure.

Full Chromium acceptance: `21 passed in43.7s` (`.local/phase6/browser-final-complete.log`), covering11 real-infrastructure product flows and10 controlled-response UI/input/security regressions. The opt-in real-model manager browser flow also passed (`1 passed in37.8s`, `.local/phase6/browser-real-model.log`), exercising the same upload/F5/retry/ask/source UI with real BGE providers.

Full actual PostgreSQL/Redis/Milvus regression: `152 passed in837.44s` (`.local/phase6/integration-final.log`), including all18 new Phase6 integration cases. All applicable A06-1–A06-15 checks above have local acceptance evidence. Exact-head hosted CI and Draft PR status are recorded on the pull request; local results do not substitute for those checks.

Earlier browser failures exposed a newer-draft overwrite and UTF16 title truncation; their regression tests were observed failing and then passing after corrections. The current implementation counts/truncates Unicode code points while respecting the browser's UTF16 input limits.

Local raw logs live under `.local/phase6/` and remain untracked. Browser traces are disabled because they can contain bearer credentials. Test screenshots contain synthetic data only. The fixture API, control routes, schema, collection and Redis namespace live solely in the test server and are torn down after browser acceptance. Existing shared user data was neither reset nor seeded.

### Live retrieval-model check

`tests.e2e.server --port8002 --real-models` uses a fresh isolated schema/collection and switches providers before ingest. `tests.e2e.real_model_demo` exercised manager JWT login, upload, real worker embedding, job completion, R3 query embedding/reranking, validated SSE and source expansion with both marker and expected fact present. `ALLOW_EXTERNAL_LLM=false`; generator is `fake-deterministic-llm`. This verifies live local retrieval plumbing and citations, not real-LLM answer correctness or latency acceptance.

- BGE-M3 revision: `5617a9f61b028005a4858fdac845db406aefb181`.
- BGE-reranker-v2-m3 revision: `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`.
- Observed isolated HTTP flow: ingestion stage4.123s; total9.103s; event order meta→progress→progress→delta→citations→done; external LLM calls0. These are single-flow observations, not a benchmark or p95 claim.
- Reproduction: run the offline cached shared model-service on8001, the opt-in fixture on8002, then `uv run --directory backend python -m tests.e2e.real_model_demo`. Do not substitute this fixture for production API startup.

The actual browser check used `EKA_E2E_REAL_MODELS=1 npm run e2e -- --grep 'manager pending'` with a separate fresh fixture on8000 and Vite on5173. It passed manager upload, paused pending/failed reload restoration, production retry, real sidecar ingest, R3 streamed chat and cited fact expansion. The sidecar stayed offline with the same revisions; no paid generation was performed. Raw observations are committed as [HTTP flow](../results/phase6-real-model-demo.json) and [browser flow](../results/phase6-real-model-browser.json). They contain synthetic fixture IDs and provider details, no authentication credentials. These observations were produced in the pre-commit working tree; they are acceptance smoke artifacts rather than frozen benchmark experiments.

## Review and remaining scope

Execution rulings: the user's explicit instruction to implement Phase6 authorized execution of the existing SPEC without another unchanged-design approval round; work stayed in the clean existing checkout on the named feature branch; root alone staged/committed while workers edited disjoint files; pending request UUIDs accompany owner-scoped drafts to preserve idempotency. The first three choices affect only reviewable workflow/commit organization. If the draft-metadata choice is revised, the cost is changing client recovery behavior, not server authorization or frozen data. The optional H1 path remains omitted under SPEC's optional allowance.

Independent task and whole-branch reviews led to fixes for completion while a provenance flush blocks, pooled DB connections retained by streams, canonical public Vietnamese abstention, local auth mutation ordering/obsolete401 responses, ambiguous request identity loss, ACL-denied stale editors, supplementary Unicode password/question limits, transient download error handling, draft overwrite and a CI shell glob. A scoped final review confirmed the fixes. Basic mobile axe/keyboard checks also cover the opened navigation dialog without duplicate IDs.

This phase adds no optional H1 rewrite, benchmark TEST runs, retrieval tuning, paid generation, production deployment or Phase6 merge. Chromium is the verified browser target for this phase; other engines are not claimed verified. Feature detection requires explicit login when secure coordination is unavailable. Deployed proxy buffering/timeout behavior remains release-environment validation work. Authorization checkpoints and network writes are not atomic, and bytes already delivered cannot be recalled.
