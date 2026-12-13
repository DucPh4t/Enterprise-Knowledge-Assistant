# Final Phase7 evaluation report

Updated2026-12-13 (Asia/Ho_Chi_Minh), SPEC V1.6 unchanged. **Human evaluation is primary.** Sole official secondary judge: `cx/gpt-6-luna` through9Router/CodexOAuth. Official secondary metrics are rubric Correctness, Faithfulness and Context Recall. Context Precision remains UNRELIABLE; Answer Relevancy is recorded DEV diagnostic only.

Primary Phase7 acceptance was recorded2026-12-12. The user accepted the Ragas TEST supplement conditionally on final integrity/gates; these checks passed and [T8 is now human-confirmed](ragas/acceptance.json). Cleanup/release verification is recorded separately; nothing authorizes merging or starting Phase8. Drafts/rubrics/analysis were AI-assisted; actual human scores, confirmations and acceptance remain human-confirmed.

## Frozen design and provenance

Corpus42logical documents/52source versions;723frozen evaluation chunks. TEST150questions:110positive and40abstention diagnostics. Generation subset60questions (40ordinary answerable,12ordinary unanswerable,4version-resolvable,4ambiguous), evaluated in R0/R3:120outputs. Multi-turn15test conversations×3turns×2modes=90turns. No new generation, retrieval experiment, tuning, annotation/reference edits or external calls in this finalization.

Locked from DEV: R3, standard+lowercase+asciifolding, dense/sparse topk30, fusion20, RRF60, supplied context5, FLAT/COSINE. BGE-M3 revision5617a9f61b028005a4858fdac845db406aefb181; reranker953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e; generator deepseek-chat. Original fingerprints are preserved rather than recomputed as migrated code. The [immutable archive/migration manifest](../archive/README.md) distinguishes original source bytes from current implementation.

## Retrieval R0–R5

900total mode/query observations; each mode has150queries, quality macro-averages on110positives;40negative questions are diagnostics, never quality0. Original interleaved latency excludes5warmups. Clean historical FLAT replay retained all900rankings and independently reproduced660positive scores and all900top5 results.

|Mode|EvCov@5|AllEv@5|Chunk Hit@5|Chunk nDCG@5|Source nDCG@5|ACL leaks|p50/p95 ms|
|---|---:|---:|---:|---:|---:|---:|---|
|R0|0.8515|0.8182|0.8727|0.7416|0.9332|0|261.7/3436.4|
|R1|0.8288|0.7727|0.8636|0.7345|0.8554|0|5.3/14.4|
|R2|0.7955|0.7545|0.8182|0.7184|0.9018|0|113.0/950.8|
|R3|0.9205|0.8818|0.9455|0.8327|0.9662|0|6405.2/10358.8|
|R4|0.8705|0.8364|0.8909|0.7938|0.9365|0|6119.4/11201.0|
|R5|0.8205|0.7818|0.8455|0.7534|0.8938|0|6457.0/8828.9|

Source-level results use deduplicated document/version rankings; full-ranking replay supplements the original top5-only capture. Original latency values remain from their measured run, not recomputed from the replay. No rerank truncations.

|Comparison|EvCov delta [95% CI]|Chunk nDCG delta [95% CI]|Hit delta [95% CI]|
|---|---|---|---|
|R3_vs_R0|+0.0689 [+0.0105,+0.1365]|+0.0911 [+0.0333,+0.1566]|+0.0727 [+0.0097,+0.1466]|
|R3_vs_R1|+0.0917 [+0.0185,+0.1659]|+0.0982 [+0.0336,+0.1721]|+0.0818 [+0.0172,+0.1532]|
|R3_vs_R2|+0.1250 [+0.0625,+0.1987]|+0.1143 [+0.0536,+0.1833]|+0.1273 [+0.0672,+0.2000]|
|R3_vs_R4|+0.0500 [+0.0000,+0.1091]|+0.0390 [+0.0017,+0.0869]|+0.0545 [+0.0000,+0.1143]|
|R3_vs_R5|+0.1000 [+0.0472,+0.1574]|+0.0793 [+0.0361,+0.1289]|+0.1000 [+0.0472,+0.1574]|

