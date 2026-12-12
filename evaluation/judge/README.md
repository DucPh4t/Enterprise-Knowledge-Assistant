# Supplemental Ragas evaluator — DEV pilot measured, calibration not accepted

**Current result:**24 actual DEV outputs were graded C/F by the user, then Gemini made103 requests. Faithfulness1.0/MAE0 on17 comparable answers; FactualCorrectness0.2453/MAE0.7547. See [full diagnostic report](../../docs/results/ragas/dev-calibration-results.md). TEST is still locked. Old traces/ledger are preserved; safety patches changed the judge config hash and have not been rerun live.

Separate environment: Ragas0.4.4 with pinned `uv.lock`; backend runtime/lock is unchanged. Ragas has transitive LangChain-related imports internally; the application RAG pipeline remains its own implementation. The isolated test suite currently emits one upstream `langchain-community` deprecation warning, not a model call.

```sh
uv sync --project evaluation/judge --python 3.12 --group dev --frozen
ALLOW_EXTERNAL_LLM=false evaluation/judge/.venv/bin/pytest evaluation/judge/tests -q
evaluation/judge/.venv/bin/python evaluation/run_ragas.py --output .local/ragas_dev_dry_run.json
```

Dry-run imports the real pinned metrics and traces their six internal prompts per eligible answer using scripted placeholder claim outputs. No HTTP client is created. DEV gold answers/context spans are **cost placeholders only**, never a generated sample, calibration observation or performance score. TEST dry-run only estimates workload; no judge score or tuning is performed.

## Protocol

1. Preserve Phase7 accepted inputs, configuration, all210 human grades and originals. Work on `codex/phase7-ragas`; Phase8 implementation remains unstarted.
2. Predeclare12 frozen DEV questions from metadata (two each ordinary exact-code/semantic/multi-evidence/table-numeric, one version-resolvable, two ordinary-unanswerable and one ambiguous), bothR0/R3=24 planned outputs. This is a limited dev pilot, not the complete50-query dev evaluation.
3. First obtain explicit budget/quota approval. Only then use the existing generator on the new DEV selector (below), preserving the configured DeepSeek model/settings and pinned retrieval, with a fresh run ID. Do not silently switch generator when the provider rejects an old alias. Record pricing/provenance limits; token/rate cost guards are estimates rather than invoices or a provider billing guarantee. DEV uses a separate approved$0.10 ledger under `runs/phase7_ragas/`; the accepted Phase7 ledger is untouched. If the locked model is rejected by upstream400/401/403/404, abort after that first failure and request a protocol decision, never substitute a new model.
4. The new DEV packet contains actual generated answers, references and full supplied evidence blocks. `blind_dev_human.jsonl` has all C/F/reviewer/time fields null; keep `blind_dev_key.json` and judge scores away from the rater until their C/F scores are confirmed. C0/1/2; F0/1/2, N/A only correct abstention. No automated human accepts.
5. After quota approval, run Gemini via the explicit local route. Native Ragas `Faithfulness` and `FactualCorrectness(mode=f1, atomicity=low, coverage=high)` use no remote embedding provider. Faithfulness uses generator-visible text **and title/fixture/version/effective date/locator/labels**; source metadata must match the frozen context. Factual correctness uses the existing reference. Neither is renamed into the human rubric score.
6. Every metric gets at most one whole-metric retry; SDK retries are off and Instructor uses `max_retries=0` (one initial HTTP attempt in pinned Instructor1.18). The outer metric loop owns the single retry. Request/input-reservation/output counters persist before dispatch. Unknown usage or unexpected reported model identity stops further calls. Explicit run-directory creation prevents overwriting historical artifacts. Quota units do not predict Antigravity account credits; the gateway/model-reported identity is an attestation, not independent proof of the provider weights.
7. Compare DEV judge results to actual DEV human C/F (ordinal/2), report MAE where comparable and exact planned/eligible/valid/invalid/N/A/non-comparable counts. Invalid rate>10% after one retry, or zero eligible results, is UNRELIABLE. No invented SPEC MAE threshold. Human must inspect the comparison before `human_review_confirmed=true` is recorded from their explicit decision; configuration/source hashes must remain identical.
8. TEST is locked until that verifiable DEV calibration exists. Then quote/approve TEST separately and score the original120 ST packets read-only; the current workload has76 answered eligible rows,32 correct abstentions and12 incorrect abstentions. The latter are not silently converted into good abstentions or valid zero-valued Ragas scores. Report all60 planned per mode and compare only valid eligible pairs with the accepted human grades (R0:37 andR3:39 before metric failures), keeping all other counts visible.
9. Multi-turn is **not implemented in this first single-turn supplement**. It needs a separate representative DEV conversation pilot with actual history/direct context before any MT TEST scoring. Do not pool ST/MT metrics or claim Ragas complete for all210 items.

