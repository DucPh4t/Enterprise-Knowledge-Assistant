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
| A05-8 | test_phase5_rate_limits and test_phase5_http: actual Redis HTTP limits across IP/account/family/user,429 headers and unchanged DB counts; test_api_server: explicit proxy trust and redacted server errors; test_phase5_http_security and test_phase5_acl_pipeline: API factory and JWT HTTP external-kill-switch503 with outbound HTTP forbidden |
| A05-9 | forced real PG admin disable/demote races, all-family revocation and serialized bootstrap |
| A05-10 | deleted conversation/source/feedback and cited-only expansion regressions; test_phase5_document_metadata JWT owner pending/failed fields, retry eligibility and ACL loss |
| A05-11 | both rotation/logout/disable orderings, lost response replay, owner without ACL and committed family revocation |

Detailed tests live in backend/tests/unit/test_auth_security.py, test_phase5_admin_schemas.py, test_phase5_http_security.py and integration/test_auth_sessions.py, test_phase5_*.py. Existing Phase1–4 fixtures and security cases remain in the combined regression suite. Browser/SSE-only SEC16/24/33/42/74, browser portions54/59 and evaluation75 stay in their assigned later phases. Direct/indirect injection tests establish authorization isolation with fake LLMs; real-model faithfulness and adversarial success rates are Phase7 work.

## Validation

- Dependencies pwdlib[argon2] and PyJWT added and locked.
- Final review: lint/format PASS (116 files), strict mypy PASS (79 app sources); 146 unit tests passed, one explicit opt-in Linux resource-probe skip.
- Standalone actual PG auth15, admin17, document SID-fence18 and metadata7 cases passed; actual PG/Redis HTTP rate5 cases passed.
- JWT/cookie/Origin HTTP, actual Redis concurrency, Secure-cookie/SQLi, canary/injection, completed replay fence and migration round-trip cases passed independently.
- Initial branch acceptance: `129 passed in 617.78s` (`.local/phase5/integration-final.log`). Final review combined integration (`make test-integration`, `ALLOW_EXTERNAL_LLM=false`): `133 passed in 623.85s` (`.local/phase5/integration-pr3-final-review.log`). The extra SEC30 HTTP case was added after that run's collection and passed separately; final affected-file verification is recorded below.
- Final affected-file rerun on the completed fixes: `15 passed in 29.13s` across `test_phase5_http.py`, `test_phase5_rate_limits.py` and `test_phase5_acl_pipeline.py` (`.local/phase5/integration-pr3-final-targeted.log`), including the added SEC30 case. Together the combined and targeted runs cover all134 current integration cases; these counts overlap and must not be summed as distinct cases.
- Exact-head GitHub Actions results are recorded on [Draft PR #3](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/3); the pre-review head76f5fb5 passed run48267024123 and does not substitute for CI on the final review commit.

Migration0002 adds uq_refresh_family_active and its upgrade/downgrade was exercised in an isolated PG schema. No shared data was migrated or reset during acceptance. SPEC, frozen corpus/benchmark/review_log, TEST split and retrieval configuration remain unchanged. No external LLM calls or UI/SSE implementation. Phase5 PR remains Draft and is not merged by this task.

## Local operation

Set JWT_SECRET to a stable random secret of at least32bytes in local configuration before login. Run `uv run --directory backend python -m app.cli.bootstrap_admin` with BOOTSTRAP_ADMIN_EMAIL/NAME/PASSWORD provided through environment or interactive prompts; credentials are not accepted as CLI arguments. Apply `uv run --directory backend alembic upgrade head` during the operator-controlled migration step. The acceptance run exercised migration0002 only in an isolated schema and did not migrate the user's shared database. Refresh cookie/session behavior requires the declared allowed Origin header even for CLI HTTP clients.

Start the API with `make api` or `uv run --directory backend python -m app.cli.serve`. This launcher explicitly applies `TRUSTED_PROXIES`; an empty list ignores forwarded client IP/protocol headers, including on loopback, and `FORWARDED_ALLOW_IPS` cannot widen it. Configure only the actual proxy addresses/networks that overwrite those headers. The launcher uses the application's structured redacted error logs and route-template access logs. A raw Uvicorn CLI invocation does not apply these EKA-specific launch settings.

`LLM_PROVIDER=fake` explicitly selects the offline provider. With `LLM_PROVIDER=deepseek` and `ALLOW_EXTERNAL_LLM=false`, a generation attempt returns `503 EXTERNAL_LLM_DISABLED` before HTTP activity; disabling external calls does not silently select fake answers.

Generic unit runs intentionally exclude environment-sensitive Linux memory exhaustion; the pinned Linux acceptance script remains the reproducible resource test. No real-model dependencies are needed for Phase5 tests. Existing model-measurement artifacts remain historical Phase4 evidence and were not reused for tuning or represented as new Phase5 latency measurements.

## Final PR #3 review

The final review compared the implementation with A05-1–A05-11 and the backend cases assigned by §13.1, including session races, authorization checkpoints, admin invariants, HTTP admission and logs. Independent reviewers inspected auth/session and admin/ACL; the following four issues were reproduced and corrected without changing SPEC:

| ID | Severity | Before | Correction and regression evidence |
|---|---|---|---|
| F5-01 | P2 | `make api` inherited Uvicorn's default loopback proxy trust, ignoring `TRUSTED_PROXIES`; spoofed forwarded IPs could change rate-limit identity. | The API launcher passes the explicit proxy list and disables forwarded headers when empty. Unit cases cover empty/untrusted/trusted/network-chain inputs and environment overrides; real Redis HTTP tests verify that changing forwarded IPs cannot evade the login IP limit or create excess sessions. |
| F5-02 | P2 | Uvicorn's separate handlers could log raw query strings and exception values despite the application's redacted logs. | Disable raw access logs and route server errors through the redacting formatter. A regression reproduces exception-canary leakage before the fix; a real Uvicorn HTTP smoke check confirms200, no URL-token canary in logs and clean shutdown. |
| F5-03 | P2 | Admin request schemas accepted12–128 characters, but narrower configured password bounds caused an uncaught hasher `ValueError` and HTTP500. | Convert the configured-bound failure to422 `VALIDATION_ERROR` before any user is created; real PG HTTP regressions cover both minimum and maximum policies and unchanged user counts. |
| F5-04 | P2 | The inherited Phase4 API provider factory silently substituted fake answers when DeepSeek was disabled, masking SEC30's required503. | Only explicit fake mode selects the fake provider. Factory and JWT→retrieval→chat HTTP regressions assert503 `EXTERNAL_LLM_DISABLED` with all outbound HTTP forbidden; explicit fake mode remains available offline. |

Targeted regressions were observed failing before their corresponding fixes. Frozen data, review decisions, retrieval configuration and the specification remain unchanged. Browser/SSE and real-model evaluation exclusions above remain applicable. The PR stays Draft and requires a separate user decision to merge.
