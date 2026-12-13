# Final Phase 8 live smoke and resource report

**Live operational result: PASS, 3/3 cases.** Execution is closed. This is a minimal
synthetic deployment check, not a Phase 7 rerun, quality benchmark or cloud test.
Owner approved the live cap, Flash smoke choice, and subsequent release configuration
migration. These approvals are distinct from final human acceptance of this report.

[Protocol](protocol.md), [raw evidence manifest](evidence-manifest.json),
[offline results](results.json), [runtime environment](environment.json),
[independent review](independent-review.md), [ADR0010](../../../adr/0010-explicit-deployment-deepseek-model.md).
Reproduce offline: `backend/.venv/bin/python scripts/phase8/audit_live_results.py`.
It checks hashes, actual requests/usage, ACL/citation identities, closed egress and
complete ten-service resource cohorts. No network or inference call is performed.

## Actual pipeline and scope

A new `eka-p8-live` Compose namespace used private PG/Redis/Milvus/etcd/MinIO,
shared real BGE-M3 and reranker, real worker/reconciler, nonroot API and Nginx TLS.
Only loopback19443 was published. Two disposable synthetic policies were uploaded
through authenticated HTTPS; both became READY (public25.87s, restricted10.31s,
including cold setup). No frozen source or benchmark was ingested/rebuilt.

Three fresh conversations used the unchanged R3/ACL/version/context path at
concurrency1. The current product reranks in both retriever and ChatService;
measurements include that behavior. DeepSeek is non-streaming internally; output
was validated and persisted before application SSE delta/citations/done. This is
not token-level model streaming. Each case has an actual matching POST trace and
known usage; a local no-context abstention alone cannot earn live PASS.

|Case|Expected and observed|DeepSeek HTTP|Full request end-to-end|SSE first-delta receipt|
|---|---|---:|---:|---:|
|Answerable|Seventeen annual-leave days; public document/version citation and source drilldown200|866.84ms|8,775.87ms|8,761.59ms|
|Unanswerable|insufficient_evidence; no citations|722.45ms|4,230.42ms|See raw capture|
|ACL denied|insufficient_evidence; no citations; denied fixture absent from actual outbound payload|404.15ms|3,079.11ms|See raw capture|

General employee GET document/download returned404; authorized admin returned200.
Denied code, restricted title, document ID and version ID are absent from every
actual prompt and unauthorized answer. Positive citations bind the exact public
uploaded version; no gold/reference injection. The public/restricted controls are
isolated synthetic facts, not changes to enterprise policy or human rubric scores.

Latency n=3: min3,079.11ms / median4,230.42ms / max8,775.87ms. **No p95 or confidence
interval is estimated from three requests.** Cold reranker loading is included in
the first case; no warmup was excluded. Pre-egress intervals7,823.01/3,426.26/2,613.51ms
include retrieval/reranking, PG/ACL/context and orchestration; they are not exclusive
model stage measurements. Raw `first_visible_ms` means HTTP SSE consumer first delta,
not browser paint. DeepSeek HTTP latency is distinct from RAG end-to-end and from
historical Luna judge HTTP latency. No Phase 7 latency result was replaced.

## Attempts, token reservation, usage and cost

Approved: maximum5DeepSeek HTTP attempts including retries, USD0.10, synthetic only.
Observed: **4/5 total = 1 metadata GET + 3 completion POSTs; 0 retries; 0 unknown usage**.
One remaining attempt was deliberately not used. No Luna or other provider call.

Before each POST the locked, fsynced ledger reserved the actual UTF-8 payload byte
length plus framing margin, capped at12,000input units and512output tokens, using
upper input/output rates USD1.32/3.96 per million. No budget recycling. Maximum
possible reservation for four remaining POSTs was USD0.07147008; actual accumulated
full reservations USD0.02369136. Every observed token count stayed within its
pre-send reservation. Unknown usage, fingerprint mismatch, out-of-scope payload,
changed route or exhausted cap stops egress. No redirect/fallback/transport retry.