## Approval-gated commands (do not execute merely by reading this file)

The v1 commands below record the already-authorized historical workflow. Those run IDs already exist and must not be overwritten. This is not authorization for another run. The pilot already used103/216 requests,573,620/2,000,000 input units and92,130/442,368 conservative output units; a new run ID must not reset that authorization. Reconcile cumulative spend and obtain the next protocol/quota decision before further inference.

Generate the actual24 DEV outputs after approving its DeepSeek budget:

```sh
ALLOW_EXTERNAL_LLM=true backend/.venv/bin/python evaluation/run_generation.py \
  --dev-pilot --run-id phase7_ragas_dev_generation_v1 --modes R0,R3 \
  --llm deepseek --confirm-paid-budget --max-cost-usd 0.10
```

Gemini is authenticated using `EKA_JUDGE_API_KEY` from ignored `.env`. No API key goes in argv, chat, Git or logs. After explicit synthetic egress/quota approval and generation:

```sh
ALLOW_EXTERNAL_JUDGE=true EKA_JUDGE_SYNTHETIC_ACK=true \
  evaluation/judge/.venv/bin/python evaluation/run_ragas.py \
  --samples runs/phase7_ragas_dev_generation_v1/ragas_samples.jsonl \
  --execute --confirm-quota --run-id phase7_ragas_dev_judge_v1 \
  --max-requests 216 --max-input-units 2000000 --max-output-tokens 442368
```

Input reservation is max(serialized request bytes, observed input tokens), not a Gemini tokenizer or an OAuth unit. The patched output counter conservatively sums reported completion tokens plus `completion_tokens_details.reasoning_tokens`, or holds the in-flight/unknown reservation. This can double-count upstreams that already include reasoning in completion; it avoids omitting reasoning reported separately by this gateway. Unknown/hidden billing cannot be claimed zero or exactly capped; trace and inspect usage. No route-wide fallback setting is mutated automatically.

Export comparison only after the user actually scores the separate DEV packet:

```sh
evaluation/judge/.venv/bin/python evaluation/run_ragas.py \
  --samples runs/phase7_ragas_dev_generation_v1/ragas_samples.jsonl \
  --compare-run runs/phase7_ragas_dev_judge_v1 \
  --human-scores runs/phase7_ragas_dev_generation_v1/blind_dev_human_scored.jsonl \
  --human-key runs/phase7_ragas_dev_generation_v1/blind_dev_key.json \
  --output runs/phase7_ragas_dev_judge_v1/calibration_comparison.json
```

The comparison defaults to pending review. Do not set its reviewer/time/confirmation without actual user acceptance. TEST execution additionally requires `--calibration` pointing at this accepted comparison and a newly approved TEST quota; missing/modified sources/config or unreviewed calibration refuses before dispatch. No TEST command is authorized yet.

## Reproducing the historical diagnostic comparison

V1 generation used clean`65d8ba6`, judge and original comparison used clean`d6b19f5`. Extract `dev-pilot-bundle.tar.gz` then `dev-calibration-bundle.tar.gz` at repo root with the accepted Phase7 source bundles. For the historical `--compare-run` command use v1 code at`d6b19f5`; current code correctly rejects the old judge-config hash after safety fixes. The original comparison is already in the new bundle and explicitly remains unconfirmed. Current-code TEST execution cannot use that old artifact. Do not set human confirmation or regrade references to hide the observed disagreement.

## DEV v2 research only