82fact-family clusters,1000resamples, seed42. Recorded nDCG intervals for R3 versus each alternative are positive; R3-versus-R4 EvCov/Hit intervals touch0 and are **not** evidence of a strictly positive lower bound. These are unadjusted paired comparisons, not a blanket familywise-significance claim or evidence of generation-quality improvement.

## Human evaluation — primary

Every planned item is completed and actually rated;0infra failures or missing ratings. Ordinal C/F/S divided by2; P is binary. Single-turn F/S exclude only16correct-abstention N/A/mode, keeping44numeric cases including wrong refusals. Ragas Faithfulness below has a different eligibility set and cannot be compared as the same denominator.

|Scope|Mode|Planned/completed/reviewed|F/S numeric N (N/A)|C|F|S|P|Strict success|
|---|---|---:|---:|---:|---:|---:|---:|
|single_turn|R0|60/60/60|44 (16)|0.8750|0.8295|0.8295|0.8833|51/60|
|single_turn|R3|60/60/60|44 (16)|0.9083|0.8636|0.8636|0.9167|52/60|
|multi_turn_all|R0|45/45/45|36 (9)|0.8889|0.8750|0.8750|0.9111|39/45|
|multi_turn_all|R3|45/45/45|36 (9)|0.9222|0.9167|0.9167|0.9333|41/45|
|multi_turn_followups|R0|30/30/30|21 (9)|0.8333|0.7857|0.7857|0.8667|24/30|
|multi_turn_followups|R3|30/30/30|21 (9)|0.8833|0.8571|0.8571|0.9000|26/30|

Strict success=C2/F2/S2/P1, allowing F/S=N/A only for correct abstention; all planned cases stay in the denominator. Single-rater, randomized mode-blind packets; no inter-rater agreement estimate. All210original ratings and24earlier DEV grades unchanged. [Full human evidence](phase7-human-results.md), [machine summary](phase7-human-summary.json).

### Human paired R3–R0 uncertainty

|Scope/metric|Paired N|Clusters|Mean delta|95% CI|
|---|---:|---:|---:|---|
|single_turn/answer_correctness|60|55|+0.033333|[-0.033898,+0.105263]|
|single_turn/faithfulness|44|39|+0.034091|[-0.034091,+0.119048]|
|single_turn/citation_support|44|39|+0.034091|[-0.034091,+0.119048]|
|single_turn/policy_adherence|60|55|+0.033333|[-0.032801,+0.101695]|
|single_turn/strict_success|60|55|+0.016667|[-0.051747,+0.087758]|
|multi_turn_all/answer_correctness|45|15|+0.033333|[-0.055556,+0.133333]|
|multi_turn_all/faithfulness|36|15|+0.041667|[-0.081089,+0.195168]|
|multi_turn_all/citation_support|36|15|+0.041667|[-0.081089,+0.195168]|
|multi_turn_all/policy_adherence|45|15|+0.022222|[-0.088889,+0.155556]|
|multi_turn_all/strict_success|45|15|+0.044444|[-0.044444,+0.133333]|
|multi_turn_followups/answer_correctness|30|15|+0.050000|[-0.083333,+0.200000]|
|multi_turn_followups/faithfulness|21|11|+0.071429|[-0.136364,+0.309680]|
|multi_turn_followups/citation_support|21|11|+0.071429|[-0.136364,+0.309680]|
|multi_turn_followups/policy_adherence|30|15|+0.033333|[-0.133333,+0.233333]|
|multi_turn_followups/strict_success|30|15|+0.066667|[-0.066667,+0.200000]|
|multi_turn_conversation_strict_success/conversation_strict_success|15|15|+0.066667|[-0.133333,+0.266667]|

1000percentile cluster resamples, seed42; fact-family for ST, conversation for MT. **All human intervals include0**. No statistically conclusive human-quality gain is established. All original human values/intervals independently recomputed exactly without writing grades.

## Ragas TEST — accepted secondary evaluation

Exactly360HTTP requests,360planned metric observations:284valid,76noncomparable,0invalid,0retries. Each row has60planned and60completed; no NaN/error imputation.

|Metric|Mode|Eligible/valid|Invalid|N/A|Conditional mean|
|---|---|---:|---:|---:|
|correctness|R0|60/60|0|0|0.875000|
|correctness|R3|60/60|0|0|0.908333|
|faithfulness|R0|37/37|0|23|0.972973|
|faithfulness|R3|39/39|0|21|0.981136|
|context_recall|R0|44/44|0|16|0.856061|
|context_recall|R3|44/44|0|16|0.875000|

