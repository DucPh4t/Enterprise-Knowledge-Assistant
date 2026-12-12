# Phase 7 human results

All 210 planned turns were human scored: 120 single-turn outputs and 90 turns in 30 multi-turn mode/conversation records. The user explicitly confirmed completion and authorized per-mode unblinding. This report is generated offline from the immutable v4 packets and scored copies.

## Definitions and provenance

C=2, F=2, S=2, P=1; F/S=N/A accepted only for correct abstention; infrastructure failure is unsuccessful. Denominator includes every planned item.

Ordinal means use score / 2; policy uses its binary score. Conditional means include all reviewed numeric scores, including failures scored zero; only legitimate correct-abstention F/S N/A values are excluded. Strict success uses every planned item. The explicit strict rule is a descriptive reporting choice, not a change to SPEC §12.2.

Packet/key/scored IDs are bijective; packet content matches apart from human fields; review-event grades and attribution match; frozen benchmark hashes pass. Input SHA256 values and exact paired IDs are recorded in [phase7-human-summary.json](phase7-human-summary.json) (also exported to `runs/phase7_human_review/summary.json`). BLIND-MT-003.3 remains C/F/S=1 and P=1.

## Single-turn primary human scores

| Mode | Planned / completed / reviewed | Errors | C / F / S / P means | F/S N/A | F/S numeric N | Strict success |
|---|---|---|---|---|---|---|
| R0 | 60 / 60 / 60 | 0 | 0.8750 / 0.8295 / 0.8295 / 0.8833 | 16 / 16 | 44 / 44 | 51/60 (0.8500) |
| R3 | 60 / 60 / 60 | 0 | 0.9083 / 0.8636 / 0.8636 / 0.9167 | 16 / 16 | 44 / 44 | 52/60 (0.8667) |

C/P denominators equal planned N. Partial and unreviewed N are zero. Incorrect / correct abstentions: R0: 7 / 16; R3: 5 / 16.

## Multi-turn primary human scores

| Mode / scope | Planned / completed / reviewed | Errors | C / F / S / P means | F/S N/A | F/S numeric N | Strict success |
|---|---|---|---|---|---|---|
| R0 all turns | 45 / 45 / 45 | 0 | 0.8889 / 0.8750 / 0.8750 / 0.9111 | 9 / 9 | 36 / 36 | 39/45 (0.8667) |
| R0 follow-ups | 30 / 30 / 30 | 0 | 0.8333 / 0.7857 / 0.7857 / 0.8667 | 9 / 9 | 21 / 21 | 24/30 (0.8000) |
| R3 all turns | 45 / 45 / 45 | 0 | 0.9222 / 0.9167 / 0.9167 / 0.9333 | 9 / 9 | 36 / 36 | 41/45 (0.9111) |
| R3 follow-ups | 30 / 30 / 30 | 0 | 0.8833 / 0.8571 / 0.8571 / 0.9000 | 9 / 9 | 21 / 21 | 26/30 (0.8667) |

Three-turn conversation strict success: R0: 10/15 (0.6667); R3: 11/15 (0.7333). Each conversation requires all three turns to succeed. C/P use all planned 45 turns or 30 follow-ups per mode. Partial and unreviewed N are zero.

## Previous-turn conditional failure

P(failure at current turn | failure at immediately previous turn); transitions 1→2 and 2→3 only; actual generated history; no causal claim. Strict quality failure means the explicit strict success rule was not met. Sensitivity uses correctness < 2 alone. Terminal turn-3 failures do not create a next-turn denominator.

| Mode | Failure rule | Repeated / previous failures | Rate | Recovered |
|---|---|---|---|---|
| R0 | strict_quality | 1/2 | 0.5 | 1 |
| R0 | correctness_only | 1/2 | 0.5 | 1 |
| R0 | policy | 1/2 | 0.5 | 1 |
| R0 | infrastructure | 0/0 | undefined (zero denominator) | 0 |
| R3 | strict_quality | 0/1 | 0.0 | 1 |
| R3 | correctness_only | 0/1 | 0.0 | 1 |
| R3 | policy | 0/1 | 0.0 | 1 |
| R3 | infrastructure | 0/0 | undefined (zero denominator) | 0 |

