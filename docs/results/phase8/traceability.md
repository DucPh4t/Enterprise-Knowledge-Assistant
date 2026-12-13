# Phase0–8 and security traceability

This is a source-bound reconciliation, not a new acceptance or experiment.
Historical Phase0–7 measurements remain scoped to their original environments.
Owner accepted Phase7 and merged PR6 at646f140. No old PASS is upgraded to a
new live deployment claim.

|Phase / acceptance IDs|Evidence|Disposition in Phase8|
|---|---|---|
|0 / A00-1–8|[Phase0](../../implementation/phase-0.md)|Historical bootstrap/startup contract; current clean-install/lint/units/health regressions in Phase8 CI|
|1 / A01-1–17|[Phase1](../../implementation/phase-1.md), [freeze](../final-consolidation-and-freeze-report.md)|Frozen sources retained; local real model compatibility only, no corpus ingestion/benchmark rerun|
|2 / A02-1–9|[Phase2](../../implementation/phase-2.md)|Citation/policy/no-egress regressions retained; original real DeepSeek measurement historical|
|3 / A03-1–12|[Phase3](../../implementation/phase-3.md)|Selected configuration unchanged; native codec + real Milvus synthetic regressions, no TEST tuning|
|4 / A04-1–24|[Phase4](../../implementation/phase-4.md)|Fresh155cross-store regressions; parser Linux opt-in skip remains explicit, not reclassified PASS|
|5 / A05 gates|[Phase5](../../implementation/phase-5.md)|Core/full auth, ACL, refresh/replay/rate/session regressions; no fabricated human review|
|6 / A06-1–15|[Phase6](../../implementation/phase-6.md)|SSE/auth/security integrations and21browser cases; separate1packaged case|
|7 / A07-1–16 + Ragas T8|[Final gates](../phase7-final/gates.md), [integrated results](../evaluation.md)|Read-only captured audit; original denominators/ratings/CIs/provenance unchanged|
|8 / A08-1–8|[Current gate report](acceptance.md)|Actual3-case DeepSeek Flash smoke PASS (live/report.md); model migration and final Phase8 acceptance human-confirmed on2026-12-13; finalization-head CI interlock remains|

## SEC01–SEC78

The [historical78-ID matrix](../sec01-sec78-matrix.md) accounts for every ID,
including stated limitations. Fresh model-free unit, PG/Redis/Milvus integration
and browser suites exercise the corresponding unchanged security modules.
SEC19/20 real-model injection evidence is historical; no new paid attack probe
was run. SEC22/37 Linux memory probe remains opt-in and was not rerun here.
Full CI results are linked to the exact PR head, not inferred from test counts.

Phase8 adds source-bound evidence for private-port/metrics denial, TLS/origin/cookie
startup rejection, body-size boundaries, backup path/hash/namespace validation,
actual ACL-preserving rebuild, bounded query/retry behavior, safe native codec
imports and dependency/secret audits. These checks supplement existing security
gates; they do not create unapproved product features or change frozen results.

A08-8 technical evidence now includes the approved live smoke; final-head CI must
be observed before technical readiness. Owner accepted the documented limits and authorized merge/release tags on2026-12-13. Finalization-head CI must independently pass before merge. Public cloud deployment remains outside scope.