[Protocol and metric assessment](../../docs/results/ragas/v2/research-and-protocol.md), [pending implementation plan](../../docs/superpowers/plans/2026-12-12-ragas-dev-v2.md). `evaluation/research_ragas_v2.py` only serializes pinned prompt templates for workload estimates and writes proposed controls/rubric/source hashes. It has no live execution option or network client. TEST packets are read for cost inventory only and never sent through metric.ascore. Scripted native metrics in unit tests verify library contracts, not EKA model performance. Controls are explicitly AI-assisted, pending actual human labels; the existing24 human DEV scores and210 TEST scores are unchanged.

```sh
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false \
  evaluation/judge/.venv/bin/python evaluation/research_ragas_v2.py
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false \
  evaluation/judge/.venv/bin/pytest evaluation/judge/tests -q
```

These commands use existing local artifacts/dependencies; no prompt translation, provider request, embedding model loading or TEST performance evaluation. Future inference requires protocol review, real human control annotations and new cumulative quota approval; the old cap is not reset.


## DEV v2 offline implementation

The five-metric implementation now exists; the earlier research/pilot sections above remain historical. See [implementation report](../../docs/results/ragas/v2/implementation-report.md), [human review instructions](../../docs/results/ragas/v2/implementation/README-human-review.md) and [final proposed quota](../../docs/results/ragas/v2/implementation/quota.proposed.json). Answer Accuracy is excluded. API approval, calibration acceptance, TEST and merge remain pending. No TEST mode is provided by the v2 runner.

The shared local BGE-M3 service was smoke-tested with real cached weights in offline mode, without loading another model in this evaluator. The existing smoke is at `.local/ragas_v2/bge-offline-smoke.json`; its tracked evidence copy is in the implementation report. Do not download another model. If the local service/fingerprint changes, obtain a new smoke and protocol rather than reusing a mismatched run.

Safe offline commands (use a new output directory only if protocol really changed; do not use it to bypass run/quota state):

```sh
ALLOW_EXTERNAL_JUDGE=false ALLOW_EXTERNAL_LLM=false \
  evaluation/judge/.venv/bin/pytest evaluation/judge/tests -q
ALLOW_EXTERNAL_JUDGE=false ALLOW_EXTERNAL_LLM=false \
  evaluation/judge/.venv/bin/python evaluation/run_ragas_v2.py prepare \
  --output-dir runs/phase7_ragas_v2/prepared_v2_final
```

`prepare` validates frozen capture/source/ACL/version inputs and emits immutable blank packets, protocol and unapproved quota. It does not read credentials or create a provider client. Human scores belong in a separate JSONL copy; preserve the baseline. After actual rubric/control grading, `prepare --annotations <scored-copy>` binds an execution hash while leaving the approval template false. Live `execute` still requires explicit flags, actual human annotations and a separate config-bound scope approval. Scope and run locks, pending-call markers and cumulative ledgers survive crashes; completed results/subcalls are reused, configuration changes and unresolved usage stop execution. Never delete those files to retry a run.

Post-judge `post-review --run-dir <captured-run> --output-dir <new-post-review-directory>` exports native recall claims/coverage without another API call. It hides verdicts/reasons, keeps pre-review IDs stable, and must preserve previously confirmed annotations. `compare --run-dir <captured-run> --annotations <complete-scored-copy> --review-dir <post-review-directory>` recomputes source-bound calibration; it cannot confer human acceptance. Relevancy remains diagnostic. No new annotation, acceptance or API authorization is implied by these instructions.


## Explicit Luna experiment

User-approved DEVv2 now has a separate `--judge-model cx/gpt-6-luna` experiment via9Router CodexOAuth; this is not a Gemini identity or an automatic fallback. Historical default/model artifacts remain unchanged. Choice is bound into config/source hash, actual factory, transport response allowlist and calibration verifier. Existing runs cannot resume under anothermodel. The original failedHydrogen attempt retains unknownusage/reservation, and Luna uses reduced caps. [Measured results](../../docs/results/ragas/v2/luna-dev-results/README.md):385requests, noinvalid/retry; calibration stillpending because CPgatefails and CR/COV humanlabelsremainblank. Do not run another experiment merely from this documentation. No TEST ormerge authorization exists.