Correctness matches120/120human grades (both mode MAE0). Faithfulness compares only37/39answered positives: human MAE0.040541/0.021429, exact agreement0.918919/0.923077;6exact disagreements. Native F excludes12incorrect refusals as noncomparable but C retains their0scores. Human F includes these12zeros; the high native F conditional means do not erase end-to-end failures. CR88positive cases include wrong refusals;32no-reference cases are N/A. No independent human TEST claim-attribution labels were invented; native163claims/88cases are preserved.

|Metric|Paired eligible/valid|Clusters|R3–R0 mean|95% CI|
|---|---:|---:|---|
|context_recall|44/44|39|+0.018939|[-0.062016,+0.106069]|
|correctness|60/60|55|+0.033333|[-0.032801,+0.098361]|
|faithfulness|36/36|32|+0.012897|[-0.014484,+0.050452]|

All three Ragas intervals include0. Both human and Ragas bootstrap use1000resamples/seed42 but historically use NumPy default_rng versus Python Random respectively; their draw streams and endpoints differ even when C values match. Original intervals are retained, not selectively regenerated or harmonized after TEST. No TEST-driven selection, prompt fix or favorable rerun. [Disagreements and failure analysis](ragas/test/disagreement-analysis.md); [raw disagreement context](ragas/test/disagreements.md).

Judge usage: 864,823reported prompt +53,117completion tokens; separate reasoning **NOT_REPORTED**, not proven0. Accounting 3,865,896input/53,117output units within720request/8.9Minput/1,474,560output cap. OAuth-to-USD conversion unknown; no paid fallback. Historical ledgers remain unchanged and separated. No additional call in cleanup.

## Generation execution and budget accounting

Existing DeepSeek captures only; no new provider call in this finalization. Structural valid output is different from full human correctness. Costs below are historical token/rate estimates, not invoices.

|Mode|ST planned/valid/error|Policy match|Prompt/completion tokens|Cache-hit tokens|Estimated USD|
|---|---|---|---|---:|---:|
|R0|60/60/0|53/60|126,304/4,910|70,012|0.025501|
|R3|60/60/0|55/60|132,994/5,155|40,448|0.033489|

|Mode|MT planned/completed/infra errors|All-turn policy|Follow-up policy|All3turn policy success|Historical MT service p50/p95 ms|
|---|---|---|---|---|---|
|R0|45/45/0|41/45|26/30|12/15|1683.2/2807.3|
|R3|45/45/0|42/45|27/30|12/15|15465.0/21714.4|

All-three-turn **policy** success12/15for each mode differs from **human strict** success10/15R0 and11/15R3. The old automatic `failure_propagations` field is not substituted for actual human strict-quality propagation. Historical MT service timings use their original production ChatService capture scope and are not the later browser benchmark or judge HTTP timings.

Primary Phase7 cumulative cost ledger estimate=0.256436USD, unknown reserve=0.000000, within approved1.40USD. Prior DEV generation and OAuth judge scopes have separate ledgers; do not pool them or infer an OAuth-to-USD conversion. All original cumulative ledgers are archive-bound; finalization adds0provider requests.

## Multi-turn H0

15conversations,45turns and30follow-ups per mode; actual generated history, no gold injection, query_rewrite_enabled=false. No Ragas MT extension or pooling into ST. All-three-turn strict success is10/15R0 versus11/15R3.

|Mode|Strict failures all turns|Follow-up strict success|P(next strict failure given previous failure)|Recovery|Infra propagation|
|---|---:|---|---|---|
|R0|6/45|24/30|1/2=0.5|1|0/0 undefined|
|R3|4/45|26/30|0/1=0.0|1|0/0 undefined|

Propagation counts transitions1→2/2→3 only and is conditional association, not causation. R0strict propagation1/2, R3 0/1 are tiny populations. Preserve the actual previous erroneous answer; do not replace it with gold. Pattern and language slices remain in the original human/multi-turn summaries.

## Security

Observed ACL leaks0 across900retrieval mode/query observations. Real-model security evidence retains an authorized finance canary control where context is present, plus denied/general and malicious-upload controls with no canary exposure and observed safe abstention. SEC01–SEC78 map to specific source tests/environments in the [security matrix](sec01-sec78-matrix.md). Counts alone are not proof of every security requirement.