Actual provider usage: **2,082prompt tokens (1,024cached / 1,058uncached), 76completion,
2,158total**. Reasoning-token counters were not returned; do not invent zero. Thinking
was explicitly disabled. Current Flash rate estimate: off-peakUSD0.000207372;
peakUSD0.000414744. These are usage/rate estimates, not an inspected provider invoice.
The conservative reservation is separate from both. [Official rate source](https://api-docs.deepseek.com/quick_start/pricing/).

The operator closed egress only after all requests completed. A fourth application
query then produced SSE `SERVICE_UNAVAILABLE`, no done/fake success, and a byte-for-
byte equal ledger before/after: **zero extra DeepSeek attempts**. Error/retry/unknown
usage and cap paths were additionally tested with mock HTTP, never paid fault probes.

An independent review found gzip decoding and trace-durability issues before any
POST. RED→GREEN tests preceded fixes. Startup proof/fingerprint migration was explicit,
allowed only with the original1GET/0POST, retained old proof/ledger and all caps;
it did not reset budget or resume across an unexplained mismatch. Actual application
bytes (85files) and image IDs were independently bound; see source-binding evidence.

## Resource measurement actually performed

Host: macOS arm64, Docker Desktop **Linux aarch64 VM with10virtual CPUs and
8,217,448,448bytes RAM (7.65GiB)**. All ten stack images were inspected as Linux arm64;
all services shared CPU affinity0,1. Nine readable cgroups reported effective0-1;
etcd's distroless image lacked a shell for cgroup-counter export, but its Docker
cpuset and image architecture were verified. Other development containers remained
on the VM, so shared-host interference is possible. No public/cloud deployment.

Docker working-set samples exclude reclaimable cache. Stable journal:356samples,
all with exactly10distinct expected services, approximately2s per sampling round.
Partial/boundary samples cannot become full-stack aggregates. Startup journal was
retained separately after a transient container recreation interrupted its sampler;
startup cohorts4/6/9/10 are evolving membership, not a steady ten-service baseline.

|Window|Full-cohort samples|Mean RAM|Sampled simultaneous stack peak|Mean CPU (100%=one vCPU)|
|---|---:|---:|---:|---:|
|Cold idle, models lazy|43|1.459GiB|1.469GiB|13.2%|
|Public ingestion, BGE cold|12|2.510GiB|3.374GiB|80.4%|
|Restricted ingestion|22|3.405GiB|3.436GiB|21.3%|
|Warm idle, both models loaded|44|3.489GiB|3.611GiB|13.7%|
|First query pre-LLM/retrieval/rerank interval|3|3.488GiB|4.492GiB|136.4%|
|Second query pre-LLM interval|1|3.306GiB|3.306GiB|191.6%|
|Third query pre-LLM interval|1|3.307GiB|3.307GiB|193.4%|

Ingestion phase labels include the wait for READY and the restricted phase's short
post-ingestion control period; CPU means are operational-window means, not exclusive
embed-compute utilization. Idle includes normal health/poll/reconciliation. Query
windows are bounded by actual request start and guard reservation, not the longer
lingering phase labels. Peaks are sampled; subsecond/transient peaks can be missed.
Never sum per-container maxima to invent a simultaneous stack peak.

**Memory pressure was observed:** worker reached its768MiB ceiling with62memory.max
pressure events, no OOM. Cumulative model-service memory.peak3.419GiB under4GiB.
Nine readable cgroups reported0OOM/kill; Docker states reported no OOM or restart
for all10. Readable cgroup swap current totaled178.0MiB (worker119.1MiB); this was
**not a swap-free test**. Milvus/minio also recorded swap-fail events; no application
failure resulted, but these are retained limitations, not ignored counters. Etcd
swap counters were unavailable. Cumulative memory.peak includes cache/kernel and
has different scope from phase-specific Docker working set; do not compare as if
both were identical measurements.

## Disk and image accounting

Docker virtual image sizes: model/worker1.78GB, API/reconciler539MB, web76.6MB,
Milvus3.64GB, PG426MB, Redis58.8MB, etcd82.8MB, MinIO233MB.
[Image identity inventory](image-inventory.json). Shared layers overlap (backend and
models share423.1MB); no sum is claimed as unique Docker disk allocation. Engine
inspect `Size` and Docker CLI shared/unique values retain their raw accounting scope.

Synthetic stack volume files:195,092,010logical bytes (186.05MiB). Prepared two-model
cache referenced unique files: **6.757GiB**, including duplicate formats and historical
partial files (~383.65MiB incomplete); no cleanup/download occurred. An initial
symlink-excluding walk understated model storage; the retained corrected inventory
follows blob targets and deduplicates file identity. Do not provision using the
initial402MB figure. These are logical byte sizes, not filesystem allocated blocks,
OS volume, build cache, snapshots or backup capacity. Data here is two small policy
files, not capacity evidence for the full frozen corpus or growing production data.

## Cloud feasibility assessment — forecast, not measured cloud performance

Linux ARM64 image compatibility is evidenced locally and by native arm64 CI.
This small workload completed on a two-vCPU affinity set inside the7.65GiB VM, so
**2OCPU/12GB is a plausible memory target for a low-concurrency synthetic demo**.
It is not certified: Apple virtualization is not Ampere hardware, swap was used,
data/index was tiny, and shared VM load/storage/network differ. No cloud latency,
throughput, uptime or cost guarantee follows. [Oracle shape definitions](https://docs.oracle.com/en-us/iaas/Content/Compute/References/computeshapes.htm)
distinguish OCPU by shape (A1 one core; A2/A4 differ); do not equate every2OCPU to
this exact two-vCPU experiment.

For a future12GB pilot, reserve OS/Docker/background headroom and increase the
worker ceiling above768MiB (e.g.1.25GiB), keep one model service, one interactive
request and bounded ingestion. Treat allocations as proposals, not validated new
measurements. Measure cold start, swap/OOM, full-corpus index size, contention and
sustained response times on the actual target before accepting a production SLA.
No additional experiment was run to make these resource numbers look better.

## Release migration, integrity and remaining decision

Actual smoke: app sourceead4cae, operator harnessf232e70, explicit fingerprints and
pre-egress migration retained. Release changes add an optional normal provider
thinking setting and required deploy-model env; exact payload equivalence against
all3actual requests passed offline. The exact new image was not used for the past
calls; this distinction is recorded in [source migration](source-migration.json).
Known release-model cost estimates now use documented peak rates; historical
rates/custom trackers and all captured smoke reservations are preserved.
Owner approved ADR0010; historical defaults/results and SPEC remain unchanged.
Historical SEC19/SEC20 real-model injection probes remain evidence for their
original model; they were not repeated on Flash. This smoke covers deterministic
ACL isolation and the three stated scenarios, not a fresh exhaustive model safety
evaluation. Owner release review must retain that model-specific evidence limit.

[Final Phase7 integrity](phase7-integrity.json): original282protected hashes in
external627-member archive verified;231raw execution files match original hashes;
frozen corpus/benchmark, annotations, evaluator/results and SPEC unchanged. No
Phase7 experiment/TEST tuning, no Luna call or human-grade change.

ADR0009 remains: native unsafe orjson absent, official meteorjson compatibility
contract/runtime verified, one original PyMilvus Requires-Dist metadata mismatch.
**Generic pip check still FAILS exactly that mismatch**, not PASS. Other requirement
metadata errors0; strict91-package advisory coverage and native platform CI must
pass on final head. The final local secret scan has78raw findings (previous72plus
6new provenance-hash matches); all are retained and exact-source classified, with
0unresolved/0rule or path suppressions. New hashes were regenerated from Git before
classification, not auto-ignored. [Actual final check](verification/pip-check-final.log).

Local regression:62evaluator,298backend (1opt-in skip),45frontend; lint/typecheck/build,
read-only primary/secondary and live evidence audits PASS. Final-head CI is checked
in [Draft PR #7 Checks](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/7/checks),
then recorded in the PR description/final handoff. No future CI PASS is preclaimed.
Once it succeeds, all A08technical evidence is present; owner final acceptance,
merge, tag and public release remain separate actions. No merge/tag/deploy is done.
