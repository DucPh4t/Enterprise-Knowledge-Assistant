# Repository cleanup and portfolio audit

Date: 2026-12-14 (Asia/Ho_Chi_Minh). Baseline: `v1.0` / main `8c9a5f1`.
Work branch: `feature/repository-polish`; this report does not authorize merge.
No inference API, model benchmark, feature work or Phase9 is part of this change.
Release tags, closed PRs, Git history, SPEC and official experiment bytes are retained.

## Method and coverage

The recursive inventory visited **57,773 file entries and 6,606 directories**,
including ignored/hidden files. Symlinks were inventoried without following them
outside the repository. Sizes below are logical file lengths, not unique physical
storage: installed environments/download caches may share hard links.

All **715 original tracked files**, **80 tracked subdirectories**, **214 Python
modules** and **49 direct dependency declarations** were classified. Python files
parsed without syntax errors. Reference review combined exact-path/module mentions,
AST imports, TypeScript imports, Makefile/CLI/CI entrypoints and framework discovery.
A missing literal caller is not proof of dead code: routes, migrations, tests,
providers, dynamic ORM registries and manual operator tools have independent roles.
No broad architecture refactor or dependency removal was justified by this evidence.

The metadata inventory covers vendor/runtime trees recursively; it is not a manual
line-by-line audit of third-party installed source. Dependencies were reviewed from
manifests/usage bindings and existing locked security contracts. No new vulnerability
advisory lookup or provider call was performed by this audit.

| Audit artifact | Contents |
|---|---|
| [Tracked file audit](tracked-file-audit.tsv) | Every original tracked path, function, inbound reference/entrypoint, keep/change decision, reason and risk |
| [Directory review](directory-audit.tsv) | Every original tracked subdirectory, responsibility and boundary decision |
| [Dependency review](dependency-audit.tsv) | All49 direct runtime/build/dev/model/evaluator/frontend declarations and concrete uses |
| [Local file actions](local-file-actions.tsv) | Exact648 deleted local paths and288 relocated agent-record paths, destinations, reasons, sizes and risk |
| [Machine summary](audit-summary.json) | Baseline counts, duplicate groups, retention and verification scope |

The complete local per-file metadata, original tracked SHA256 snapshot, reference
graph, private-env metadata and per-file before/after movement hashes are retained
under ignored `.local/repository-polish/`. They are local audit material, not required
by a clean checkout or served by the application. No secret values are included in
this public report or the tables.

## Branch and release retention

Initial local branches: only `main`. Remote heads: only `main`. Fetch/prune found no
stale remote-tracking branch, no remaining `codex/phase-*`, and no unmerged branch
to rename/delete. The requested `feature/repository-polish` was created from main;
previously deleted branches were not recreated. No closed PR was edited.

Both annotated `v1.0` and `phase-8-complete` continue to target the original accepted
main merge. Their tag objects are unchanged. Existing feature/security commits
remain reachable from that main history; no rebase, amend, reset or force push.

## Decisions by file class

| Path / class | Function and reference | Decision / reason | Risk |
|---|---|---|---|
| SPEC, `data/synthetic/`, `data/benchmark/`, labels/review logs | Canonical policies, frozen inputs, review decisions, benchmark locks | KEEP exactly; excluded from deletion/migration | High if changed |
| `docs/results/`, evaluator captures/fixtures, `docs/archive/` manifests | Official results/raw traces, calibration, quotas, source/annotation bindings | KEEP exactly, including failed runs and captured logs | High if changed |
| `docs/adr/`, implementation reports and reviewed `docs/superpowers/` plans | Design/security decisions and accepted implementation history | KEEP; reviewed plans are evidence, not disposable agent scratch files | High/medium |
| Ten byte-identical tracked groups | Separate scopes/run receipts or intentionally repeated immutable captures | KEEP all; byte equality does not make provenance interchangeable | High if deduplicated |
| `backend/app/`, migrations, frontend source, canonical evaluator | Runtime/framework-discovered modules and tested interfaces | KEEP structure; no confirmed dead module or duplicated implementation | Medium |
| Makefile, CI, Dockerfiles, Compose, observability config | Build/operator/framework entrypoints | KEEP; verified dependencies/imports/profile relationships | Medium |
| `scripts/phase8/smoke_proxy.py` | Imported by packaged CI helper | CHANGE only output receipt from agent namespace to ignored `.local/phase8/verification/`; unchanged HTTP/ACL/SSE checks | Low |
| `scripts/phase8/smoke_models.py` | Explicit manual pinned-model compatibility check | KEEP; optional tool, not an automatically called runtime dependency | Medium |
| `scripts/phase8/record_demo.mjs` | Historical synthetic fixture recording reproduction | KEEP as explicit operator utility; not run and not advertised as a new real portfolio video | Medium |
| Other corpus/evaluation/operator scripts | Makefile, tests, explicit CLI or original execution provenance | KEEP; no speculative deletion based on age/name | Medium |
| `.superpowers/**` agent state | Local coding-agent execution records, not product modules | MOVE288 files byte-for-byte to `.local/agent-history/superpowers/`; add root ignore rule | Low, exact hashes verified |
| `.superpowers/.../security-integration-all.log` | Hash-bound by official failed-integration receipt | KEEP at original path;155,000bytes matched original SHA before/after cleanup | High if removed/moved |
| Tool `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache` outside vendor/raw trees | Generated local interpreter/test/type/lint state | DELETE644 baseline files; no tracked/protected source | Low, regenerated by checks |
| Unbound `.DS_Store` | OS directory metadata | DELETE4 local files only; preserve2 historical protected benchmark metadata files | Low/high distinction |
| `.venv/`, `node_modules/`, `.cache/uv` | Installed/locked dependency environments and cached distributions | KEEP; needed for offline checks, deleting does not remove a declared dependency | Medium |
| `.local/`, `runs/`, generated corpus/fixtures, videos, backups and binary/index state | Private runtime or historical evidence | KEEP; no volumes, quota ledgers, model weights, user data or raw execution evidence deleted | High |
| `frontend/dist/`, browser last-run metadata | Rebuildable local output, potentially in use by the owner's open local demo | KEEP; build verification may refresh it; never stage it | Low |
| Four private env files | Local credentials/configuration | KEEP ignored at0600; Docker excludes env/private directories; no values logged or committed | High if exposed |
| `docs/runbooks/demo.md` personal checkout path | Active user instructions | REMOVE host-specific cd; keep the documented repository-root starting point | Low |
| Historical workstation-absolute paths in accepted packets/logs | Original review/execution provenance | KEEP original bytes; not current setup instructions | High if rewritten |
| README | Public product entrypoint | REWRITE in English: architecture/pipeline/features/stack/evaluation/setup/testing/security/limits; no placeholder media | Low |