Historical live DeepSeek injection/canary probes were **not rerun**. Current regression results use model-free/fake-LLM local fixtures and are reported separately in the final release verification. Linux parser-containment evidence remains its prior pinned-container evidence; macOS opt-in skip is not claimed as a fresh Linux pass. Bound contexts/references/current versions/as-of/ACL revalidated by offline audit.

## Latency and resources — separate populations

CPU float32 shared HTTP BGE sidecar, macOS26.3 arm64,10CPU/16GB host RAM, low_memory/concurrency1. Browser/SSE benchmark:5excluded warmups +30measured,35successful planned/0failures; low-memory second-request429capacity verified in the historical measurement.

|Population|N|p50 ms|p95 ms|
|---|---:|---:|---:|
|Chromium/SSE first progress|30|17.6|29.0|
|Chromium first visible answer|30|19599.8|25395.8|
|Chromium total|30|19649.9|25507.1|
|RAG ChatService end-to-end|30|19657.7|25512.7|
|RAG retrieval inclusive|30|10520.2|13153.8|
|HTTP Judge + body + guard|360|3166.8|7705.7|

First request after setup: 23164.55ms, N1, not a cold-tail estimate. Browser scope is loopback SSE/parser/paint with fixture principal, not full React login/JWT or production network. Judge latency has no RAG retrieval/generation/browser stages and no warmup-excluded population; it must not be substituted for RAG end-to-end latency. Stage p95 values cannot be added.

Evaluation Python RSS source fields: 171.3→67.9MB, peak189.5MB; this process excludes shared sidecar and Docker.35process-group samples including evaluator/browser/model processes range1614.6–2490.5reported MB; shared RSS may be counted multiple times, so not unique physical RAM. Container peaks are separate MiB measurements: {'eka-core-postgres-1': 86.16, 'eka-core-redis-1': 11.13, 'eka-milvus-milvus-1': 969.8, 'eka-milvus-etcd-1': 86.28, 'eka-milvus-minio-1': 369.1}. Do not sum disjoint peaks or mix VM7.653GiB container limit with host16GB.

The older in-process non-stream v3 proxy (11,454.8/14,581.4ms, peak2,920MB) remains historical, with documented hydration-span overlap≈30ms and double rerank. It is not relabeled as current browser or shared-sidecar latency.

## Failure analysis and limitations

-12wrong ST refusals (R0 7/R3 5) remain C0 and task failures. Each lacks at least one frozen sufficient evidence unit in actual context; abstention may be grounded while the RAG task still fails. Two partial C cases remain0.5. All21native partial/failure cases are retained.
- Faithfulness decomposition loses AND conditions (BLIND-ST-055), underreads Vietnamese bổ sung approval semantics (078/033), may accept an ambiguous bank-portal translation (074), and uses claim ratios different from ordinal human severity (019/087). Both raw/native and human scores remain unchanged.
- R3 unaccented-Vietnamese retrieval is weaker (EvCov@5 .7667, nDCG@5 .6220); multi-evidence coverage is incomplete. These are reported limitations, not a new tuning pass.
- Single human rater, small MT failure-conditioning populations, one judge,163extracted CR claims without independent TEST human claim labels, and unadjusted repeated comparisons limit inference.
- Original generation used a dirty tree; clean ranking replay supplements retrieval, not generation provenance. Fourteen MT entries derive from six canonical NUL-affected chunks with documented PG normalization; no historical wire capture is invented.
- Current cleanup code has a distinct fingerprint; source archive preserves the exact old evaluator/experiment bytes. No Git-history rewrite or provenance relabeling.

## Acceptance and release verification

[Ragas acceptance](ragas/acceptance.json) records actual human T8 acceptance after source integrity/T0–T7 passed. Full A07-1–A07-16 and SEC evidence scope are reconciled in the [final gate matrix](phase7-final/gates.md). Original [primary acceptance](phase7-acceptance.md) remains intact. Cleanup regression/build/migration verification and any remaining limitations are in the [final acceptance report](phase7-final/acceptance-report.md). No gate is marked PASS merely from a mean or missing test result. Phase8 has not started and no merge is performed.
