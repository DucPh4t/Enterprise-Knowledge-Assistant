# Ragas preflight and cost disclosure — 2026-12-12

Status: **DEV_PILOT_COMPLETE / CALIBRATION_NOT_ACCEPTED / TEST_LOCKED**. Phase7 primary human evaluation remains accepted/DONE.24 actual DEV outputs now have the user’s explicit C/F scores, followed by103 Gemini requests. [Calibration report](dev-calibration-results.md). No calibration acceptance, TEST judge or multi-turn judge run has been recorded.

- Gateway `http://127.0.0.1:20128/v1`; metadataGET200 and requested model `ag/gemini-4-hydrogen-medium` listed. Authentication checked from local `EKA_JUDGE_API_KEY`, never exported. Gemini is a different family from the configured DeepSeek generator. The pilot returned the declared alias `gemini-4-hydrogen` with structured JSON/usage; one JSON error was corrected by an Instructor retry. Gateway-reported identity is not independent provider-weight verification.
- Upstream is the user's Antigravity OAuth account, not a separately billed Gemini API key. Actual plan, remaining quota, credit conversion and incremental USD cannot be determined. Do not call it free or substitute Gemini direct-API list pricing for an OAuth invoice. Request/token estimates below are local controls, not a guaranteed account-credit limit.
- Ragas0.4.4, OpenAI3.68.0, Instructor1.18.0 isolated in `evaluation/judge`; runtime backend dependencies are unchanged. Telemetry disabled. All metric code/prompt and environment lock hashes are part of the judge config.

| Stage | Planned work | Cost/quota disclosure | Authorization |
|---|---|---|---|
| Offline preparation/metadata | Install isolated tools, run tests and dry estimates; GETmodels only | Zero inference calls; no measured API inference charge | Completed |
| Actual DEV generation | 12 DEV questions ×R0/R3=24 new outputs, original DeepSeek generator/retrieval settings | Proposed$0.10 token/rate estimated budget guard, separate from OAuth. Historical/provider-rate estimates are not guaranteed invoices; check actual provider pricing/alias before execution. User approved this pilot estimated budget on 2026-12-12; completed24/24 outputs with zero errors at clean commit`65d8ba6`; ledger estimated$0.013607. | COMPLETED |
| DEV Gemini/Ragas pilot | Two native metrics on17 actual eligible answers of24 planned | Measured103/216 requests,573,620/2,000,000 input reservation units,92,130/442,368 conservative output units including reported reasoning. Original preflight estimate was108 initial requests on18 eligible placeholders; actual OAuth USD/quota credits UNKNOWN. | COMPLETED_103_REQUESTS_NOT_ACCEPTED |
| DEV human calibration | User C/F on24 actual outputs, then judge-vs-human comparison | 24 user C/F grades recorded in a separate scored file; original blind packet remains null. Comparison ready but calibration not accepted. No model charge for human/offline comparison; TEST grades not reused | SCORED24_COMPARISON_NOT_ACCEPTED |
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

## Approved DEV generation outcome

Completed2026-12-12 at19:10:43 Asia/Saigon:24/24 valid outputs,zero infrastructure errors,24 provider calls,estimated$0.013607/$0.10,zero unknown-usage calls. Model stayed`deepseek-chat`; actual calls succeeded despite its absence from metadata listings. The captured clean code commit is`65d8ba6a70246dcf769ec0b1c4bdd1024f4d61c0`. Source/context/capture binding validation PASS. All64 prior manifest entries still match their accepted hashes.

There are17 native-metric eligible answers,6 correct abstentions and1 incorrect abstention by the existing policy/status classification; this is not human scoring. At this generation-stage snapshot all24 outputs still awaited human C/F. The later approved judge outcome is recorded below; the raw generation capture and original blank packet remain unchanged. The approved Gemini caps remain216 requests,2,000,000 input reservation units,442,368 output tokens; actual eligibility is lower than the preflight18-answer estimate.

[DEV capture report](dev-generation-pilot.json) records file hashes and cost/provenance. [New pilot bundle](dev-pilot-bundle.tar.gz) preserves the24 output capture, all-null blind packet, separate key and ledger; no old bundle is replaced. Extract at repo root. For rating, open only`runs/phase7_ragas_dev_generation_v1/blind_dev_review.md`, not the key. The review Markdown retains every supplied context verbatim and all citations; it does not reveal modes or proposed grades. The raw generation summary carries an older generic NOT_RUN reason; its state remains correct, while its generation-stage reason was waiting for DEV human C/F before Gemini; the later judge has its own independent run/manifest.

## Post-human Gemini pilot outcome

The user supplied all24 C/F scores before Gemini inference.17 eligible answers have34 valid native metric scores;6 correct abstentions and1 incorrect abstention remain explicit separate dispositions. Faithfulness mean1.0000/MAE0; FactualCorrectness mean0.2453/MAE0.7547 versus normalized human scores. No human acceptance or invented MAE threshold. All matched human labels are maximal, limiting discrimination evidence. The concise-reference NLI findings mean FactualCorrectness is not recommended for TEST in this setup.

Measured103 requests within216;573,620 input reservation units within2,000,000.24,978 completion plus67,152 separately reported reasoning tokens gives92,130 conservative output units within442,368. Historical runtime output accounting omitted reasoning; `usage_reconciliation.json` records the correction without editing the original ledger. Every observed response used at most1,865 completion+reasoning tokens, below its2,048 reservation. One invalid JSON response at trace86 was corrected at87; final per-metric invalid rate0. Instructor1.18 max_retries1 meant an extra request, so future code now explicitly uses0 and leaves retry to the outer metric loop. Both fixes were tested offline; no extra API inference followed.

Independent offline replay recreated all103 request payloads and34 native metric scores exactly. Final local checks: lint PASS;225 backend passed/1 opt-in skip;45 frontend passed;4 isolated native/mock tests passed. All64 prior artifact hashes and210 original TEST grades remain unchanged. New code’s config hash differs from v1, so v1 comparison cannot unlock current TEST. [Detailed JSON](dev-calibration-results.json) · [Archive/manifest](dev-calibration-manifest.json).
