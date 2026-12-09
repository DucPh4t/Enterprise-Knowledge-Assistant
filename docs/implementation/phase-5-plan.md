# Phase 5 implementation plan

Spec: ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md §9–10, Phase 5, §13.1.
Base: c1ce0c78f2ab5ede00f01e738e5cb1311b1b6e86; branch codex/phase5-auth.

- [ ] Auth primitives/session service: pwdlib Argon2id (12–128 Unicode), bounded hashing, fixed HS256 typed JWT, 15-minute access, absolute 7-day refresh family, strict serialized rotation and committed replay revocation. Real isolated PG race tests.
- [ ] Administration: ordered locks, last-active-admin invariant, user/group/ACL endpoints, auth-version/session revocation, immutable all group and safe audit; bootstrap CLI. Real PG contention tests.
- [ ] HTTP integration: remove dev bypass on ordinary routes; Origin/cookie contract, Redis atomic IP/account/family/user rate limits, 429 Retry-After and fail-closed infrastructure; live session checks through chat/hydration.
- [ ] Schema migration: unique active refresh-family index, isolated migration round trip; no shared reset/seed.
- [ ] Security suite: A05-1–A05-11 with SEC traceability, echo LLM authorization checks, HTTP malformed/expired/replay/logout/admin/ACL/input/infrastructure/logging regressions; preserve prior Phase 4 coverage through test-only authenticated fixture adapter.
- [ ] Independent review, lint/unit/live integration, ADR-0007/threat model/report/STATUS, commit/push Draft PR and exact-head CI. No Phase 5 merge.

Constraints: preserve SPEC, frozen corpus/benchmark/review_log; no UI/SSE, benchmark TEST evaluation, retrieval tuning or external LLM calls. User has explicitly authorized implementation and PR workflow; routine decisions recorded in the implementation report.
