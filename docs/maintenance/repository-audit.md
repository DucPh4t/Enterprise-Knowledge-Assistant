# Repository maintenance audit

Updated 2026-12-15 (Asia/Ho_Chi_Minh). Branch `feature/repository-polish`, PR8;
merge remains an owner decision. Product architecture and serving source are unchanged.
No inference API, benchmark, feature or Phase9 work is included.

## Cleanup scope

The initial recursive audit examined57,773 file entries/6,606 directories,715tracked
files,80tracked subdirectories and49direct dependency declarations. Hidden/ignored
and vendor/runtime trees were inventoried without following symlinks outside the
repository; vendor source was not manually reviewed line by line. Imports,
framework/CLI entrypoints and exact references informed retention decisions.

- Deleted648 untracked, regenerable cache/OS files:286,107,155logical bytes.
  This is not a physical free-space claim; tests regenerate caches.
- Relocated288 coding-agent records byte-identically into ignored local history.
  The155,000-byte failed-integration raw log remains at its original receipt-bound path.
- Kept all official results/raw evidence, data, annotations, ADRs and reviewed plans,
  including ten duplicate-byte evidence groups and two protected OS-metadata files.
- Kept all49declared dependencies and existing runtime source boundaries; no confirmed
  dead module/dependency justified speculative removal or a broad refactor.
- Rewrote README as English product documentation, removed the personal checkout
  path from the active demo guide, and moved future smoke receipts to ignored
  `.local/phase8/verification/` instead of coding-agent state.

Initial branch audit found only local/remote main, no stale or remaining codex phase
branches to recreate/rename. Both original annotated release tag objects remain
unchanged. Historical workstation paths in immutable execution/review records are
preserved; active operating instructions are portable.

## Detailed inventories stay local

The four detailed TSVs are maintenance working papers, not product documentation
or official experiment evidence. Before removing them from the tracked tree, exact
original bytes were copied read-only to:

`.local/repository-polish/retained-tsv/fff80b5b97cfd7c13830780dd61f439579008a95/`

The retained files are `tracked-file-audit.tsv`, `directory-audit.tsv`,
`dependency-audit.tsv` and `local-file-actions.tsv`. The last includes cache and agent
record paths and has no role in the serving application or official evaluator.
[Audit summary](audit-summary.json) records each original path, size, SHA256, retained
path and source commit. The local retention manifest records the same hashes.

A clean checkout does not require those ignored copies. Their originals remain
reachable in Git history at `fff80b5`; for inspection, use for example:

```sh
git show fff80b5:docs/maintenance/local-file-actions.tsv
```

No original file/hash or closed PR was rewritten. Compact maintenance decisions and
verification remain tracked; the inventory rows themselves do not.

## Historical source audit: root cause and fix

The original guard treated every changed path under two prefixes as migrated,
while rejecting the legitimate Phase8 model-service change. It neither bound those
prefix exemptions to exact accepted blobs nor reconciled the later serving release.

The replacement [migration contract](../../evaluation/ragas/source-migrations.json)
is hash-pinned in the verifier and binds exact paths to original SHA256, target
location/hash and accepted commit. It leaves the immutable historical manifest,
archive, frozen data, annotations and results untouched.

Two existing accepted commits are the trust anchors:

- Phase7 merge `646f140`: canonical evaluator/retired-document migration, supported
  by the original migration manifest and human acceptance evidence at that commit.
- Phase8 merge `8c9a5f1`: all15serving-source transitions from Phase7, supported by
  the actual Phase8 human-confirmed acceptance document and accepted Git tree.

All51protected historical migrations are explicit:38archive-only records,
12canonical active targets and one Phase8 serving replacement. Archive-only records
still require the original bytes in the627-member immutable archive and absence
of the retired path both at the approved commit and in the current tree. Active
targets must match the approved Git blob and current bytes. There is no prefix or
wildcard exemption. All231other protected paths and231raw execution paths remain
subject to their original hashes.

The verifier also compares the complete85-file serving-source inventory with the
accepted Phase8 tree and validates all15original→migrated source transitions.
Unapproved edits/additions, rollback to pre-migration serving bytes, missing Git
objects or approval documents, mismatched originals/targets, symlinks and retired
path reintroduction fail closed. Filesystem enumeration includes native modules,
resources and directories, not just Python filenames. Generated CPython/pytest
bytecode is accepted only at exact derived cache paths with headers and complete
payload reproduced from approved source (including the installed pytest rewrite
when applicable). Cache contents are never loaded or executed; unsupported caches
fail rather than receiving a directory/prefix exemption. Original archive verification is mandatory even
when source migration evidence is otherwise valid. Archived code is read as bytes,
never imported/executed; the verifier explicitly disables Git lazy-fetch and credential prompts, so missing
objects fail locally without a network/credential fallback.

The optional command `make ragas-history-audit` requires the original external
archive, original local raw records and local Git objects for both accepted commits, using Git with
`--no-lazy-fetch` support. Unsupported Git fails closed.
Missing prerequisites remain FAIL, not skip/PASS. CI fetches complete Git history
for the isolated evaluator's real contract test; synthetic regression fixtures
exercise failure paths without requiring the external archive. The default
`make eval` remains an archive-independent captured-result audit.

## Verification and review

Current results are in [audit-summary.json](audit-summary.json), with exact-head CI
in PR8. Verification covers migration authorization/tamper/missing-evidence cases,
strict schemas and source paths, offline evaluator/backend/frontend regressions,
lint/typecheck/build, read-only official/historical audits, docs/references, source
secret scans and release-tag retention. CI is reported after observation, never
preclaimed. Pipeline metrics/denominators in README are checked against the official
evaluation report without recomputing experiments or altering scores.

No approved serving file, immutable historical artifact or original experimental
hash was changed to make the audit pass. Future serving-source changes require a
new explicit reviewed migration contract; this fix does not authorize them.
