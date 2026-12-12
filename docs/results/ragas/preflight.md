# Ragas preflight and cost disclosure — 2026-12-12

Status: **OFFLINE_PREPARED / NOT_RUN_LIVE**. Phase7 primary human evaluation remains accepted/DONE; this is an optional secondary supplement before Phase8. No inference request, new human score or calibration success has been recorded.

- Gateway `http://127.0.0.1:20128/v1`; metadataGET200 and requested model `ag/gemini-4-hydrogen-medium` listed. Authentication checked from local `EKA_JUDGE_API_KEY`, never exported. Gemini is a different family from the configured DeepSeek generator. Live model identity/usage/structured-output compatibility remains unverified until quota approval.
- Upstream is the user's Antigravity OAuth account, not a separately billed Gemini API key. Actual plan, remaining quota, credit conversion and incremental USD cannot be determined. Do not call it free or substitute Gemini direct-API list pricing for an OAuth invoice. Request/token estimates below are local controls, not a guaranteed account-credit limit.
- Ragas0.4.4, OpenAI3.68.0, Instructor1.18.0 isolated in `evaluation/judge`; runtime backend dependencies are unchanged. Telemetry disabled. All metric code/prompt and environment lock hashes are part of the judge config.

| Stage | Planned work | Cost/quota disclosure | Authorization |
|---|---|---|---|
| Offline preparation/metadata | Install isolated tools, run tests and dry estimates; GETmodels only | Zero inference calls; no measured API inference charge | Completed |
| Actual DEV generation | 12 DEV questions ×R0/R3=24 new outputs, original DeepSeek generator/retrieval settings | Proposed$0.10 token/rate estimated budget guard, separate from OAuth. Historical/provider-rate estimates are not guaranteed invoices; check actual provider pricing/alias before execution. User approved this pilot estimated budget on 2026-12-12; execution pending clean committed provenance. | APPROVED_NOT_RUN |
| DEV Gemini/Ragas pilot | Two native metrics; estimate18 eligible answers of24 planned |108 initial judge requests in scripted prompt trace; max216 with one whole-metric retry; rough71,276–142,551 prompt input tokens **before actual retrieved context/claim lengths, JSON schema, thinking and retries**. Proposed runner limits:216 requests,2,000,000 input reservation units,442,368 completion tokens. Actual OAuth USD/quota credits UNKNOWN. | APPROVED_NOT_RUN |
| DEV human calibration | User C/F on24 actual outputs, then judge-vs-human comparison | No model charge for human/offline comparison; cannot reuse TEST grades as DEV labels | NOT_STARTED |
| TEST ST secondary judge | Original120 outputs;76 answered native-metric candidates |456 initial scripted requests, max912 with one metric retry; rough390,456–780,911 prompt input tokens before live overhead. Max output at retry cap1,867,776 tokens, not an expected usage forecast. Quote/approve separately after calibration. | BLOCKED_BY_DEV_CALIBRATION |
| Multi-turn secondary judge | Separate dev conversation calibration required | Not included in this first ST supplement; no quota inferred/approved | NOT_STARTED |

Dry-run DEV response/reference uses gold only as a labeled cost placeholder; it is not a generated answer or a performance measurement. Actual generation may abstain or fail, changing eligible judge calls; all24 planned outcomes remain in denominators. Generated/reference scores are never filled automatically into human fields. Claims/source metadata are retained for faithful context evaluation; primary human grades and immutable originals are unchanged.

Native factual/faithfulness claim scores and human ordinalC/F are different constructs. MAE is descriptive; SPEC defines the>10% post-retry invalid-rate rule but no arbitrary MAE acceptance threshold. Actual human inspection of DEV disagreement is required before TEST is unlocked. Report pipeline failures/incorrect abstentions separately from legitimate native-metric N/A; never NaN→0.

Artifacts: [DEV dry-run](dev-dry-run.json), [TEST cost-only dry-run](test-dry-run.json), [runner protocol](../../../evaluation/judge/README.md). Neither JSON is an evaluation score or an API invoice. Frozen configuration, benchmark, all210 accepted TEST grades, Phase7 bundles and accepted metrics are untouched.

## Explicit pilot authorization

On 2026-12-12 the user selected “Duyệt pilot với các giới hạn trên” after being shown the24-output DeepSeek estimated$0.10 guard and Gemini216-request/2,000,000-input-reservation/442,368-output-token limits. Gemini is authorized only after the user actually grades DEV C/F; TEST is not authorized. OAuth credits and actual invoice remain unknown.

## Verification before inference

Local lint/typecheck PASS;221 backend tests passed with one opt-in Linux skip;45 frontend tests passed;3 isolated Ragas tests passed using scripted results/mockHTTP (one upstream LangChain-community deprecation warning). Original64 artifact hashes remain intact. New CI adds an isolated locked Ragas offline job; no provider keys are supplied to CI.

DeepSeek metadataGET200 currently lists `deepseek-flash`/`deepseek-v4-pro`, not the locked `deepseek-chat`. Do not infer alias compatibility solely from the list: the approved first actualDEV request will preserve `deepseek-chat`; an upstream400/401/403/404 aborts the pilot immediately without fallback. A separate `runs/phase7_ragas/budget_ledger.json` records the approvedDEV scope, preserving the accepted Phase7 ledger and bundles.
