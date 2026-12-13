> Historical planning draft; superseded by [approved plan](2026-12-13-phase8-deployment-observability.md). Do not execute this older draft.

# Phase 8 Deployment, Observability & Portfolio Release Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task; use superpowers:subagent-driven-development only if the user explicitly chooses delegation. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make a clean checkout boot a secured, observable local Docker stack, prove backup/restore and split CI, and prepare a measured portfolio release without changing accepted Phase 7 results.

**Architecture:** Keep the existing FastAPI/React/PostgreSQL/Milvus application and its interfaces. Package API, worker and reconciler separately, with one shared lazy model sidecar and Nginx serving static web plus same-origin API/SSE. Add private operational metrics, explicit maintenance commands and isolated acceptance environments; no cloud deployment or new product UI.

**Tech Stack:** Python 3.12 and locked uv dependencies, React/Vite with npm lock, PostgreSQL 16, Redis 7, existing compatible Milvus/PyMilvus, Docker Compose, Nginx, Prometheus, optional Grafana, GitHub Actions, pytest and Playwright. Resolve and record exact image digests/platforms during Task 1; no floating `latest` tags.

**Spec:** [ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md](../../../ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md) §2–3.0, §6.1–6.2, §8.1, §10.2, §11 P8.01–P8.06/A08-1–A08-8, §13 SEC01–SEC78, §14. Existing ADR-0001–0008 and [Phase 7 acceptance](../../results/phase7-acceptance.md) are dependencies, not rewritten specifications.

**Status:** PLANNED ONLY. User authorized preparation of this plan, not implementation, external deployment, more paid inference or a release tag. Each acceptance result below is a required future check, not an achieved claim. Start implementation only after the user reviews the plan.

