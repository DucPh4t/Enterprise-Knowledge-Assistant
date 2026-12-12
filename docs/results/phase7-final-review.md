# PR #5 final SPEC review — 2026-12-12

Scope: Phase 7 against SPEC V1.6 §11–13, `A07-1`–`A07-16`, `P7.07`, the security evidence matrix, and the actual evaluation runners/artifacts. Review does not authorize merge or revise the SPEC.

| Finding | Impact | Resolution | Regression evidence |
|---|---|---|---|
| P1: paid runners ignored the configured per-run cost ceiling | A larger CLI cap could bypass `LLM_MAX_COST_USD_PER_RUN`, despite staying within the cumulative ledger | All three current paid runners use the minimum of CLI cap, remaining ledger balance and environment cap; reject invalid ceilings | `test_paid_budget_never_exceeds_any_configured_ceiling`, `test_paid_runner_tracker_uses_environment_ceiling` |
| P2: reused `run_id` could overwrite published artifacts | A rerun, including fake generation, could replace historical output after expensive setup or paid work | Atomically reserve a fresh output directory before model/frozen-data setup; reject existing paths and traversal IDs. Deprecated paid entry points stop before setup | `test_existing_run_blocks_before_setup_and_preserves_output`, `test_new_run_reservation_is_atomic_and_rejects_path_escape` |

Both regressions were reproduced before their fixes. Tests use temporary directories and offline providers; no evaluation inference was rerun.

## Verification and evidence

- Local `make lint`: PASS; 127 backend files formatted, strict mypy on 80 app files, frontend typecheck.
- Local `ALLOW_EXTERNAL_LLM=false make test`: 194 backend passed, 1 opt-in Linux probe skipped; 45 frontend passed. Ten new cases cover the two findings.
- Independent read-only re-review of the fixes: no additional findings; 23 artifact/budget regression tests passed.
- GitHub Actions on the incoming head `2ebbd47`: both jobs PASS, including 18 SSE security integration cases and 21 Chromium browser cases. The pushed fix commit must also pass its own CI; check the PR's exact-head runs rather than treating this earlier run as verification of later changes.
- Human summaries reproduce from the committed bundle in a clean checkout. All 120 single-turn and 90 multi-turn scores remain tied to explicit human confirmation and unchanged source packets. Paired human-metric intervals include zero.
- Frozen inputs, old outputs, original packets, reviewed scores and archive remain unchanged. Added API cost: $0; historical estimated spend remains $0.245628.

## Remaining limits and acceptance status

The old retrieval/generation runs have dirty-tree provenance and do not retain candidate ranking beyond the stored top five. `A07-2` reproducibility therefore has that explicit limit; this review cannot recover missing rankings. No TEST tuning or replacement inference run was performed.

The measured latency is in-process, non-stream `ChatService`, with the historical v3 stage overlap; it does not establish browser/SSE or complete multi-process deployment latency/RAM. Fourteen reconstructed multi-turn context entries retain frozen NULs removed before PostgreSQL persistence; the difference is now disclosed in `evaluation.md`. Original human scores are preserved, not reassessed by automation.

The security matrix maps all 78 IDs to their individual evidence and environments. The full 152-case combined integration result and real-model probes remain historical; this review does not label them newly rerun. The skipped Linux memory probe and secondary judge `NOT_RUN` retain their documented scope/reasons. Budget reserves/headroom remain estimates, not a guaranteed provider bill bound.

No additional code blocker was found after the two fixes. Phase 7 remains `IN_PROGRESS` with the above limitations visible for final acceptance. PR #5 remains draft and unmerged.

Follow-up evidence reconciliation: see [A07 matrix](phase7-a07-gate-matrix.md). The full-ranking and actual SSE/sidecar timing gaps above now have independently audited supplements; original historical limitations remain visible and scores are unchanged.