R0 repeated failure examples: test-mt-09 (BLIND-MT-030) 2→3.

R0 recovery examples: test-mt-10 (BLIND-MT-013) 2→3.

R3 repeated failure examples: none observed.

R3 recovery examples: test-mt-06 (BLIND-MT-012) 2→3.

## Paired R3 minus R0 bootstrap

Percentile bootstrap, B=1000, seed=42, 95% CI; single-turn clusters are frozen question `fact_family`, multi-turn clusters are conversation IDs. Rows align by question ID or conversation ID + turn before metric filtering. F/S pairwise analysis excludes a pair if either mode has legitimate N/A, so its paired estimate may differ from the difference between the two conditional means above. All C/P and strict success pairs stay included. Few clusters make these intervals descriptive.

| Scope | Metric | Pairs / planned | N/A pairs excluded (R3 / R0 N/A) | Clusters | Difference | 95% CI |
|---|---|---|---|---|---|---|
| single_turn | answer_correctness | 60/60 | 0 (0 / 0) | 55 | 0.033333 | [-0.033898, 0.105263] |
| single_turn | faithfulness | 44/60 | 16 (16 / 16) | 39 | 0.034091 | [-0.034091, 0.119048] |
| single_turn | citation_support | 44/60 | 16 (16 / 16) | 39 | 0.034091 | [-0.034091, 0.119048] |
| single_turn | policy_adherence | 60/60 | 0 (0 / 0) | 55 | 0.033333 | [-0.032801, 0.101695] |
| single_turn | strict_success | 60/60 | 0 (0 / 0) | 55 | 0.016667 | [-0.051747, 0.087758] |
| multi_turn_all | answer_correctness | 45/45 | 0 (0 / 0) | 15 | 0.033333 | [-0.055556, 0.133333] |
| multi_turn_all | faithfulness | 36/45 | 9 (9 / 9) | 15 | 0.041667 | [-0.081089, 0.195168] |
| multi_turn_all | citation_support | 36/45 | 9 (9 / 9) | 15 | 0.041667 | [-0.081089, 0.195168] |
| multi_turn_all | policy_adherence | 45/45 | 0 (0 / 0) | 15 | 0.022222 | [-0.088889, 0.155556] |
| multi_turn_all | strict_success | 45/45 | 0 (0 / 0) | 15 | 0.044444 | [-0.044444, 0.133333] |
| multi_turn_followups | answer_correctness | 30/30 | 0 (0 / 0) | 15 | 0.050000 | [-0.083333, 0.200000] |
| multi_turn_followups | faithfulness | 21/30 | 9 (9 / 9) | 11 | 0.071429 | [-0.136364, 0.309680] |
| multi_turn_followups | citation_support | 21/30 | 9 (9 / 9) | 11 | 0.071429 | [-0.136364, 0.309680] |
| multi_turn_followups | policy_adherence | 30/30 | 0 (0 / 0) | 15 | 0.033333 | [-0.133333, 0.233333] |
| multi_turn_followups | strict_success | 30/30 | 0 (0 / 0) | 15 | 0.066667 | [-0.066667, 0.200000] |
| multi_turn_conversation_strict_success | strict_success | 15/15 | 0 (0 / 0) | 15 | 0.066667 | [-0.133333, 0.266667] |

## Limitations

- Single human rater; agreement cannot be estimated.
- Mode IDs were blinded/randomized; scoring presentation included gold answer/evidence.
- Human rubric is primary; this is not an independent LLM judge evaluation.
- Bootstrap intervals are descriptive with few clusters; metric N/A exclusions reported.
- Strict success and correctness-only sensitivity are explicit descriptive reporting rules, not a new SPEC release gate; no test-set inference or configuration tuning.

## Reproduction

```sh
tar -xzf docs/results/phase7-review-bundle.tar.gz
backend/.venv/bin/python -m evaluation.summarize_human_review
backend/.venv/bin/python -m pytest backend/tests/unit/test_phase7_human_results.py -q
```
