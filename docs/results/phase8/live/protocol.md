# Approved final Phase8 smoke and resource protocol

User approved final synthetic live smoke: at most5DeepSeek HTTP attempts including
retries, at mostUSD0.10, no Luna/Phase7 benchmark. One GET /models already used.
GET returned onlydeepseek-flash/deepseek-v4-pro. User explicitly approveddeepseek-flash
for this smoke only; historicaldeepseek-chat results/settings/SPEC remain unchanged.
This runtime-model availability difference is a qualified release deviation, not
retroactive evidence of Phase7 model equivalence.

## Request boundary

Operator-only read-only mounted live_guard factory uses the real app, actual PG,
Milvus, shared BGE-M3/reranker and existing DeepSeek provider, with an audited HTTP
transport. It has no fallback. A private durable ledger includes the metadata GET
and counts every physical completion attempt before sending. Max5includes semantic
corrections, transport retries and restarts; no reset path. Transport retries0;
existing semantic output-correction may consume a remaining attempt. Unknown/in-flight
usage blocks all subsequent egress and preserves the full reservation. Config and
harness hash mismatch prevent resume. Synthetic request/response traces retain no
Authorization/cookie/key headers. A final operator egress-closed sentinel is permanent
for this run; resulting error handling is exercised without a new provider call.

Request model fixeddeepseek-flash, thinking explicitly disabled (upstream default
otherwise enables it), max512completion tokens. No tools/remote embeddings. Each
actual serialized payload is bounded by12000input reservation units, computed from
UTF-8 bytes+1024framing margin+64/message, conservatively above expected byte-BPE tokens.
Observed provider usage must remain within reservation; otherwise stop. Upper rates
USD1.32/inputM and3.96/outputM are conservative current DeepSeek list-rate maxima;
12000*1.32/M+512*3.96/M=USD0.01786752per attempt. Four remaining maximum completions
reserve at mostUSD0.07147008; belowUSD0.10 even with no recycled budget. Actual Flash
peak/off-peak estimates are reported separately, not invoice assertions. Maximum
approved output reservation for remaining4attempts2048tokens; input48000units.

[Rates](https://api-docs.deepseek.com/quick_start/pricing/),
[thinking switch](https://api-docs.deepseek.com/guides/thinking_mode/).

## Cases and measurements

Use a neweka-p8-liveCompose namespace/volumes, synthetic users, one public and one
restricted policy. No frozen corpus/benchmark ingestion. Admin upload→real worker
READY→R3retrieval/rerank→DeepSeek→validated SSE→citations. Three fresh conversations,
concurrency1: public answerable, unanswerable, restricted-policy question by employee
without ACL. Check authorized source/download and denied404as controls; inspect
actual supplied context for absence of restricted fixture. Do not force positive
results by changing sources/questions or rerunning failures. At mostone remaining
attempt is available for the built-in format correction; otherwise preserve failure.

Readiness/empty source/validation/cap/error regressions are offline. A deployed
closed-egress request must return an SSE error (no done/fake success) with zero extra
DeepSeek attempts. No artificial provider failure is sent to DeepSeek.

All10stackservices share CPU affinity0,1 in the Docker Linux ARM64 VM, with per-service
memory ceilings and model CPU threads2. Docker Desktop host differs from cloud:
report actual VM capacity, container cpuset/memory/cgroup/image architecture, not
claim actual Oracle2OCPU/12GB deployment. Sample Docker working-set RAM and CPU
through startup, cold idle, public/restricted ingestion, sequential chat, warm idle.
Samples label phase-boundary transitions separately; peak is sampled simultaneous
stack maximum, not sum of per-container maxima. Record cumulative cgroup memory.peak
and resource counters separately (include cache/kernel; phase attribution unavailable).
Disk bytes and image virtual sizes are distinct; shared layers are not summed as
unique disk usage. Three latency observations give min/median/max, not robust p95.

No public deployment/tag/merge. Verify all A08gates, ADR0009metadata exception,
protected evidence integrity, regression/build/lint and exact final-head CI before
claiming completion. User approval to perform this smoke is not a fabricated final
human review of its outputs. Preserve any remaining limitations in release report.