## Before and after

| Item | Baseline | Cleanup disposition |
|---|---:|---|
| Original tracked files |715 /20,968,035logical bytes |0deleted,0moved;4existing files amended; audit documents added |
| Local regenerable cache/OS files |648 /286,107,155logical bytes |Deleted; approximately272.85MiB logical payload, not a physical free-space claim |
| Agent records relocated |288 /3,530,153bytes |Preserved and hash-verified in ignored local history |
| Bound agent raw log |1 /155,000bytes |Unchanged at original path |
| Installed dependencies |32,222entries /887,968,975logical bytes |Preserved |
| Dependency download cache |11,800entries /424,322,531logical bytes |Preserved for offline reproducibility |
| Direct dependency declarations |49 |0removed or repinned; all have runtime/tool/test/security roles |
| Identical tracked groups |10 |All preserved with original provenance |
| Inference/benchmark activity |0 /0 |No new activity |

Audit tables deliberately add a small amount of tracked documentation. This is not
reported as a smaller Git repository: historical objects and official evidence
remain, and no Git garbage collection/history pruning was attempted. Full working
copy counts change during tests because tools regenerate caches; baseline deletions
are distinct from final on-disk occupancy. The machine summary records final tracked
size and fresh verification results after checks finish.

## Structure and documentation review

Backend separates HTTP/auth admission, services, domain contracts, persistence,
providers, ingestion/retrieval/generation, private storage and workers. Frontend
separates pages, reusable components and typed auth/SSE client modules. Evaluation
is isolated from serving, with one canonical Ragas package and a separate locked
judge environment. Infrastructure profiles/configuration and operator scripts have
distinct responsibilities. Migrations, tests and assets are framework/tool inputs,
not dead code. No large source move is proposed.

Historical phase reports intentionally describe the state when written. The README
now presents the product and links to those records with correct scope. Benchmark
counts/eligibility, conditional human/Ragas means and confidence intervals are copied
from accepted results without recalculation or favorable rewording. The deployment
smoke model remains distinct from historical generation-quality evaluation.

## Verification

Verification is recorded in [audit-summary.json](audit-summary.json) and the PR
checks on the exact pushed head. It covers offline lint/typecheck/unit/build,
read-only captured-result audits, changed-output-path probe, import/entrypoint and
Compose/reference checks, current-tree secret scan, protected-source comparisons
and tag-object retention. CI results are reported only after observation; omitted,
skipped or pending checks are not PASS. No live stack, inference provider, benchmark
or historical experiment is rerun by the local cleanup verification.

## Pre-existing optional history-audit finding

`make ragas-history-audit` was executed and **FAILS** at
`backend/app/model_service_main.py`: its legacy retention guard permits earlier
evaluator/doc migrations but does not recognize later approved Phase8 serving-source
changes. The rejected file exactly matches `v1.0`, so this is not a cleanup-induced
source change. The guard and original manifests were deliberately not weakened or
rewritten to make this command pass. It remains an open maintenance finding.

Independent immutable-archive verification PASS:627members/282original protected
hashes. All231historical raw execution paths match archived hashes; official
captured-result audit PASS independently of the optional historical source guard.
All447tracked data/evaluation/results/ADR/history-manifest/SPEC paths protected by
this cleanup comparison match the baseline bytes. The current serving-source
identity is distinct from the original Phase7 execution source, as recorded in
Phase8. No claim that282current active paths are identical is made.
