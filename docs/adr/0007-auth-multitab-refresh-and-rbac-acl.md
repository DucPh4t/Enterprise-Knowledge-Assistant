# ADR-0007: Authentication, strict refresh rotation and live RBAC/ACL

Status: implementing Phase 5 under SPEC v1.6 §9–10.

Access credentials are fixed-HS256 JWTs with required typed claims and a short lifetime. Every ordinary API dependency verifies current active identity, auth_version and an unexpired nonrevoked refresh row in the same family. HTTP dev-user headers confer no authority. The internal principal adapter remains available to isolated regression fixtures and trusted CLI services.

Opaque refresh secrets contain at least 256 random bits and only SHA-256 hashes are persisted. The user row serializes login/rotation/logout/account mutations. Rotation flushes revocation before adding one successor, which inherits the family's absolute expiry. A rotated-token replay commits family revocation before returning 401. Invalid or lost responses have no grace or successor recovery. Cookie validation takes precedence over an expired bearer for logout; unknown credentials authorize no arbitrary revocation.

Admin role/state changes acquire the admin-membership advisory lock before sorted user locks, recheck caller authority, preserve an active administrator, increment auth_version and revoke all target families atomically. Document ACLs remain separate from roles. Safe audit metadata excludes credentials, passwords and document contents.

Browser coordination with Web Locks and BroadcastChannel is a Phase 6 client requirement. Phase 5 tests strict backend races and intentional lost-response behavior without implementing browser UI.
