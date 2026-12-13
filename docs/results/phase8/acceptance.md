# Phase 8 acceptance report

Status: **IMPLEMENTED — RELEASE INCOMPLETE / human release review required**.
This table is the commit-preparation snapshot. Latest exact-head CI evidence is
the [PR #7 Checks](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/7/checks);
do not infer a new head PASS from an older successful run.
No paid inference, benchmark rerun, merge, tag or public deployment. User chose MIT.
[Implementation](../../implementation/phase-8.md), [plan](../../superpowers/plans/2026-12-13-phase8-deployment-observability.md),
[Phase0–8 / SEC01–78 traceability](traceability.md),
[declared license inventory](license-inventory.json).

|Gate|State at commit preparation|Actual evidence and scope|
|---|---|---|
|A08-1 clean checkout bootstrap|PASS on validated source; final-head checks linked above|Multi-stage builds, explicit migration/bootstrap, packaged fake-provider stack; clean exported source regressions; actual fresh runner packaged flow passed on3194d0c (run49089568148/job151002766788)|
|A08-2 upload→ingest→chat|PARTIAL / live DeepSeek NOT_RUN|proxy-smoke.json, deployed-browser.log: actual Nginx/SPA/auth/worker/PG/Milvus/SSE/citations with fake providers; no live API permission|
|A08-3 reject insecure nonlocal|PASS within local TLS test scope|tls-config-check.json, tls-smoke.json, proxy-boundary.json plus negative contract tests; self-signed loopback certificate, not public deployment|
|A08-4 backup/restore|PASS|backup.log/restore-d.log: PG identity+ACL snapshot/binary hashes/replacement index verified in new namespace, writers not started before explicit operator switch|
|A08-5 PR + full CI|SEE exact-head PR Checks|Split workflows, actual platform/packaged jobs; no PASS until observed runs on pushed SHA|
|A08-6 safe observability|PASS local scope|Actual private metrics; promtool9rules and alert tests; failure/staleness/labels/hostports/RPC deadline regression|
|A08-7 reproducible README/portfolio|LOCAL CHECKED; review pending|Runbooks, license/notices, packaged UI/browser, synthetic demo; final fresh-runner build confirmation pending|
|A08-8 all mandatory gates|BLOCKED|A08-2 live subcase and final owner review remain open; A08-5 must have successful exact-head CI; no blanket DONE/v1 claim|

## Regression evidence

Final local checks: **62 evaluator, 264 backend (1 opt-in skip), 45 frontend tests PASS**; lint/typecheck and frontend build PASS. All test logs retain exact populations. Prior Phase7 values/grades were not changed.
The latest local full fresh infrastructure run after native JSON replacement passed
**155tests** in858.86s with1upstream deprecation warning. Before replacement155also
passed; the first postreplacement run on old development dependencies failed with
Milvus flush/load/rate-limit and timing-related downstream assertions. It remains
recorded as failed; targeted4Milvus/1session and clean full155separate runs are the
subsequent evidence. No timeouts/benchmark thresholds were loosened to obtain PASS.

Native JSON security tests verify absence of unsafe distribution, official codec
identity in three import orders/fresh interpreter, key-cache regression, released
memoryview rejection, strict error/Unicode/numeric/schema behavior and boundary
arrays/float64. The SDK and retrieval/score/filter contracts remain in their existing
unit/real-Milvus integration tests, using synthetic fixtures rather than frozen TEST.

Local Chromium:21existing regression cases plus1packaged SPA/Nginx case. Model cache
compatibility smoke used BGE/reranker CPU in network-none Docker with zero downloads
and no generation call. Linuxamd64 runtime was emulated locally; native platform CI
is explicitly separate. Synthetic smoke values are not new benchmark/quality claims.

## Security and package integrity

[Detailed investigation](security/investigation.md), [original/final audits](security/verification/),
[ADR0009](../../../docs/adr/0009-temporary-json-security-compatibility.md).
Release dependency scope includes all Python image groups core/corpus/models and
frontend runtime/build closure. Four originalorjson+42Pillow advisories are retained;
complete advisory audit has0findings/0skips. Earlier Linux scanner process-success skipped the CPU build and is not accepted as full coverage; see the [strict coverage correction](security/audit-coverage.md). Generic pip metadata's original PyMilvus Requires-Dist
name remains a documented compatibility exception; native distribution is absent,
safe replacement identity and every other active requirement are verified. No
unverified runtime monkey patch or advisory ignore is used.

All72original secret scanner findings were preserved and classified individually
as integrity digests, intentional synthetic canary/redaction fixture strings or
metric config text. They are not represented as a raw zero-finding scan. Exact line
hash/rule/path review bindings reject new/changed findings; no broad path exclusion.
These dispositions are AI-assisted technical review, not invented human attestations.

[Phase7 preservation receipt](verification/phase7-preservation.json): no changes to
frozen data, actual grades, official evaluator/results or SPEC;231raw execution paths
match original hashes. External627-file historical archive remains outside active
repo/Git. Never rewrite original execution fingerprint to current deployment code.

## Synthetic demo

A131.16-second packaged TLS/SPA recording was inspected at25/65/115seconds.
It uses fake providers and a disposable policy, with no network trace capture.
The ignored local video is not committed; [receipt/hash](verification/demo-receipt.json)
records its scope. It demonstrates navigation/citations/history, not model quality.

## Remaining explicit approvals

No additional approval is needed to review this Draft PR. A bounded live deployed
DeepSeek smoke would require a separately reviewed request/token/USD cap first;
this work makes0paid calls. Merge, tagv1.0, public release/cloud deployment and
removing evidence/volumes are not authorized. Keep Phase8 release IN_PROGRESS until
mandatory gates have real evidence and the user accepts it.
