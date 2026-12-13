# Phase 8 final acceptance evidence

**Implementation and local technical verification complete; final-head CI and owner
review are resolved separately.** This committed document is the preparation
snapshot. Read [PR #7 Checks](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/7/checks)
for the exact final head, not a previous commit's successful run. No merge, tag,
public deployment or fabricated human acceptance is performed.

[Implementation](../../implementation/phase-8.md), [approved plan](../../superpowers/plans/2026-12-13-phase8-deployment-observability.md),
[live/resource report](live/report.md), [Phase0–8 / SEC01–78 traceability](traceability.md),
[license inventory](license-inventory.json).

|Gate|Technical evidence at preparation|Evidence and limits|
|---|---|---|
|A08-1 clean checkout bootstrap|PASS validated source; final-head packaged CI required|Real clean-runner build/migrate/admin/proxy/restore evidence at3194d0c andead4cae; final CI uses explicit required model/thinking env. Live isolated real-model stack also booted; original setup failures retained.|
|A08-2 live upload→ingest→chat|PASS, owner-authorized profile|Three actual DeepSeek Flash cases (answerable/unanswerable/ACL) through real BGE/Milvus/R3/SSE/citations;4totalHTTPattempts incl.metadata,0retries. Historical Phase7 model/results unchanged.|
|A08-3 reject insecure nonlocal|PASS within local TLS scope|Production secure cookies/exact origins/trusted proxy, private services/metrics,22MB boundary and negative startup tests. Loopback self-signed TLS, not public hosting.|
|A08-4 backup/restore|PASS|Disposable PG identities/ACL/binary hashes and explicit verified replacement-index rebuild. No original/active/nonempty collection overwritten; writers not switched prematurely. Final CI repeats packaged roundtrip.|
|A08-5 PR + full CI|REQUIRES exact-head external conclusion|Default PG/Redis/unit/frontend, full155cross-store/21browser, packaged Compose/restore, native amd64/arm64 and strict audits. All9checks must complete successfully on final pushed SHA; report outcome in PR/handoff, not before observation.|
|A08-6 safe observability|PASS local scope|Closed labels, private endpoints, failed/stale collection behavior, bounded scan/RPC/retry tests, actual metrics and promtool9rules/alert tests. Resource logs are private synthetic operator artifacts, not public sensitive labels.|
|A08-7 reproducible README/portfolio|PASS with stated scope|Runbooks, MIT/third-party inventory, clean checkout, actual measured results/hardware/limitations and inspected131.16s synthetic demo. Image/model preparation documented; no unmeasured cloud/CV claim.|
|A08-8 mandatory technical gates|PENDING only final-head A08-5 verification; owner release acceptance separate|Phase0–7 accepted evidence retained; all78security IDs accounted for. Current live/model-migration/resource/integrity evidence completes prior gaps. Conditional tag/public release is not authorized.|

## Latest evidence

Local `make verify` PASS:62evaluator,298backend (1opt-in Linux memory-probe skip),
45frontend, lint/format/mypy/typecheck/build and read-only evaluation/live audits.
Independent pre-egress review findings were reproduced and fixed before any POST;
actual release provider payloads exactly match all3captured live requests offline.
Full local fresh integration155PASS; existing Chromium21and packaged1PASS. Required
final-head remote checks are external evidence, linked above. Original failed
attempts remain preserved; no acceptance/test threshold was loosened.

[Live result](live/results.json):4/5totalDeepSeekHTTPattempts,3generation,0retry,
known usage2082prompt/76completion,USD0.02369136full reservation. Off-peak estimated
USD0.000207372, not an invoice. Egress closed; explicit SSE unavailable control had
zero new provider attempts. No Luna, no Phase7 benchmark rerun or regrading.

Resource result: actual LinuxARM64 containers on Docker Desktop, all10services on
CPU affinity0,1 in a7.65GiB VM. Warm idle mean3.489GiB, sampled ingestion peak3.436GiB,
retrieval/reranking peak4.492GiB; no OOM/restart. Worker hit768MiB ceiling; readable
swap current178MiB. **Cloud2OCPU/12GB feasibility is a conditional forecast**, not
an actual cloud/swap-free/full-corpus capacity acceptance. Full scopes in live report.

## Security exception and integrity

[Investigation](security/investigation.md), [strict audit coverage correction](security/audit-coverage.md),
[ADR0009](../../adr/0009-temporary-json-security-compatibility.md).
Native vulnerable orjson absent; meteorjson/official compatibility identity verified;
Pillow official fixed13.0.0. All deployed core/corpus/models groups audited. Original
fourorjson+42Pillow advisories retained; strict Linux public-identity closure91packages,
0knownadvisories/0skips, no ignored vulnerabilities. Raw secret scan findings are
individually source-bound; never represented as zero raw findings or broadly ignored.

**Generic pip check FAILS one documented PyMilvus Requires-Dist name mismatch.**
The explicit uv substitution/runtime contract verifier passes with no other metadata
error. Do not relabel pip-check PASS, fake distribution metadata or waive the
exception silently. Meteorjson maintenance review deadline2027-05-31 remains.

[Fresh integrity receipt](live/phase7-integrity.json): external627-member archive and
all282original protected hash bindings verified;231raw execution paths unchanged;
frozen data, annotations, official evaluator/results and SPEC unchanged. Current
provider source changed only for owner-approved release thinking/model config;
[source migration](live/source-migration.json) preserves original experiment bytes.
[ADR0010](../../adr/0010-explicit-deployment-deepseek-model.md) records model availability,
explicit release migration and limits on transferring historical quality/security
probe claims. SEC19/20live injection results retain their old-model scope; this
three-case Flash smoke is not an exhaustive new model-safety evaluation. Keep that
qualification in owner release acceptance.

## Final owner handoff

Technical readiness is concluded only after all exact-head checks succeed. Updating
this report, automated smoke PASS and approved configuration decisions are not a
Human Review accept entry. No human rubric/review_log entry was added. PR stays
Draft for owner final review; merge/tag/public release/cloud deployment require
separate instructions. The completed smoke approval is closed and cannot be reused.
