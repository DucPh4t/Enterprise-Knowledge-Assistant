# Accepted Ragas evaluation protocol

**Primary evaluation:** actual human rubric. **Only official secondary judge:**
`cx/gpt-6-luna`, 9Router/Codex OAuth. Returned identity allowlist is exactly
`cx/gpt-6-luna`/`gpt-6-luna`. No alternate provider/model, paid fallback, remote
embedding API or regeneration. Egress and quota consent are experiment-specific;
acceptance/cleanup grants no new inference authorization.

## Metric selection and DEV calibration

|Metric|Official role|Unchanged calibration evidence|
|---|---|---|
|Rubric Correctness|Official secondary|Natural24 MAE0; controls24 MAE0.0625, macro-F1 .867725; ordinal classes0/1/2; partial6/6 and wrong-numeric5/6 strict drops, minimum5 each|
|Faithfulness|Official secondary|Natural17 MAE .008403, within.25 agreement1; controls24 MAE .109325, within.25 agreement .833333; hallucination6/6 and support-removal2/2|
|Context Recall|Official secondary|49human claim verdicts, confusion[[7,0],[0,42]], agreement/F1/macro-F1 1;22reference/coverage confirmations; no duplicate prediction conflict|
|Context Precision|UNRELIABLE, excluded|Original control F1 .75<.80 and identical-payload conflicting verdicts retained; numerical FAIL is not rewritten|
|Answer Relevancy|Recorded DEV diagnostic only|No accepted independent relevance calibration; no TEST execution|

Thresholds remain MAE≤.25; F agreement within.25≥.80; control C macro-F1≥.70;
context agreement/positive-F1/macro-F1≥.80; maximum technical invalid rate.10
after one whole-metric retry. Each natural/control cohort plus pooled/class/
pairwise/reference coverage gates must pass. C/F labels are not relevance or
CR labels. [Original numerical report](dev/calibration-report.json) retains the
historical all-four global PENDING status due to excluded CP; separate actual
human selection and acceptance authorize only C/F/CR. No annotation or threshold
was altered to improve agreement. Old five-metric observations remain raw evidence,
not five active scorers.

Rubrics and controls were AI-assisted drafts; the user supplied/confirmed24natural
DEV grades,24control grades,4rubrics,90CP verdicts,22reference checks,49CR verdicts
and22coverage confirmations. Those source bytes remain unchanged. The native
rubric retains its historical DRAFT wording to preserve actual prompts; human
approval provenance is separate metadata. Current code recomputes selected
metric statistics from actual annotations and captured responses, without a model.

## Native metric semantics and inputs

- Ragas0.4.4, locked OpenAI SDK3.68.0/Instructor1.18.0; temperature0, top_p.1,
  seed42, max_tokens2048, SDK/Instructor retries0, at most2whole-metric attempts.
- Correctness raw1/3/5 maps to EKA C0/1/2, normalized/2. It sees frozen question,
  output, concise reference and authorized evaluator reference evidence; human
  scores never enter the judge payload.
- Faithfulness uses only actual supplied context plus generated answer. Its
  statement extraction/NLI responses are strict-schema and claim/order checked.
  Empty/invalid extraction is null/invalid, never quality0.
- Context Recall uses frozen reference and actual supplied contexts, not full
  documents or invented recovered evidence. Native claim segmentation is retained.
- ACL, principal, active version/as-of, metadata and context order are bound to
  the unchanged frozen captures. Any mismatch stops the run rather than dropping
  a difficult query.

## TEST eligibility, execution and acceptance

120old single-turn outputs=60R0+60R3. Correctness120eligible; Faithfulness76eligible
(37/39),44N/A including12wrong refusals; CR88eligible(44/44),32N/A. Planned metric
items360, valid284, noncomparable76, invalid0. Exactly360HTTP calls, no retry or
unknown usage. C includes all12wrong refusals as0. Human F/S have different
numeric denominators44/mode, excluding only correct refusals; do not merge them
with native F denominators.

Final execution authorization was720maximum requests/8,900,000input units/
1,474,560output units. Separate persistent scope from DEV, reserve-before-send,
known-usage recording, no quota reset with run/scope/config change, pending/unknown
calls stop resume, completed metrics/subcalls never repeated. Original scope is
closed under its original execution fingerprint. Current migrated source has a
new fingerprint and cannot silently resume/relabel that run.

[T8 acceptance](acceptance.json) records the actual user's conditional decision
and its verified conditions. Existing TEST performance/human annotations and
DEV calibration remain immutable. Exact native prompt/output bindings360/360
were verified again using migrated serialization; **no experiment was rerun**.
Paired1000resamples/seed42, fact-family clusters; all Ragas generation CIs include0.
There are no independent human TEST CR claim labels;163native claims are retained
with optional review fields null. Final acceptance acknowledges this limitation.

## Standalone audit packaging

Official captures are tracked individually under `sources/` with deterministic
gzip encoding. `evidence-manifest.json` binds compressed and original-byte SHA256;
reconstruction checks the same frozen question/context/annotation identity.
The optional627-file historical archive lives outside Git and is not needed for
normal audit/readiness. Original experiment fingerprints, raw bytes, grades and
closed quota scopes are unchanged. Packaging does not authorize another call.
