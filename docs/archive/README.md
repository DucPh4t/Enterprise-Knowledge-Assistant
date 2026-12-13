# Immutable Phase7 pre-cleanup history

The external `phase7-evaluation-history-2026-12-13.tar.gz`
is the verified pre-cleanup snapshot:627files,17,717,818bytes,
SHA256 `a6cda439e4ffb6511b41e5377ccf9200a2756c300e779ee25cd71401113c92c6`.
[Original manifest](phase7-history-manifest.json) records every member SHA256,
all282original protected hashes, the dependency graph and planned old/new paths.
The archive/manifest were made read-only and are never regenerated in place.
This is hash-based immutable retention, not a claim of external WORM/signature.

It includes historical protocols, pilot outputs, cumulative quota ledgers,
original evaluator source/dependency locks, drafts, annotations, raw DEV/TEST
traces and the pre-acceptance documents. Historical provider-specific and
superseded evaluator code exists **only as archive data**, not a supported active
implementation. Never import/execute it as a fallback. Secrets/.env/auth database,
model weights and caches were excluded. No Git history was rewritten.

[Migration manifest](phase7-migration-manifest.json) distinguishes original hash,
retained active bytes, retired archived bytes, new path and current hash. Never
replace an original execution code hash with a new source hash. The original
TEST fingerprint remains08f0499f8dbb63c360cf930701996a78db5d638287a3c3bb1e62fcede466f32e.

Raw official execution/frozen benchmark/human annotation paths were preserved.
Byte-identical selected official evidence is additionally indexed under
`docs/results/ragas/evidence-manifest.json`; deterministic DEV case/label
materializations are checked against original captured source/annotations.
`make ragas-audit` verifies this lineage and actual scores without network calls.

To inspect one historical document, use the archive member path listed in the
manifest, for example `tar -xOf <archive> docs/results/ragas/...`. Restore an entire
historical checkout into a separate directory if needed; never overwrite the
current migrated implementation or rewrite raw provenance.

The archive is outside the active repository at
`~/.codex/archives/EKA/phase7-2026-12-13/phase7-evaluation-history-2026-12-13.tar.gz`.
It is not tracked in Git. Set `EKA_HISTORY_ARCHIVE` to another copy when needed.
Only the small original hash manifest and migration mapping are tracked here.

A clean checkout runs `make ragas-audit` directly: all official immutable records
are tracked under `docs/results/ragas/sources/`, individually gzip-compressed with
compressed and original-byte hashes. No historical archive, `.local/`, `runs/`,
restore step or API credential is required. The official evaluator never imports
or extracts historical code.

`make ragas-history-audit` is a separate optional retention audit requiring the
external archive and original local raw files. Missing historical material fails
that explicit audit, but does not prevent official result verification.
