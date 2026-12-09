# Phase 5 backend threat model

The service protects private document bytes, active-version evidence, conversations, refresh credentials and administrative authority. Anonymous clients, authenticated employees/managers, malicious uploads, injected document instructions, replaying clients and concurrent account mutations are adversaries.

Boundaries: HTTP Origin and bearer credentials; PostgreSQL authoritative identity/role/group/session/version state; Redis admission counters; private UUID storage; subprocess parser; filtered Milvus retrieval and shared model inference. Model output is untrusted and cannot call tools. Authorization is checked before external dispatch, completion and source reads. Frozen benchmark data is not mutated by security scenarios.

Controls: fixed HS256 and strict typed issuer/audience/expiry/user/session/auth-version claims; Argon2id and bounded hashing; SHA-256-only opaque refresh storage; user-row serialization; committed family-wide revocation on replay; absolute family expiry; cookie HttpOnly/SameSite/host/path scope and Secure outside local HTTP; Origin checks before credential parsing; independent atomic Redis counters; live RBAC/ACL; serialized last-active-admin protection; safe identifier-only audit events; byte/multipart/time/resource upload guards and private storage.

The supported API launcher applies explicit `TRUSTED_PROXIES` before deriving rate-limit IPs; empty means no forwarded-header trust. Only trusted proxies that overwrite forwarded headers belong in this list. Raw server URL access logs are disabled and server exceptions use the redacting formatter. External-provider disablement fails with503 rather than silently selecting fake output; offline fake generation requires explicit configuration.

Residual limits: already transmitted data cannot be recalled; authorization checks and model/network sends are not atomic. Lost refresh responses intentionally require re-login on replay; browser Web Locks/BroadcastChannel coordination belongs to Phase 6. Parser subprocess resource limits are not an OS security sandbox. Native macOS address-space limits are not claimed; Linux probe is pinned and explicit. Timing/statistical side channels and perfect prompt-injection resistance are excluded. No real confidential content is sent to external LLMs in tests.

Validation evidence and unresolved backend gates belong in docs/implementation/phase-5.md; a test count is not a substitute for a SEC-to-test mapping. SSE/browser cases and benchmark TEST evaluation remain in their specified phases.