**Base:** `main` / `origin/main` = `01f510c87a7ecbe8aa962d9026dfcf2e9f9a9074`, merge of [PR #5](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/5). Acceptance head `12351bc` passed [CI run 48967265620](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/48967265620) before merge. Local post-merge tests:202 backend passed (one opt-in Linux probe skipped),45 frontend passed. Planning branch:`codex/phase8-deployment`.

## Global constraints

- Retain the frozen corpus/benchmark, all 210 human grades, original bundles and the accepted historical limitations. Do not reselect R0–R5, tune TEST, regenerate gold or rewrite acceptance history.
- Default selected retrieval remains R3, analyzer `standard+lowercase+asciifolding`, dense/sparse top-k 30, fusion 20, RRF k 60, context top-k 5, FLAT/COSINE; BGE revisions remain the measured pinned revisions.
- Shared model-service owns one model copy; `MODEL_INFERENCE_CONCURRENCY=1`. API/worker use HTTP providers, not in-process embedding/reranking models. Worker still needs the pinned BGE tokenizer; install its dependencies/cache without loading model weights there.
- No new public DB/index/model/metrics ports in deployment Compose. Bind local web on loopback; nonlocal requires TLS, valid secure cookies/origins and explicit trusted proxies. Preserve fail-closed authorization and validated-answer SSE.
- Runtime `DEEPSEEK_API_KEY` only; never copy `.env`, storage, backups or model cache into an image/build context. CI: `ALLOW_EXTERNAL_LLM=false`, `ALLOW_EXTERNAL_JUDGE=false`, fake generation/model fixtures, no API keys. No paid run without explicit scope/budget approval.
- Preserve §3.0 validation and the API's `MAX_UPLOAD_BYTES=20971520`, `MAX_HTTP_UPLOAD_BYTES=22020096`, `CHAT_REQUEST_TIMEOUT_SECONDS=180`, `UPLOAD_TIMEOUT_SECONDS=300`, readiness timeout 3 seconds, parser timeout 30 seconds and applicable resource/lease bounds. Reverse proxy limits must accommodate these rather than silently weaken/shorten them.
- Migrations/seed are explicit one-shot operations; never auto-reset data on service startup. `demo-down` preserves volumes. Backups quiesce writers; restore/rebuild uses a new disposable project/collection. Never use `down -v` against existing project data.
- No Phase 9 work: no Kubernetes, S3 product adapter, Celery, HNSW tuning, true token streaming, SSO or public cloud demo. Optional Ollama/Grafana profiles stay opt-in; do not gate the core demo on them.
- A08-8 cannot be marked PASS if a mandatory item is BLOCKED. No `v1.0` tag, publishing, demo recording with real data or production claims without final explicit approval.

## Current repository findings and file map

Existing: `infra/compose/{core,milvus}.compose.yaml` are host-development stacks with loopback published ports/default local credentials. Keep them; deployment must not layer their published ports accidentally. Existing CLI `serve`, `seed`, `bootstrap_admin`, `rebuild` and workers are reusable. `rebuild` currently defaults to the live collection and does not orchestrate maintenance/switching; it must not be presented as a safe full restore command unchanged.

Existing CI runs real Milvus/browser checks on every PR. Existing `make test-integration-core` selects `integration_core`, but many Milvus tests carry both markers; simply renaming the workflow will not make a PG/Redis-only lane. Reclassify selection and verify actual collected dependencies.

The checked-in seed uses ignored `data/synthetic/generated/manifest.jsonl`; a clean-checkout bootstrap must materialize and hash-check those derived files in a disposable workspace before seeding. Existing reviewed `sources/` and locks remain authoritative; stop on mismatch rather than replacing locks. `docs/adr/0002-retrieval-and-exact-eval-index.md` is referenced by SPEC but absent in the current tree; record the already implemented/accepted decision from Phase 3 without inventing a new one.

Planned files (create unless marked existing):

| Area | Files / responsibility |
|---|---|
| Packaging | `infra/docker/backend.Dockerfile` (runtime/model/tokenizer targets), `infra/docker/web.Dockerfile`, root `.dockerignore`, `infra/compose/deploy.compose.yaml`, `infra/compose/deploy.local.compose.yaml`, `infra/compose/deploy.tls.compose.yaml`, `infra/images.lock.json` |
| Proxy | `infra/nginx/nginx.conf`, `infra/nginx/local.conf`, `infra/nginx/tls.conf`; static SPA/API/SSE and private-route deny policy |
| Operations | `scripts/demo.py`, `scripts/verify_release.py`, `scripts/backup_restore.py`, `scripts/materialize_frozen_corpus.py`; typed argv, explicit project/output arguments, no shell interpolation of secrets |
| Index maintenance | Existing `backend/app/cli/rebuild.py`; add explicit dry-run/target checks and a verification manifest; deployment orchestration performs stop/snapshot/build/verify/switch/resume |
| Metrics | `backend/app/observability/{__init__,metrics,exporter}.py`; modify actual API/model/worker/reconciler/retry entry points; `infra/observability/{prometheus.yml,alerts.yml}`, optional Grafana profile |
| CI | Existing `.github/workflows/ci.yml`, new `.github/workflows/full-integration.yml`; existing Makefile plus deterministic gate result JSON |
| Evidence | `docs/implementation/phase-8.md`, `docs/operations/{deployment,backup-restore,observability}.md`, `docs/results/phase8-{gate-matrix,security-matrix,clean-checkout}.json` as appropriate; README, STATUS, CHANGELOG and dependency/license inventory |
| Tests | `backend/tests/unit/test_phase8_{deploy_contract,metrics,operations}.py`; integration tests for metrics/restore; `frontend/e2e/phase8-deployment.spec.ts`; disposable Compose smoke harness under `scripts/` |

## Review focus

1. Compose overlays can merge ports back in; resolved deployment config must publish only intended web listeners, including the optional metrics profile.
2. Proxy headers, cookies, Origin and SSE timeouts must be tested through real Nginx, not only TestClient; blocked streams must still cancel and reauthorize.
3. Metrics must not label users, IDs, questions, paths, filenames, tokens or errors with unbounded text; exporter outage is not a zero backlog or a healthy worker.
4. Backup must include PG and private binaries consistently; restore must not accidentally connect to or rebuild the active collection. Empty/corrupt backups and stale jobs cannot be called a successful restore.
5. Core CI marker selection and fake-provider dependency factories must prove no Milvus/model/API usage; scanners and full-integration triggers must not expose secrets to untrusted PR code.

## Task 1 — Reproducible containers and private deployment graph (P8.01; A08-1/A08-3)

- [ ] Write failing `test_resolved_deploy_has_only_web_ports_and_nonroot_app_users`: parse `docker compose config --format json` for local/TLS/metrics profiles; assert no published ports on api/model/worker/reconciler/postgres/redis/milvus/etcd/minio/metrics. Check all first-party runtime UIDs are nonzero, health checks exist, no secret build args or host `.env`/storage bind mounts are baked in.
- [ ] Add `scripts/materialize_frozen_corpus.py` CLI: `--output PATH --verify-lock PATH`; operate on a new directory only, derive the required corpus/fixture files using existing generation code, compare source/manifest SHA-256 to existing locks, fail with changed paths and no overwrite. Test deterministic reconstruction, missing font/license and lock mismatch. Reuse frozen bundles if exact reconstruction requires their preserved inputs; never silently refreeze.
- [ ] Resolve multi-architecture image manifests compatible with current Milvus/PyMilvus, parser isolation and 16GB CPU profile; record tags/digests/platforms in `infra/images.lock.json`. Build backend runtime, model-service and worker-tokenizer stages using `uv.lock --frozen`, and web with `npm ci`; exclude build tools/models from API runtime. Prove vendor dependency UID/data-volume behavior rather than assuming images accept a forced arbitrary UID; unresolved mandatory nonroot compatibility is BLOCKED, not relaxed without review.
- [ ] Create deployment base with no published internal ports; separate only-web local and TLS overlays. Shared private storage is UUID-keyed with consistent UID/GID ownership; shared model cache is a named volume. Mount models/tokenizer at pinned revisions through an explicit preparation step, never download during readiness or make every API process load a model.
- [ ] Define one-shot `migrate`, `seed`, `bootstrap-admin` services; normal starts do not run them. `scripts/demo.py up --project NAME --profile local|tls` validates config, starts infrastructure with bounded readiness, then explicitly orchestrates one-shot migration and optional synthetic seed. Existing users/docs stay intact; second seed creates zero duplicate versions.
- [ ] Verify fresh-project build and boot, restart and seed twice; run `docker inspect` to confirm actual nonroot UIDs/port bindings. Store image/config hashes and bounded health results without secrets. Commit only after the failing contract tests and boot check pass.

## Task 2 — Same-origin proxy and secured product flow (P8.02; A08-2/A08-3)

- [ ] Add failing proxy tests for SPA deep links, `/api/v1` route preservation, stream content type/no buffering, upload limit boundaries and timeouts, download RFC5987, absent cache of auth/chat and denial of `/internal/*`, `/metrics`, private files and model routes. Run through the real Nginx container.
- [ ] Configure Nginx static serving and API proxy with `proxy_buffering off`/`proxy_cache off` for SSE, bounded `proxy_read_timeout` above the app's 180-second chat deadline (use360 seconds for upload-compatible routing), `client_max_body_size 22020096`, and consistent security headers. Align upstream scheme/host forwarded headers with the explicitly trusted proxy network; never trust arbitrary public X-Forwarded-*.
- [ ] Local overlay binds loopback HTTP; TLS overlay requires supplied cert/key, secure cookies and HTTPS origins. Add config rejection tests for placeholder/short secrets, dev-auth bypass, insecure/nonlocal cookies/origins, wrong external base URL, external calls without synthetic acknowledgment, and published internal ports. `APP_ENV=test` checks use explicit secure fixture values, not bypasses.
- [ ] Run real login → manager upload synthetic PDF/MD → job READY → R3 chat → validated SSE → citation source/download, plus revoke/foreign-ID/replay and cross-tab cases from existing suites against the proxy. Fake LLM in CI; real shared BGE deployment smoke is an explicitly separate local check, not inferred from fake embeddings.
- [ ] Confirm external-disabled503 is preserved rather than hidden by fake fallback; active stream revocation stops delivery; no tokens in URL/storage/logs. Save redacted network/schema evidence and commit.

## Task 3 — Quiesced backup and isolated restore/rebuild (P8.02/§14; A08-4)

- [ ] Test `scripts/backup_restore.py` argument/preflight handling: explicit source/destination project names and output path, backup destination must be fresh, restore target must differ from source and have empty dedicated volumes, missing/hash-mismatched member refuses before writes. Never infer a target from a live default.
- [ ] Provide `backup --project NAME --output PATH` that enters maintenance, stops API writes/worker/reconciler, waits for or fences pending work, snapshots PG and private storage, and records manifest hashes/config/revisions/schema head. Resume original writers in `finally` only once snapshot outcome is recorded; do not print DB URLs/passwords or include `.env` in archive.
- [ ] Add safe explicit `rebuild --collection NEW_NAME --expected-snapshot PATH` behavior to existing CLI: reject active target, snapshot exact active PG chunk/version/generation IDs and metadata, embed via shared sidecar, build replacement FLAT index, verify identities/revisions/text hashes, leave original collection/config untouched on failure. Reuse authoritative metadata/ACL paths; remove any operational assumption that all chunks are public.
- [ ] Implement `restore --backup PATH --project NEW_NAME`: verify archive paths and hashes, restore PG/binaries to disposable volumes, rebuild new Milvus collection, verify counts/IDs/binary SHA/ACL/private source downloads, explicitly switch restored runtime config only after verification. Preserve old collection until validation; do not copy source index as authoritative truth.
- [ ] Exercise restore with a current version, superseded version, ACL restriction, conversation/citations, and pending/stale job. Check anonymous/unauthorized reads remain denied, lost worker leases recover under normal reconciler rules, and restored processing can publish exactly once. Include a corrupt backup and interrupted rebuild that keep source data unchanged.
- [ ] Record disposable run evidence and operational recovery steps. Never run destructive cleanup on the user's existing volumes; only remove task-created resources by explicit name after verification. Commit tests/runbook/tooling together.

## Task 4 — Private operational telemetry and alert tests (P8.03; A08-6)

- [ ] Add failing unit tests for bounded metric label enums, redaction under sentinel secrets/questions/filenames, PG outage, no queued jobs, stale job lease, abandoned generation, unknown generation, both model queue lanes and expired pending chat. Add real PG integration assertions for stored timestamps; compare against DB clock rather than client timezone.
- [ ] Define `collect_operational_snapshot(session, now) -> OperationalSnapshot` in `observability/metrics.py`; expose gauges `ingestion_oldest_queued_age_seconds`, `ingestion_running_jobs`, `ingestion_stale_lease_jobs`, `generation_cleanup_backlog`, `unknown_generation_count`, `pending_chat_oldest_age_seconds`. Count only pending cleanup according to existing reconciler state; do not change cleanup or queue semantics.
- [ ] Instrument genuine deadlock retry sites with `db_deadlock_retries_total{operation}` using a fixed operation enum; no retry must be invented just to increment metrics. Export `model_service_queue_depth{lane="interactive"|"ingest"}` from scheduler snapshot under its lock. Export worker heartbeat timestamp and model/worker/reconciler process liveness over private scrape listeners; idle workers still update liveness, job heartbeat remains a separate measure.
- [ ] Add `observability/exporter.py` private listeners to the actual process entry points; expose API DB aggregates on an internal-only route explicitly blocked by Nginx. Prometheus scrapes only the private network; no auth/session secrets in labels. Failed collectors report collection-health failure and fail alerts, not false zero gauges. Avoid separate new persistence tables or using Redis as a new job/answer cache.
- [ ] Add alert rules and `promtool test rules` fixtures: queued age>300s with worker heartbeat older than60s for2m; stale leases>0 for2m; unknown generations>0 for1m; cleanup backlog>0 for10m; pending chat beyond configured request deadline for1m; queue-depth with scrape/down signals. Thresholds are operator defaults documented against existing lease/deadline settings, not measured SLAs.
- [ ] Verify external `/metrics` and internal diagnostics are denied through Nginx, private scrape works and samples contain no sentinel sensitive values. Include optional Grafana with no default exposed admin port/password; leave dashboards optional. Commit with alert/runbook evidence.

## Task 5 — Split CI, scans and explicit operator commands (P8.04/P8.05; A08-5)

- [ ] Add failing collection/workflow tests: `integration_core and not milvus` contains real PG/Redis checks, collects at least one test, and cannot invoke Milvus/model factories. Existing dual-marked tests stay in full lane; extract common fixture dependencies if a nominally core test imports a Milvus fixture. Do not skip dependency failures into a green result.
- [ ] Update PR-default CI to lint/format/mypy, backend unit, frontend typecheck/unit/build and real PG/Redis `make test-integration-core`; assert external flags false and provide only synthetic credentials. Record collected/executed counts and fail empty selection. Keep actual browser tests in full integration, not in the lightweight core lane.
- [ ] Add `full-integration.yml` with `push` to main, `workflow_dispatch` and PR `full-integration` label; run real PG/Redis/Milvus and Playwright including the A07 browser probe with fake LLM. Label-event handling must not run untrusted checkout with secrets/elevated tokens; use read-only permissions, no API keys, isolated disposable infrastructure and cleanup on failure. Milvus readiness wait at least120 seconds (use180 seconds); upload gate logs as artifacts without sensitive payloads.
- [ ] Add locked backend/frontend dependency audit and repository/history secret scans using pinned tools/actions. Test scanner failure behavior and define narrow documented false-positive exceptions for intentionally synthetic canaries; never silence all key patterns or mark scan errors as PASS.
- [ ] Add Makefile `demo-up`, `demo-down`, `verify`, `eval`, `web` alias and `test-security`. `scripts/verify_release.py --output PATH` reports each gate EXECUTED_PASS/FAIL/SKIPPED/BLOCKED with command/env/hash evidence and nonzero exit for failed mandatory gates. `demo-down` preserves volumes. `make eval` dispatches the pinned evaluation runner on the locked benchmark only when given an explicit unique RUN_ID and declared retrieval/generation scope; missing scope prints usage and performs no work. Paid generation additionally requires its own confirmed budget/external opt-in. Bundle-only audit belongs in `make verify`; never reuse published paths or select configuration.
- [ ] Run both PR and full workflow paths, a label trigger test, scanner failure probe and offline verify/eval; record run URLs and actual counts. Commit only after the lane split is demonstrated, not merely valid YAML.

## Task 6 — Clean-checkout portfolio acceptance and release handoff (P8.05/P8.06; A08-1–A08-8)

- [ ] Use a new checkout and a unique Compose project with empty named volumes. Follow only the documented bootstrap, explicit migration/admin/seed sequence, pinned model preparation and `make demo-up`; prove login/upload→READY→chat/citation and second seed/restart idempotence. The smoke must never reuse the user's running database or warmed model process without disclosing it.
- [ ] Run backup/restore from Task3 in its disposable namespace, collect resource usage of the complete deployed graph (API/sidecar/worker/reconciler/web/DB/index) on the declared 16GB profile and retain scoped metrics. Existing Phase7 latency is accepted evidence, not a claim about this Docker graph; do not fabricate a faster measurement or rerun TEST tuning.
- [ ] Assemble `docs/implementation/phase-8.md` with a gate table linking each acceptance ID and SEC row to a test artifact/CI run/environment/hash. Preserve historical evidence dates; any changed security path gets a fresh relevant regression. Explicitly list skips/blocks and do not assert A08-8 until all required checks are satisfied.
- [ ] Update README with problem, architecture, ADR links, exact clean setup/rollback commands, measured results with hardware/scope, licenses/model provenance and a 2–4 minute synthetic-only demo script. Restore missing ADR-0002 from the already accepted Phase3 decision, then verify all eight ADR links and OpenAPI/Alembic head. Recording/publishing the demo remains a separate user action unless explicitly authorized.
- [ ] Run dependency/secret scans, `make lint`, `ALLOW_EXTERNAL_LLM=false make test`, both integration lanes, Playwright, Linux parser resource acceptance, container/network/TLS and restore smoke; `make verify` must report all mandatory gates without silently treating skips as passes.
- [ ] Open a Draft PR on `codex/phase8-deployment`, summarize actual gate status/caveats, and request user review. Do not merge, deploy externally or create local `v1.0` tag until separately approved. After final acceptance only, record release decision and approved tag SHA.

## Acceptance/evidence map

| Gate | Owned tasks | Required exit evidence |
|---|---|---|
| A08-1 | 1,6 | New checkout/project, image/config hashes, explicit migrate/seed, complete healthy graph and no reused local runtime |
| A08-2 | 2,6 | Proxy-path login/upload/ingest/R3 chat/SSE/citation plus separate real-BGE shared-sidecar smoke |
| A08-3 | 1,2 | Resolved Compose/internal ports, nonroot checks, TLS/cookies/origins/trusted proxy and insecure config refusal |
| A08-4 | 3,6 | Quiesced backup, verified independent restore/rebuild, negative corrupt/interrupted cases, source unchanged |
| A08-5 | 5 | PR/core and full/main/manual/label CI evidence, scans, real PG/Redis/Milvus/browser where required |
| A08-6 | 4 | Private low-cardinality scrape, accurate DB/model/worker signals, redaction and alert rule fixtures |
| A08-7 | 5,6 | README-only clean bootstrap, verify and locked-eval semantics, actual measured scope/limits/license/demo references |
| A08-8 | All | Phase0–8/SEC01–SEC78 evidence inventory with no mandatory BLOCKED item; explicit user release acceptance |

## Execution and review handoff

Suggested order:1→2→3→4→5→6; Task5's fixture audit may be done earlier after container/proxy contracts are settled. Estimate remains SPEC's3–5 implementation days plus model/image downloads, real-environment checks and user review; not a completion promise. No optional tool/license/image choices above are assumed verified until the corresponding task produces evidence.

Recommended execution is native in this session, one task at a time, because deployment, backup and CI share the same Compose/config contracts and require careful preservation of existing local state. After plan approval, use `executing-plans`; obtain an independent final review before requesting Phase8 acceptance. Do not start work solely because this plan is committed.

Self-review: all P8.01–P8.06 and A08-1–A08-8 map to tasks; §14 command semantics and the five failure classes are covered. No new SPEC, gold, grades, retrieval selection or paid run is proposed. Every task ends with observable test evidence and a reviewable commit; no acceptance checkbox is prefilled.
