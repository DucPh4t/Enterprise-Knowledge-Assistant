# Phase 8 implementation — deployment, observability and release readiness

Date2026-12-13. SPEC V1.6 unchanged. Branch `codex/phase8-deployment`, based on
accepted Phase7 merge646f140. [Approved plan](../superpowers/plans/2026-12-13-phase8-deployment-observability.md).
Implementation and the separately approved final live smoke are complete.
Owner explicitly accepted Phase8 with recorded limitations on2026-12-13 and authorized PR7 merge/release after exact-head CI. [Release record](../results/phase8/release-v1.md).
Live usage was3synthetic DeepSeek completion calls plus1metadata GET; no Luna,
Phase7 TEST rerun, merge, tag or public deployment.

## P8.01–P8.06 changes

- Multi-stage/nonroot locked backend/model/frontend images; CPU PyTorch Linux source,
  model weights/cache outside images. Private full deploy Compose is separate from
  host dev infra; explicit one-shot migration/bootstrap/strict seed. Loopback default,
  internal ports unpublished, role-specific secret/volume configuration.
- Nginx static SPA/same-origin API, bounded body22,020,096bytes, no buffered/cached SSE,
  security headers and TLS override. Host Uvicorn remains127.0.0.1; container bind is
  explicit. Actual proxy/auth/upload/worker/index/chat/SSE/browser and TLS tests use
  synthetic fixtures/fake providers and remain distinct from live DeepSeek evidence.
- Per-process private Prometheus metrics and optional Grafana; low-cardinality closed
  labels, failed collection/staleness, bounded index scan, explicit RPC deadline,
  actual DB-only deadlock retry counter and fixed host-vs-container listener ports.
- Quiesced PG/private-binary backup, exact-hash disposable restore and replacement
  Milvus rebuild. Corrected old rebuild ACL widening and missing Markdown locators;
  verify identities/schema/indexes/revisions. Never overwrite active/nonempty index.
- Split PR PG/Redis-only vs full Milvus/browser/packaged Compose CI; locked dependency
  audit covers core/corpus/models and native Linuxamd64/arm64 SDK tests. No inference
  secrets in CI. Secret scanner retains/classifies exact findings; new/changed fail.
- Offline-safe demo/verify/eval/security commands, deployment/restore/checkout runbooks,
  root MIT license chosen by user, third-party notices and synthetic demo recording.

## Security remediation

The user expanded scope for the dependency release blocker. Remediation was committed
on `fix/dependency-security` at `a286ea97e181ecb3ac2a30acb3c194304d009eb2` and the same
commit applied to Phase8 without merging main or changing SDK/adapter architecture.
[Investigation](../results/phase8/security/investigation.md),
[ADR0009](../adr/0009-temporary-json-security-compatibility.md).

PyMilvus remains2.6.18/Milvus2.6.11. Native orjson3.13.0 is physically absent;
meteorjson3.13.0/official compatibility0.1.0 supplies existing imports. Four original
orjson findings and42Pillow findings are retained; Pillow uses official fixed13.0.0.
Full deployed dependency audit now0advisories/0skipped, frontend audit0.
[Linux CPU coverage correction](../results/phase8/security/audit-coverage.md) records
why earlier exit0 scans were incomplete and adds fail-closed91-package verification. No scanner
ignore or downgrade was used. Generic pip-check still reports original Requires-Dist
name; runtime verifier explicitly validates this documented substitute and rejects
any other unmet requirement. This is a packaging limitation, not a pip-check PASS.
Meteorjson maintenance ends2027-05-31; review migration before then.

## Verification and limits

[Acceptance matrix and actual evidence](../results/phase8/acceptance.md),
[independent review/fixes](../results/phase8/independent-review.md).
Local real integration:155PASS on fresh disposable PG/Redis/Milvus after remediation.
Earlier dev-infra failures are retained with hash/result; not silently relabeled.
Host real Milvus targeted4PASS; codec/native import/security boundaries passed.
Clean Linuxamd64 emulated and arm64 runtime builds passed safe-native identity checks;
architecture-native codec/Milvus CI passed on3194d0c for both architectures.
Read [PR7 Checks](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/7/checks)
for the exact final head; do not extrapolate an earlier head to a later commit.

Original frozen corpus/benchmark, annotations, official evaluator/results and231raw
run paths are unchanged. Original282source bytes remain in the external historical
archive; changed production code is not mislabeled as282current paths unchanged.
No statistical or latency claim was added from deployment tests; judge HTTP latency
and old RAG end-to-end measurements remain separate in the accepted evaluation report.

Owner subsequently approved the bounded final live smoke and release model migration.
[Actual report/resources](../results/phase8/live/report.md):3/3DeepSeek Flash cases,
4HTTPattempts includingmetadata,0retries,USD0.000207372off-peak usage/rate estimate.
All real BGE/R3/PG/Milvus/SSE/citation/ACL links were verified. Egress is closed;
no further API or Phase7 benchmark. [ADR0010](../adr/0010-explicit-deployment-deepseek-model.md)
adds explicit deploy-model/thinking env while preserving historical defaults/SPEC.
Release provider payload equivalence to all3actual requests passed offline. No new
image is misrepresented as the past execution image. Warm idle3.489GiB, sampled
retrieval/rerank peak4.492GiB on two shared virtual CPU cores; swap/memory-pressure
limits are disclosed. Cloud2OCPU/12GB remains a forecast, not measured deployment.
Release tags/merge are authorized after final exact-head CI; their actual SHAs and status are recorded in the remote PR/Actions/tag receipts and final handoff. Public cloud deployment remains excluded.
