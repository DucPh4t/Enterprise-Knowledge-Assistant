# Phase 5 — Authentication and backend security

Base: merged Phase 4 PR #2, main c1ce0c78f2ab5ede00f01e738e5cb1311b1b6e86.
Branch: codex/phase5-auth. SPEC v1.6 unchanged.

JWT-authenticated ordinary APIs replace the temporary HTTP dev-user header. Internal trusted CLI and isolated regression fixtures retain their own principal construction; no HTTP configuration enables that adapter. Passwords use pwdlib Argon2id with 12–128 Unicode character validation and two physical hash slots. Access JWTs require fixed HS256 and typed iss/aud/exp/sub/sid/auth_version/token_type; live user/version/family checks fence reads, uploads, mutations, generation and completed replay after lock waits.

Refresh stores SHA-256 hashes of 256-bit opaque secrets only. A unique partial index permits one active token per family. User locks serialize login, strict rotation, logout, disable and membership changes. Successors inherit absolute expiry; replay commits family revocation before 401. Lost response intentionally requires re-login. Logout chooses eligible cookie family before bearer, handles expired bearer with valid cookie and rejects expired bearer alone as mutation authority. Invalid credentials clear the path-scoped cookie with 204; DB failure is503.

Origin checking precedes credential parsing. Cookies are HttpOnly, host-only, SameSite=Lax, Path=/api/v1/auth, and Secure outside local HTTP. Redis Lua counters enforce independent IP/account login, IP/family refresh and authenticated user upload/chat limits with429/Retry-After and fail-closed503. Account and token values are hashed in limiter keys.

Admin routes serialize advisory/user locks, recheck the caller and preserve an active administrator. Role/membership/state changes bump auth_version and revoke all target families atomically. Group validation, role-aware listing, stable opaque cursors and safe audit events are implemented. Bootstrap uses env/prompt/getpass rather than credential argv; repeated/concurrent bootstrap preserves existing accounts. Manager-owned current-ACL documents expose pending/failed version/job metadata and retry eligibility; ordinary readers receive null/false management fields. Document lists support cursor and bounded q while retaining legacy offset/total compatibility.

Ruling: the explicit SEC35 table requires rejecting the system all UUID in PUT document ACL mutations as well as user group_ids. Upload creation continues allowing all according to9.1. The implementation follows the more specific endpoint/security table without changing SPEC.

## Acceptance and security evidence

| Gate | Evidence |
|---|---|
| A05-1 | test_auth_security, test_auth_sessions, test_phase5_http: typed JWT invalid/missing/expired/tampered, login/logout/rotation/replay and cookie Origin |
| A05-2 | real PG concurrent refresh, committed replay revocation despite outer rollback; strict lost-response policy |
| A05-3 | test_phase5_admin, test_phase5_admin_schemas, JWT HTTP metadata: RBAC/groups/all422/cursors/owner ACL and last-admin serialization |
| A05-4 | test_phase5_acl_pipeline: JWT→filtered retrieval→fake LLM, inaccessible synthetic canary absent; existing dense/BM25 allowlist regressions retained |
| A05-5 | test_phase5_upload_session, test_phase5_replay_session and retained H0/visibility tests: SID/version checkpoints, inherited/uncited redaction, stale/source/download policies |
| A05-6 | ordinary dependency requires bearer; test-only Phase4 fixture adapter; X-Dev-User-Id alone401 |
| A05-7 | malicious instructions/direct injection preserve ACL and no-tools contract; parser/upload/citation unit/integration regressions; SQL-metachar login401; password bounds before Argon2 |
| A05-8 | test_phase5_rate_limits and test_phase5_http: actual Redis HTTP limits across IP/account/family/user,429 headers and unchanged DB counts; prior secret-log/external-kill-switch tests |
| A05-9 | forced real PG admin disable/demote races, all-family revocation and serialized bootstrap |
| A05-10 | deleted conversation/source/feedback and cited-only expansion regressions; test_phase5_document_metadata JWT owner pending/failed fields, retry eligibility and ACL loss |
| A05-11 | both rotation/logout/disable orderings, lost response replay, owner without ACL and committed family revocation |

Detailed tests live in backend/tests/unit/test_auth_security.py, test_phase5_admin_schemas.py, test_phase5_http_security.py and integration/test_auth_sessions.py, test_phase5_*.py. Existing Phase1–4 fixtures and security cases remain in the combined regression suite. Browser/SSE-only SEC16/24/33/42/74, browser portions54/59 and evaluation75 stay in their assigned later phases. Direct/indirect injection tests establish authorization isolation with fake LLMs; real-model faithfulness and adversarial success rates are Phase7 work.

## Validation

- Dependencies pwdlib[argon2] and PyJWT added and locked.
- 138 unit tests passed, one explicit Linux-only resource-probe skip on macOS.
- Standalone actual PG auth15, admin17, document SID-fence18 and metadata7 cases passed; actual PG/Redis HTTP rate5 cases passed.
- JWT/cookie/Origin HTTP, actual Redis concurrency, Secure-cookie/SQLi, canary/injection, completed replay fence and migration round-trip cases passed independently.
- Final combined integration run (`make test-integration`, `ALLOW_EXTERNAL_LLM=false`): `129 passed in 617.78s (0:10:17)` (`.local/phase5/integration-final.log`); exact-head GitHub Actions CI pending push.

Migration0002 adds uq_refresh_family_active and its upgrade/downgrade was exercised in an isolated PG schema. No shared data was migrated or reset during acceptance. SPEC, frozen corpus/benchmark/review_log, TEST split and retrieval configuration remain unchanged. No external LLM calls or UI/SSE implementation. Phase5 PR remains Draft and is not merged by this task.

## Local operation

Set JWT_SECRET to a stable random secret of at least32bytes in local configuration before login. Run `uv run --directory backend python -m app.cli.bootstrap_admin` with BOOTSTRAP_ADMIN_EMAIL/NAME/PASSWORD provided through environment or interactive prompts; credentials are not accepted as CLI arguments. Apply `uv run --directory backend alembic upgrade head` during the operator-controlled migration step. The acceptance run exercised migration0002 only in an isolated schema and did not migrate the user's shared database. Refresh cookie/session behavior requires the declared allowed Origin header even for CLI HTTP clients.

Generic unit runs intentionally exclude environment-sensitive Linux memory exhaustion; the pinned Linux acceptance script remains the reproducible resource test. No real-model dependencies are needed for Phase5 tests. Existing model-measurement artifacts remain historical Phase4 evidence and were not reused for tuning or represented as new Phase5 latency measurements.
