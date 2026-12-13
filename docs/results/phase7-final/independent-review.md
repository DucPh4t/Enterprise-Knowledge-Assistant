# Independent cleanup review and resolution

Reviewer: fresh-context `phase7_cleanup_review`, read-only. No API/experiment or
source mutation. Reviewed canonical package/CLI, original archive bindings, input
ACL/version/order, statistics/acceptance, tests and docs against the explicit user
request and SPEC V1.6. Final migration/release documents were completed afterward
and checked by the executor; do not claim they received an additional reviewer.

1. **P1 clean-checkout test dependency.** A captured official audit test used the
   real local root, requiring ignored raw runs/chunks absent from checkout. Fixed
   to use `official_root`: it restores byte-verified archive data into a temporary
   fixture root and copies canonical official records. Tests import current code,
   never execute archived implementation. Final captured audit passes there.
2. **P2 raw provenance only self-consistent.** The sibling raw manifest could be
   resealed after changing execution `code_commit`, because TEST paths were not in
   original protected282. Added direct archive-to-live equality for **every captured
   `runs/` path**, including TEST protocol/manifest/ledger and approval/observer.
   RED reproduction disables this guard and confirms the tampered/resealed
   provenance is accepted; restoring the guard makes it fail closed. The regression
   test preserves/restores only its temporary fixture bytes.

Executor verification also found direct-script namespace shadowing of upstream
Ragas after renaming `evaluation/ragas`. Added a subprocess CLI test, observed
RED, removed only the script directory from sys.path before upstream import,
then verified `python evaluation/run_ragas.py --help` and `make ragas-audit` GREEN.
Only actual root is inserted. Module imports and native prompt/hash checks remain
unchanged. Additional factory guard rejects unsupported judges before client use.

All findings are resolved with tests; no experimental response, annotation,
reference or metric threshold was modified. Historical evaluator hashes remain
historical, and the canonical code has a separate current source fingerprint.

Remaining scope limits: archive hashes detect drift and retain provenance, not a
claim of external WORM or protection against an adversary rewriting code+all local
hashes. Remote final-head CI has not been run in this local/uncommitted task.
Pinned Linux resource probes and real-model security evidence retain historical
scope; model-free regressions do not relabel them as newly rerun experiments.

## Final pre-merge review (subsequent)

Fresh-context `premerge_independent_review` inspected standalone sources, acceptance,
ACL/version, gateway, quota and execution/recovery.62 offline cases passed with
sockets blocked. One P2 finding: optional archive basename configuration still
blocked normal audit. Fixed by separating original archive identity metadata from
the optional external file path; standalone test now uses an arbitrary missing
archive filename. No additional important findings were reported.

The earlier archive-based fixture design above is historical review history;
current fixtures use only tracked canonical captures, and official audit does not
extract the history archive. Source pinning enforces the same immutable raw bytes.
The synthetic dispatch E2E now stubs only Git provenance to a clearly named fixture
so source exports without `.git` also run; real dispatch retains Git provenance.
