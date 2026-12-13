# ADR0010 — Explicit deployed DeepSeek model and thinking mode

Status: owner approved on2026-12-13 after metadata and bounded live smoke. This is
an additive release configuration decision; SPEC V1.6 and frozen Phase7 artifacts
are unchanged. No new provider call is authorized or made by this migration.

## Context

GET /models returned HTTP200 withdeepseek-flash/deepseek-v4-pro only. Owner first
approveddeepseek-flash for smoke, then explicitly approved release configuration
migration. Three actual synthetic completion requests passed the deployed real
R3/PG/Milvus/BGE/reranker/SSE/citation pipeline. Historicaldeepseek-chat quality, live injection-probe outcomes and latency do not
transfer automatically to this newer model. No new exhaustive safety claim is made.

## Decision

Require `EKA_DEPLOY_LLM_MODEL` and `EKA_DEPLOY_LLM_THINKING_MODE` for the deployment
API. Example release values aredeepseek-flash/disabled. Missing selections fail
Compose expansion before service startup. Runtime Settings gains optional
`LLM_THINKING_MODE=enabled|disabled`; the provider emits the corresponding explicit
thinking payload only when configured. Host/default Settings/model and historical
provider constructor payload remain unchanged when the new field is absent.
DeepSeek documents thinking enabled by default on the current models, so omission
would not be equivalent to the approved smoke.

Use env only, no fallback. The release provider's payload has offline exact-equality
tests against all3captured actual requests. No generation is rerun to validate a
rename or improve results. Historical results retain the original model/source
fingerprints and are not relabeled as Flash benchmarks. The actual smoke used app
bytes fromead4cae plus the hash-bound operator factory; release code incorporates
the same explicit thinking field as normal configuration. This equivalence is
payload-level/regression evidence, not a claim that the exact new image was used
for the original live requests.

Release cost estimates for known current Flash/Pro model IDs use documented peak
rates as of2026-12-13 (Flash0.006/0.30/1.20; Pro0.044/1.32/3.96USD per1M hit/miss/output
tokens). Historical model constants and explicitly supplied trackers are preserved.
This is a conservative current-rate estimate, not a live invoice/forever-fixed price.
A regression reproduced the old-rate undercount before correction. It changes no
request payload or already captured smoke spend/reservation.

## Consequences

A08 live smoke now has real-provider evidence; it is a3-case operational check,
not a new TEST evaluation or statistical quality study. User-facing deployment
configuration is explicit and documented; existing historical benchmark defaults
are preserved. Pricing/model availability remains operator responsibility; never
reuse the closed smoke approval for later provider traffic. No merge/tag/public
release or cloud deployment follows automatically. ADR0009 remains in force:
generic pip-check metadata exception is disclosed, never called PASS.

[Current models/pricing](https://api-docs.deepseek.com/quick_start/pricing/),
[thinking mode](https://api-docs.deepseek.com/guides/thinking_mode/),
[actual smoke evidence](../results/phase8/live/report.md).
