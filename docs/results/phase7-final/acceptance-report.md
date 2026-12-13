# Final Phase7 acceptance and cleanup report

2026-12-13, Asia/Ho_Chi_Minh. **Ragas TEST T8 is human-confirmed. Cleanup and local
verification are complete; these changes are ready for your pre-merge review.**
No external API call or experiment was run during this finalization. No merge,
Git-history rewrite or Phase8 implementation occurred.

## Acceptance decision

The user explicitly accepted the reported TEST results, conditional on final
integrity and corresponding gates. The original audit passed:360/360observations,
284valid,76N/A,0invalid,360requests,0retries,282protected hashes unchanged before
migration. T0–T7 had evidence; [actual T8 acceptance](../ragas/acceptance.json) records
that decision and its conditions. Its pre-cleanup `migration_release_verification`
field remains historical; this release report and [verification receipt](verification.json)
record subsequent cleanup completion separately.

Only `cx/gpt-6-luna` via9Router/CodexOAuth is an official judge. Correctness,
Faithfulness and Context Recall are the three official secondary metrics;
Context Precision remains UNRELIABLE and Answer Relevancy recorded DEV diagnostic
only. Human evaluation remains primary. Rubric/control drafting and analysis were
AI-assisted; actual grades, confirmations, metric selection and acceptance are
human-confirmed. No AI-generated new human grade or accept entry was created.

## Integrated results and uncertainty

[Final evaluation report](../evaluation.md) consolidates retrievalR0–R5, all120ST/
90MT human ratings, RagasR0/R3, security, latency/resources and failure analysis.
Machine data and original source hashes: [summary.json](summary.json).

|Secondary metric|R0 mean; valid/N/A|R3 mean; valid/N/A|
|---|---|---|
|Correctness|0.875000;60/0|0.908333;60/0|
|Faithfulness|0.972973;37/23|0.981136;39/21|
|Context Recall|0.856061;44/16|0.875000;44/16|

Each mode/metric planned/completed60;0invalid throughout. C matches all120human
scores. Six F disagreements and21partial/failure cases remain visible with
native reasoning/full contexts. Human F includes wrong refusals; native F excludes
them, so their means have different denominators. No TEST human CR claim labels
were invented. All generation human/Ragas paired95%CIs include0; no statistically
conclusive generation improvement is claimed. Retrieval comparisons retain their
own positive110-query population, family clusters and unadjusted paired CIs.

Judge HTTP p50/p95≈3,166.8/7,705.7ms is separate from historical browser first-visible
RAG p50/p95≈19,599.8/25,395.8ms and ChatService end-to-end19,657.7/25,512.7ms.
Resource/process/container scopes and older timing overlap are explicit. Means,
conditional denominators and p95 values are not pooled across these populations.

## Archive and migration

Created and byte-verified **before any cleanup**:627files,17,717,818bytes,
SHA256 `a6cda439e4ffb6511b41e5377ccf9200a2756c300e779ee25cd71401113c92c6`.
It contains original source/protocols, historical pilot, raw evidence, cumulative
ledgers and every original protected byte. [Archive guide](../../archive/README.md),
[original manifest](../../archive/phase7-history-manifest.json),
[old/new migration manifest](../../archive/phase7-migration-manifest.json).

- **282/282original protected bytes preserved and verified in archive.**232remain
  byte-identical at original active paths;50code/doc originals were migrated or
  replaced. This is not falsely reported as282current paths unchanged.
- All captured `runs/` files are checked directly against archived SHA256,
  including TEST protocol, provenance, raw manifest, scope quota and approvals.
  Frozen benchmark/corpus, human annotations and official observations are unchanged.
- Active evaluator is `evaluation/ragas`, with one `evaluation/run_ragas.py` CLI.
  Superseded provider/scorer/research/pilot/embedding-adapter code and duplicate
  entrypoints are archive-only; old source execution hashes are never replaced
  with new hashes. Legacy raw directory names remain provenance, not active code.
- Current README/STATUS/CHANGELOG/protocol/implementation report use the official
  architecture. Historical source reports remain archive members or unchanged
  captured data; original CP FAIL/status fields are not rewritten.
- No obsolete standalone provider dependency was present in the isolated lock.
  Required upstream/transitive packages remain; offline lock and installed-package
  consistency checks pass. No dependency/model download occurred.

The official evaluator now uses tracked, hash-pinned captures and works without
the external history archive, `.local/` or `runs/`. `make ragas-audit` is read-only;
`make ragas-history-audit` separately checks external historical retention.
See the [pre-merge audit](../phase7-premerge/README.md) for checkout verification,
repository-size accounting and the exhaustive test identity migration.

## Final checks

|Check|Result|
|---|---|
|Canonical Ragas regression|62 PASS; synthetic/mock transport, real sockets blocked|
|Backend units|215 PASS;1 existing opt-in Linux memory-probe skip|
|Frontend units|45 PASS|
|PostgreSQL/Redis/Milvus integrations|153 PASS,868.57s; external LLM/judge disabled|
|Playwright Chromium regression|21 PASS,43.3s; fake-LLM fixtures|
|Ruff/format + mypy + frontend typecheck|PASS;29evaluator files,130backend files,80mypy sources|
|Frontend production build|PASS|
|Dependency lock / installed compatibility|PASS offline|
|Human result recomputation|210grades, denominator/N/A/propagation/paired outputs exactly match|
|Primary ranking/latency evidence audit|PASS from preserved artifacts; no experiment rerun|
|Canonical source/prompt/trace/ledger audit|PASS;360native prompt/output bindings, T8confirmed|
|Migration/archive/import/CLI/current docs links|PASS; detailed verification receipt linked above|

The previous87 evaluator cases and225 backend passes are reconciled by individual
collected ID in the [coverage map](../phase7-premerge/test-coverage-map.md).
This audit restored critical safety cases and five backend disposition cases;
counts alone are not used to assert equivalent coverage. The existing Linux
opt-in skip and upstream deprecation warning remain explicit.

[Independent review](independent-review.md): two concrete findings fixed—clean-CI
fixture restoration and direct immutable-archive binding of raw provenance.
Final artifact/link/migration checks were completed afterward by the executor,
not falsely claimed as an additional independent review. [A07 gate matrix](gates.md)
and [machine gate record](gates.json) distinguish verified evidence and scope.

## Remaining pre-merge action

No missing local technical gate is hidden or marked PASS without evidence.
Remote CI for the final commit has **not run** in this local/uncommitted task;
this report does not claim it passed or authorize merge. The final SHA and remote CI status will be reported separately after commit/push;
review is still required before merge. Phase8 remains
unimplemented. All accepted experiment results and limitations are preserved.
