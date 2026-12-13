# Final Phase7 gate reconciliation

This table records evidence with its original environment/provenance scope. VERIFIED is not a claim of a freshly rerun experiment or external CI. No SPEC threshold or security requirement is waived.

|Gate|Requirement|Evidence status|Evidence / scope|
|---|---|---|---|
|A07-1|Frozen corpus/benchmark hashes|VERIFIED|primary-evidence-audit.json + verification/final-ragas-audit.json; 42logical/52versions,723chunks; protected282 lineage retained|
|A07-2|Reproducible R0-R5 FLAT ranking artifacts|VERIFIED_WITH_HISTORICAL_SCOPE|primary-evidence-audit.json; Historical clean replay900rankings/660positive recomputations; no new retrieval run|
|A07-3|Zero TEST tuning|VERIFIED|../ragas/dev/selection.json + summary.json; DEV-fixed R3/fusion/analyzer and C/F/CR; no experiment rerun or metric reselection|
|A07-4|Unit-tested metric calculations|VERIFIED|verification/release-tests.log; Canonical strict3metric/scalar/prompt/denominator tests; archived obsolete suites remain provenance|
|A07-5|Planned/completed/error/N/A denominators|VERIFIED|summary.json + ../ragas/test/metrics.json; Human60/45/30denominators; secondary360/284valid/76N/A/0invalid; no imputation|
|A07-6|Observed ACL leak0 and security criteria|VERIFIED_WITH_ENVIRONMENT_SCOPE|../sec01-sec78-matrix.md + verification/integration.log + verification/browser-e2e.log; Historical real-model security and pinned Linux resource evidence retained; fresh regression uses fake LLM, not new attack experiment|
|A07-7|Latency/hardware/resource profile|VERIFIED_WITH_MEASUREMENT_SCOPE|primary-evidence-audit.json + summary.json; RAG browser30measured after5warmups; judgeHTTP360 no warmup; scopes distinct; single cold observation not cold-tail|
|A07-8|README results links|VERIFIED|verification/repository-checks.json; Current official docs links validated; historical archived member paths not rewritten|
|A07-9|Frozen60subset human primary + calibrated secondary|VERIFIED_HUMAN_ACCEPTED|../ragas/acceptance.json + ../ragas/protocol.md; Actual user T8 after final integrity; Luna-only C/F/CR; CPUNRELIABLE/ARDEV-only|
|A07-10|Frozen strata/policy quotas|VERIFIED|primary-evidence-audit.json; 150=100+30+10+10; generation60=40+12+4+4; overlapping minima verified|
|A07-11|Locked MT actual history and separate outcomes|VERIFIED_WITH_RECONSTRUCTION_SCOPE|summary.json + ../phase7-human-results.md; 15conversations/45turns/30followups per mode; no gold injection;14NUL-affected entries retain documented projection|
|A07-12|Version/ambiguous expected_policy separation|VERIFIED|summary.json + primary-evidence-audit.json; Version-resolvable10positive/ambiguous10negative; labels/eligibility remain frozen|
|A07-13|Overlapping strata reported without pooled sums|VERIFIED|summary.json; Full overlapping source results retained; not summed into150|
|A07-14|Evidence/context sufficient coverage|VERIFIED|summary.json + ../ragas/test/evidence-diagnostics.json; Mechanical evidence units distinct from semantic CR; no new TEST human attribution labels invented|
|A07-15|Snapshot/index/source integrity|VERIFIED_WITH_NORMALIZATION_SCOPE|primary-evidence-audit.json + verification/final-ragas-audit.json; Historical index/PG projection checked; archive282original bytes; official captures pinned to original-byte hashes; external archive audited separately|
|A07-16|Human denominators/failure propagation/paired uncertainty|VERIFIED|summary.json + verification/human-recomputation.log; 210actual ratings exact recomputation;1000resamples seed42; human and generation-secondaryCIs include0|

Ragas T0–T7technical prerequisites/execution/audit passed and actual conditional user acceptance completes **T8**. The accepted native invalid-rate gate remains≤0.10; measured0 for every selected metric/mode. Human evaluation remains primary. CP calibration FAIL is retained as UNRELIABLE and excluded TEST; AR diagnostic DEV only.

Security SEC01–SEC78 mapping retains historical real-model/pinned Linux evidence and fresh local model-free integrations/browser regressions. The existing macOS opt-in Linux-probe skip is not reported as a new Linux PASS. The full independent judge/gen attack experiments were not rerun.

Pre-merge review of this cleanup is pending. No current-head remote CI has been run or claimed in this uncommitted local work; no merge or Phase8 implementation is authorized. See [release/acceptance report](acceptance-report.md).

Current pre-merge corrections and test-ID reconciliation: [audit](../phase7-premerge/README.md). Official audit is independent of the external archive. Remote CI must be checked on the pushed final SHA.
