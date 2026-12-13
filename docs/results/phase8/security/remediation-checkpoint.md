# Dependency remediation checkpoint

Candidate implemented on `fix/dependency-security`; no SDK/adapter source change.
PyMilvus2.6.18/Milvus2.6.11 retained; native codec is meteorjson3.13.0 via official
compat0.1.0, upstream distribution absent. Pillow13.0.0 official security fixes
replace vulnerable12.3.0 in corpus/models dependency closure. No advisory ignores.

Full Python deployed-groups audit:0findings/0skipped packages. Frontend audit including
build dependencies:0findings. Before reports retain the original4orjson+42Pillow
findings. Native/schema/Unicode/import-order/released-view/key-cache regressions
and clean locked install passed. Existing4real Milvus targeted tests passed with
safe codec, preserving filters/exact-search behavior on synthetic fixtures.

See [ADR0009](../../../adr/0009-temporary-json-security-compatibility.md) and
[investigation](investigation.md). Generic pip-check metadata exception remains
explicit: original PyMilvus Requires-Dist name is replaced by the upstream-supported
uv contract; that tool output is not called PASS. The runtime verifier rejects
any additional missing/incompatible dependency and unknown codec/model versions.

The first full postreplacement run on old development infra failed with Milvus
rate/flush/load timeouts, some session expiry and missing-ingestion downstream
assertions; failures are preserved, not hidden. The subsequent full fresh disposable-infrastructure run passed155tests;
architecture-native final-head CI is still required before final security acceptance.
Linuxamd64/arm64 image builds/import checks are tracked separately; emulator results
are not claimed as native x86 hardware results. No frozen benchmark, annotations,
Phase7 result, generation output or original execution fingerprint was modified.

Secret scanner raw72findings are retained and individually source-bound NON_SECRET
classifications (SHA256 provenance, deliberate canaries/redaction fixture, metric
configuration text). No scanner rule/path is disabled; new/changed findings fail.
Classification is AI-assisted code review, not a fabricated human acceptance.

Linux CPU scan coverage was corrected separately: [binding/strict audit](audit-coverage.md). Earlier Linux process-success with1skipped package is not accepted as complete.

Release gate: BLOCKED pending remaining regression/CI and final verification.
