# Final Phase 7 Pre-Merge Audit

2026-12-13, Asia/Ho_Chi_Minh. No inference API call, experiment rerun, grade change,
benchmark change, merge or Phase8 work. Judge remains Luna; human primary and
C/F/CR secondary; CP UNRELIABLE and AR DEV diagnostic-only remain unchanged.

## Findings and corrections

1. Historical627-file snapshot was incorrectly located inside the working tree.
   It is now outside Git at `~/.codex/archives/EKA/phase7-2026-12-13/`.
   Original archive SHA256, every member and282protected original bytes verify.
2. Official verification previously depended on extracting ignored local evidence
   from that snapshot. Official captures are now tracked individually, gzip encoded,
   and pinned by compressed/original-byte SHA256. Normal audit requires no archive,
   `.local`, `runs`, API key or historical evaluator. No raw score was changed.
3. Coverage-count explanations were insufficient. The [full313-ID map](test-coverage-map.md)
   lists every former87 evaluator and226 backend collected case.242retain named
   coverage,51are consolidated,20belong to retired workflows. Nine current safety
   cases and one standalone test were added; five backend disposition cases restored.
4. Independent review found optional archive filename configuration could still
   block normal audit. That coupling is removed and tested with a missing archive
   under an arbitrary filename.

## Acceptance evidence

All A07-1–A07-16 requirements are reconciled in the [gate matrix](../phase7-final/gates.md)
against SPEC V1.6 §11–13, including the SEC01–SEC78 environment-specific mapping.
Historical model/security/resource measurements retain their recorded scope;
current regression uses fake/scripted LLMs. The opt-in Linux resource skip is not
presented as a new Linux PASS. No numerical threshold was changed.

[Final evaluation](../evaluation.md) preserves retrieval, human, Ragas, security,
MT, latency/resource results and uncertainty. HTTP judge latency remains separate
from RAG browser/end-to-end latency. All human/secondary generation paired CIs
include0; no statistical improvement is asserted from the mean difference.
[Migration mapping](../../archive/phase7-migration-manifest.json) preserves original
execution hashes and separately records current source hashes.

## Verification and release boundary

Release logs, checkout checks and size accounting are recorded in this directory.
A clean source export is made from the staged Git tree, with no `.git`, local
runtime data or history archive, and exercises the official audit and regressions.
The Python environments supply installed dependencies only; source and fixtures
come from the export. CI separately installs locked dependencies on fresh runners.

Final commit SHA and all three CI jobs are reported after push on the existing
Draft PR. A report committed before that push cannot assert a future CI result;
GitHub Actions status on the exact head SHA is the authoritative final CI receipt.
No merge is authorized by this report.

Local release verification: **62 evaluator PASS;215 backend PASS +1 Linux opt-in skip;
45 frontend PASS; lint/format, mypy, typecheck and production build PASS.**
[Clean-checkout receipt](clean-checkout.json), [coverage map](test-coverage-map.md),
[size accounting](repository-size.json), [official audit](official-audit.json),
[separate history audit](history-audit.json). The previous full153 integration and21
browser regression results are retained with scope in the final acceptance report;
all configured CI jobs run again on the pushed head commit.

The Git tree had501 files/19,627,150bytes at f898f92. Candidate size is recorded in
repository-size.json (logs and this report can add small final metadata). The17.7MB
historical archive was never tracked and is now external. Official captured sources
use2,031,127compressed bytes. Git object history is preserved, so deleting active
files does not shrink the existing Git history; no misleading history-size saving
is claimed. Current code/config/CLI has no alternate judge or versioned duplicate
evaluator. Required upstream Ragas transitive packages remain in the unchanged lock.

Pre-merge blockers at report creation: only actual final-head remote CI remains to
be observed. No evaluation or local technical failure is concealed as PASS. Merge
and Phase8 require a subsequent user decision.
