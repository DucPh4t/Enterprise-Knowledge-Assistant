# Final project release v1.0

The repository owner explicitly accepted Phase8 on2026-12-13, including the final
acceptance report, ADR0009 and ADR0010. This is an actual human-confirmed release
decision following AI-assisted implementation/review. The owner authorized PR7
Ready→merge, local main synchronization, annotated `phase-8-complete` and `v1.0`
tags, and removal of branches only after verifying that their commits are merged.

## Acceptance and remaining release interlock

Phase0–8 evidence is reconciled in [traceability](traceability.md) and
[acceptance](acceptance.md); Phase9 is outside scope. Baseline528ff88 has9/9
successful checks. The finalization commit must independently have9/9successful
exact-head checks before merge; the main push must also be inspected before release
tags are finalized. The final handoff records actual commit/tag/CI receipts. This
file cannot contain its own future commit hash or preclaim those operations.

Use [PR7](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/7),
[Actions](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions), and the
remote annotated Git tags to resolve the exact released revision. Both tags must
peel to the accepted main merge commit. Preserve prior commits/PRs/tags; never
rewrite history or force-push. Safe branch deletion does not delete commits reachable
from main. Unmerged work must be retained under a non-`codex/` branch name if found.

## Accepted technical limitations

- Generic `pip check` FAILS one original PyMilvus dependency-name metadata exception.
  [ADR0009](../../adr/0009-temporary-json-security-compatibility.md) documents the
  official native meteorjson compatibility replacement. Strict audited dependency
  closure is91packages/0knownadvisories/0skips at the recorded scan; runtime verifier
  rejects other unmet requirements. Maintenance review deadline2027-05-31 remains.
- Actual Docker Desktop ARM64/two-core-affinity measurements include worker pressure
  at768MiB and readable swap around178MiB. Warm idle mean3.489GiB and sampled
  retrieval/rerank peak4.492GiB are scoped measurements; cloud2OCPU/12GB is a
  conditional forecast, not measured cloud/full-corpus/swap-free capacity.
- [ADR0010](../../adr/0010-explicit-deployment-deepseek-model.md) selects release Flash,
  thinking disabled, after approved three-case synthetic live smoke. Historical
  Phase7 DeepSeek results and SEC19/20 probes are unchanged; they do not establish
  exhaustive Flash quality/safety. N=3 deployment latency has no p95/CI claim.
- Human evaluation remains primary; Luna C/F/CR are secondary, CP is UNRELIABLE and
  AR DEV-only. Generation-quality paired CIs include0; no significant improvement
  is inferred from mean differences. Judge HTTP and RAG end-to-end latency remain
  distinct. See [evaluation](../evaluation.md).
- Linux parser memory probe remains an opt-in skip; it is not upgraded to PASS.
  Actual owner-recorded portfolio video is deferred, with no placeholder link.

## Finalization repository audit

Fresh offline verification:62 evaluator tests,298 backend passes/1 opt-in skip,
45 frontend tests, lint/typecheck/build and read-only captured evaluation/live
integrity audits PASS. No API call or experiment was made. The original55-file
raw evidence manifest and75-file derived delivery manifest verify unchanged.

Filesystem link audit examined158 Markdown documents/1,595 local links. Active
README, release/acceptance, architecture, runbooks, ADR and Phase8 implementation
links resolve. Historical review packets contain1,360 original workstation-absolute
references: these remain historical portability limitations and are preserved
verbatim rather than rewriting the accepted review trail. External website
availability is not guaranteed by this filesystem audit.

Source-only Gitleaks scan:78 raw findings,0 unresolved after exact-source existing
non-secret classification,0 suppressed. No tracked file exceeds10MB; ignored env,
weights, private runtime/recordings are excluded from the source scan and release.
Current Makefile/CI/CLI imports and Ruff unused-import checks pass; no proven dead
release implementation requires deletion. Operator-only smoke/resource/recording
utilities remain reproducibility tools, not automatically executed release steps.
Official/historical artifacts are intentionally retained; no speculative deletion
or executable refactor was made during finalization. MIT and component-specific
third-party notices remain distinct.

## Handoff

[Architecture](../../architecture.md), [start/login/manual demo](../../runbooks/demo.md),
[deployment](../../runbooks/deployment.md), [backup/restore](../../runbooks/backup-restore.md),
[MIT license](../../../LICENSE), [third-party notices](../../../THIRD_PARTY_NOTICES.md).
Top-level code is in `backend/`, `frontend/`, `evaluation/`; runtime definitions in
`infra/`; operations/audits in `scripts/`; frozen inputs in `data/`; specifications,
ADRs, runbooks and official results in `docs/` plus the root SPEC. Private runtime
state, secrets, weights and personal recordings are ignored and are not release
assets. Historical official evidence is preserved rather than deleted as clutter.

No inference request, benchmark rerun, cloud24/7 deployment or Phase9 is authorized
by this finalization. Stop afterv1.0.
