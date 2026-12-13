# Phase 8 Deployment, Observability & Portfolio Release Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task after the user approves implementation. Steps use checkbox (`- [ ]`) syntax for tracking. Do not start from the present planning-only approval.

**Goal:** Từ clean checkout, khởi động được stack Docker bảo mật, có observability, backup/restore đã kiểm chứng, split CI và tài liệu portfolio có bằng chứng.

**Architecture:** Giữ modular monolith và PostgreSQL transactional queue hiện tại. Một shared model-service duy nhất nạp BGE-M3/reranker; Nginx phục vụ frontend và reverse-proxy cùng origin. Thêm packaging/operations/metrics, không thay RAG, auth, frozen benchmark hoặc evaluator đã nghiệm thu.

**Tech Stack:** Python 3.12, FastAPI, React/TypeScript/Vite, PostgreSQL 16, Redis 7, Milvus 2.6.11 + etcd/MinIO hiện tại, Docker Compose, Nginx, Prometheus, optional Grafana, GitHub Actions, pytest/Playwright.

**Spec:** [SPEC V1.6](../../../ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md), §3.0–3.1, §6.1–6.2, §9, §11 Phase 8 P8.01–P8.06/A08-1–A08-8, §13 và §14. SPEC không đổi.

**Status:** PLAN READY FOR USER REVIEW; IMPLEMENTATION NOT STARTED. Ngày 2026-12-13, Asia/Ho_Chi_Minh. Ước lượng SPEC 3–5 ngày là planning estimate, không phải cam kết thời gian đã đo.

## Baseline và phạm vi phê duyệt

- Người dùng đã nghiệm thu và cho merge PR #6; merge commit `646f1406f9914ef04e9bf3a928e02e307de4e891`. `main` local được fast-forward tới cùng `origin/main` trước khi viết plan.
- Head được nghiệm thu: `2a0147663fff132d05eeae048c1376d846269572`; [CI #30 PASS, 3/3 jobs](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/49064174142). Evaluator62; backend215 +1 opt-in skip; frontend45; SSE/probe19; Chromium21. Không quy đổi skip thành PASS.
- Giữ [A07 evidence và limitations](../../results/phase7-final/gates.md), [evaluation](../../results/evaluation.md), 210 điểm TEST human, 24 điểm DEV, annotations, raw traces, original fingerprints và external627-file archive. 282 bản gốc được bảo toàn theo migration manifest; không gọi đó là282 đường dẫn hiện tại byte-identical.
- Official judge vẫn `cx/gpt-6-luna`; human primary; C/F/CR secondary; CP UNRELIABLE; AR DEV diagnostic-only. Phase8 không chạy judge.
- Chỉ chuẩn bị tài liệu. Chưa tạo Dockerfile/config/metrics/workflow Phase8, chưa cài dependency, build/start stack mới, gọi LLM, tag hoặc publish.

## Global Constraints

Các giá trị/chuỗi dưới đây lấy nguyên từ SPEC; áp dụng cho mọi task:

- `MODEL_INFERENCE_CONCURRENCY=1`, `API_WORKERS=1`, `LOCAL_RESOURCE_PROFILE=low_memory`.
- `CHAT_MAX_INFLIGHT_PER_USER = 1`; profile `low_memory -> 1`, `full_stack -> 2` cho global admission, không thay để làm đẹp latency.
- `READINESS_TIMEOUT_SECONDS=3`; readiness chỉ PG/Milvus/Redis, không DeepSeek/warm-up model.
- `MAX_UPLOAD_BYTES=20971520`, `MAX_HTTP_UPLOAD_BYTES=22020096`, `UPLOAD_TIMEOUT_SECONDS=300`, `CHAT_REQUEST_TIMEOUT_SECONDS=180`, `LLM_TIMEOUT_SECONDS=120`.
- Compose overrides: `MILVUS_URI=http://milvus:19530`, `REDIS_URL=redis://redis:6379/0`, `MODEL_SERVICE_URL=http://model-service:8001`, `STORAGE_ROOT=/data/documents`; database URL dùng hostname `postgres`.
- Deploy profile không publish PG/Redis/Milvus/model-service/etcd/MinIO/metrics; local HTTP ingress chỉ bind loopback. Nonlocal cần TLS, explicit allowed origins/trusted proxies, secure refresh cookie, không default secrets hoặc bypass.
- Secrets chỉ runtime env/private secret files; không image layer, build args, argv, tracked config hoặc logs. Fake LLM bắt buộc trong unit/CI; `ALLOW_EXTERNAL_LLM=false`, `ALLOW_EXTERNAL_JUDGE=false`.
- Dependency groups core/models/corpus/evaluation/dev giữ ranh giới; pin compatible images/dependencies/Actions. Chọn image digest và prometheus-client version trong bước compatibility implementation, ghi bằng chứng; không bịa digest/version vào plan.
- Không public cloud demo, S3, token streaming, HNSW, query rewrite hoặc feature Phase9. Không rewrite Git history hoặc sửa SPEC.

## Hiện trạng và lựa chọn thiết kế

Hiện có dev-only Compose PG/Redis/Milvus, Uvicorn host-loopback CLI, safe logging, real auth/PG queue, readiness, seed/bootstrap/rebuild. Chưa có Dockerfile, full deploy Compose, Nginx, Prometheus/Grafana hoặc runbook backup/restore. CI hiện chạy Milvus/browser trong PR; cần tách đúng P8.04. Chưa thấy root LICENSE/THIRD_PARTY_NOTICES trong checkout; không tự coi release license gate đã đạt.

Chọn full Compose riêng, giữ nguyên hai file infra dev hiện tại để host workflow không bị đổi ngầm. Không nhúng model weights vào application images: dùng cache volume đã chuẩn bị, pin model revisions, nạp duy nhất ở sidecar. Linux Docker dùng CPU/float32 trước; không tuyên bố dùng MPS trong container hoặc đạt latency tốt hơn Phase7. Tokenizer worker/seed dùng cache/tokenizer tương thích, không tạo thêm embedding/reranker instance.

Các endpoint metrics riêng trên private network, scrape từng process; không dùng shared in-memory registry giả định worker/API cùng process. Không dựng monitoring UI hoặc Grafana dashboard thành yêu cầu mặc định; Grafana là optional profile theo SPEC.

## Review Focus

1. Container bind/address khác host: API vẫn loopback mặc định trên host, nhưng nhận request qua Nginx khi bind0.0.0.0 trong network riêng — Task1 tests.
2. Proxy upload/SSE/auth: request sát boundary, disconnect và trusted forwarded headers phải giữ nguyên contract, không buffer/timeout sai — Task2 tests.
3. Shutdown/DB outage/stale lease: metric không giả0 khi collect lỗi, không double-count, không thay locking/fencing để thêm instrumentation — Task3 tests.
4. Restore sai namespace/backup thiếu file: từ chối trước mutation; không tác động volume thật hoặc tự rotate/reset tài khoản — Task4 tests.
5. Clean machine không có models/archive/.env/generated data: khai báo đủ preflight/preparation, fake path không download model hoặc dùng fixture local ẩn — Tasks1/5 tests.

## Task 1 — P8.01: Images và full Compose bảo mật

**Files:** Create `backend/Dockerfile`, `frontend/Dockerfile`, `.dockerignore`, `infra/compose/deploy.compose.yaml`, `infra/compose/deploy.test.compose.yaml`, `infra/compose/deploy.env.example`, `scripts/check_deploy_config.py`; modify `backend/app/cli/serve.py`; tests `backend/tests/unit/test_deploy_contract.py`.

**Interfaces:** `check_deploy_config(config: dict[str, object], *, nonlocal_mode: bool) -> list[str]` trong script; trả lỗi an toàn, không chứa secret. `create_server(settings=None, *, host: str = "127.0.0.1", port: int = 8000)` trong serve.py; CLI `--host/--port`, Compose truyền0.0.0.0, vẫn đi qua cấu hình proxy/logging hiện tại.

- [ ] Viết tests `test_deploy_has_no_internal_published_ports`, `test_deploy_rejects_insecure_nonlocal_config`, `test_host_and_container_server_bind_keep_proxy_security`, `test_docker_context_excludes_secrets_weights_and_history`. Assert chỉ ingress publish; deny insecure secrets/cookie/origins/proxy/LLM URL; không default Uvicorn access logging.
- [ ] Chạy `uv run --directory backend pytest tests/unit/test_deploy_contract.py` và quan sát FAIL trước khi viết implementation.
- [ ] Tạo multi-stage builds: locked install theo role, nonroot numeric UID/GID thống nhất private storage, build frontend static. Không COPY toàn repo, `.env`, historical archive, runs, caches, weights hoặc package evaluator vào runtime. API/worker/reconciler dùng shared private volume; chỉ model-service nạp model weights. Khai báo healthcheck, resource profile, graceful shutdown và dependency readiness.
- [ ] Compose có api/model-service/worker/reconciler/postgres/redis/milvus/etcd/minio/web. Private service network có outbound HTTPS có kiểm soát cho API; không dùng network `internal: true` theo cách chặn DeepSeek ngoài ý muốn. Worker/reconciler không cần DeepSeek key. Migration và seed là one-shot, không tự seed mỗi lần API khởi động.
- [ ] Test profile inject fake LLM/models rõ ràng, không fallback fake trong live profile. Model cache preflight phải báo thiếu file, không tự download trong unit/CI. Materialize corpus từ tracked canonical sources bằng generator hiện có, kiểm tra freeze hashes, không chạy freeze/ingest lại accepted benchmark để bootstrap.
- [ ] Chạy contract tests PASS; `docker compose ... config` và checker PASS cho local/test, FAIL cho cấu hình nonlocal cố ý sai. Lưu resolved config đã redact và image digest/license evidence trong `docs/results/phase8/packaging/`.
- [ ] Commit `feat(deploy): package secured multi-service runtime` trên nhánh thực thi tương lai `codex/phase8-deployment`; chưa tạo nhánh này ở lượt planning.

## Task 2 — P8.02: Nginx, TLS và deployed browser contract

**Files:** Create `infra/nginx/nginx.conf`, `infra/nginx/tls.conf.template`, `frontend/playwright.deploy.config.ts`, `frontend/e2e/deployment.spec.ts`; tests `backend/tests/integration/test_phase8_proxy.py`; modify deploy Compose và `frontend/package.json`.

**Interfaces:** Nginx phục vụ SPA và `/api/` nguyên prefix tới api:8000; không đổi API routes. Test origin qua `EKA_DEPLOY_BASE_URL`, riêng biệt Vite E2E cũ. Chỉ ingress web publish; `/internal/` và `/metrics` bên ngoài trả404.

- [ ] Viết negative/positive tests: boundary body limit, sign-in/refresh/logout same-origin, URL deep-link SPA, source download, grouped citations, SSE meta→progress→delta→citations→done và error không done; ACL revoke/supersede giữa stream giữ contract.
- [ ] Quan sát tests FAIL khi chưa có proxy. Không dùng fake buffering/mocked browser response để thay cho deployed proxy test.
- [ ] Cấu hình `proxy_buffering off`, không cache/compress buffer SSE; heartbeat15s đi qua proxy. Body ceiling khớp22,020,096bytes; timeouts không cắt chat180s/upload300s hợp lệ. Proxy oversized response kiểm tra/document status413; app vẫn giới hạn payload20MiB. Không log query string, cookie hoặc bearer; security headers tương thích SPA/CSP và existing auth.
- [ ] Local ingress HTTP loopback; nonlocal TLS certificates runtime mount, HTTPS redirect, secure cookies, explicit origin/proxy trust, không trust forwarded headers từ client. Không bật cloud deployment ở task này.
- [ ] Chạy `npm --prefix frontend run e2e:deploy` và proxy integration với fake providers PASS; kiểm tra TLS negative cases và route `/internal/metrics` không lộ. Lưu evidence `docs/results/phase8/proxy/`.
- [ ] Commit `feat(deploy): add secure same-origin proxy and SSE acceptance`.

## Task 3 — P8.03: Safe observability theo từng process

**Files:** Create `backend/app/observability/{__init__,metrics,collector}.py`, `infra/prometheus/{prometheus,alerts}.yml`, `infra/grafana/provisioning/datasources/prometheus.yml`, tests `backend/tests/unit/test_phase8_observability.py`, `backend/tests/integration/test_phase8_metrics.py`; modify `backend/pyproject.toml`, `backend/uv.lock`, `backend/app/main.py`, `backend/app/model_service_main.py`, `backend/app/workers/{worker,reconciler}.py` và actual DB retry entry point sau khi xác minh.

**Interfaces:** `OperationalSnapshot` dataclass gồm queued_age_seconds/running_jobs/stale_lease_jobs/cleanup_backlog/unknown_generations/pending_chat_age_seconds/collected_at; `collect_snapshot(session_factory, *, now) -> OperationalSnapshot`; `publish_snapshot(snapshot) -> None`; `record_deadlock_retry() -> None`; `PriorityInferenceScheduler.queue_depths() -> dict[str, int]` có đúng interactive/ingest, đọc dưới lock. API/sidecar private `/internal/metrics`; worker/reconciler private metrics listener, không publish ports.

- [ ] Viết tests cho exact metric names/closed labels, phân biệt0 với collection error, auth/route privacy, DB outage/stale lease, separate process registries và scheduler cancellation. Gài sentinel secret/question/document/email/UUID; assert không xuất hiện trong logs/metrics.
- [ ] Quan sát FAIL, rồi pin prometheus-client tương thích Python3.12 và lock đúng dependency graph. Dùng registry riêng, không bật multiprocess mode nếu chưa triển khai/kiểm thử đúng lifecycle.
- [ ] Export required metrics `ingestion_oldest_queued_age_seconds`, `ingestion_jobs{state="running"|"stale_lease"}`, `generation_cleanup_backlog`, `unknown_generation_count`, `model_service_queue_depth{lane="interactive"|"ingest"}`, `db_deadlock_retries_total`, `pending_chat_age_seconds`. Chỉ closed labels role/lane/state/method/route-template/status-class; cấm IDs, query, file/title, prompt hoặc token.
- [ ] Reconciler collect PG snapshot theo chu kỳ hiện có; cache bounded Milvus unknown-generation inspection, không scan toàn index trong HTTP scrape. Khi lỗi, expose collection-success0/staleness, giữ last-known hợp lệ; không giả metric0 hoặc xóa dữ liệu. Worker expose last successful poll timestamp cả khi idle. Instrument actual deadlock/serialization retry, không increment khi chỉ phát hiện lỗi. Nếu thiếu retry behavior SPEC đã yêu cầu, ghi prior-gate gap và xử lý đúng phạm vi qua review, không ghi counter0 để che thiếu behavior.
- [ ] Alerts ban đầu là operational proposal, không thay acceptance thresholds: queued age>300s kết hợp không worker poll/heartbeat>60s; stale lease>0 kéo dài2m; cleanup backlog>0 kéo dài15m; UNKNOWN_GENERATION>0; pending-chat age>210s; queue lane đạt cap16 kéo dài1m; deadlock retry tăng. Ghi rõ no-data/collect-failure alert và rationale. Prometheus private; Grafana optional, không credentials mặc định.
- [ ] Unit/integration + `promtool check config`/`promtool test rules` PASS; chứng minh private ingress không expose metrics và instrumentation không thay lock order/leases/fencing. Lưu `docs/results/phase8/observability/`; commit `feat(ops): add private low-cardinality metrics and alerts`.

## Task 4 — P8.02/§14: Backup, restore và rebuild có kiểm chứng

**Files:** Create `scripts/backup_stack.py`, `scripts/restore_stack.py`, `docs/runbooks/backup-restore.md`; modify `backend/app/cli/rebuild.py` chỉ nếu thiếu verification/maintenance safeguards; tests `backend/tests/unit/test_backup_contract.py`, `backend/tests/integration/test_phase8_restore.py`.

**Interfaces:** `backup_stack(*, project: str, destination: Path) -> Path` tạo manifest cuối; `restore_stack(*, backup: Path, target_project: str) -> dict[str, object]` chỉ empty disposable namespace. CLI chỉ nhận đường dẫn/project, credentials từ runtime; không password argv.

- [ ] Viết FAIL tests: tampered/incomplete manifest, missing binary, nonempty/wrong target, active writers, changed source/embedding revision. Assert từ chối trước mutation, source DB/volumes không đổi.
- [ ] Backup PG+private storage trong maintenance/quiesced writes: dừng API writes/worker/reconciler, pg_dump consistent, hash mỗi binary và manifest revision; không copy live inconsistent folders. Backup có permissions hạn chế; không track dump vào Git. Resume trong finally, báo đúng failure.
- [ ] Restore vào Compose project/volumes mới; kiểm tra Alembic/schema, users/memberships/ACL, doc/version/chunk IDs/text hashes, private binary hash và counters. Rebuild Milvus từ PG active READY/PUBLISHED chunks bằng CLI hiện có; verify IDs/revisions/ACL/count, switch replacement collection sau verify; giữ old collection đến khi xác minh xong. Không render/ingest lại corpus để giả restore thành công.
- [ ] Chạy disposable fake-model roundtrip + unauthorized source/version/download tests PASS; dữ liệu synthetic riêng, không mount hoặc reset volumes thật. `down` mặc định preserve volumes; destructive test cleanup chỉ explicit disposable namespace. RPO/RTO chỉ ghi sau khi đo. Lưu `docs/results/phase8/restore/`; commit `feat(ops): verify quiesced backup restore and index rebuild`.

## Task 5 — P8.04–P8.05: Split CI và clean-checkout commands

**Files:** Modify `.github/workflows/ci.yml`, `Makefile`, `scripts/doctor.py`; create `.github/workflows/full-integration.yml`, `.github/workflows/security-scans.yml`, `scripts/verify_release.py`, `backend/tests/unit/test_release_commands.py`, `docs/runbooks/clean-checkout.md`.

**Interfaces:** `make demo-up/demo-down/verify/eval/test-security/web`; `verify_release.py --report <path>` ghi gate records `{id,status,evidence,reason}` với PASS/FAIL/SKIPPED/BLOCKED/NOT_RUN, exit nonzero nếu mandatory fail/blocked. Không biến CLI flags thành API consent.

- [ ] Viết FAIL tests command wiring, missing dependencies/models/env, secret leakage, default eval no egress và preserve-volume down. Clean source checkout không có `.local`, runs, external archive hoặc host .env phải audit official results được.
- [ ] PR workflow: lint/format/mypy, evaluator offline62+regressions, backend/front units/build và **real PG/Redis `make test-integration-core`**. Full workflow: main, workflow_dispatch và full-integration label trên PR, real Milvus+Playwright+fake LLM; Milvus wait>=120s, đề xuất180s. Rà markers/dependencies của từng integration: core job chỉ chọn ca thật sự PG/Redis-only, không âm thầm skip ca cần Milvus rồi coi full coverage; full job nhận các ca cross-store/browser còn lại. Label/fork jobs checkout untrusted code không được nhận secrets; dùng pull_request, không pull_request_target chạy code PR.
- [ ] Pin dependency/secret scanner và license policy; scan tracked files, lockfiles, image history/build context. Không gửi .env/private backup/raw credentials vào scan artifacts. Scan findings không được auto-ignore để xanh CI.
- [ ] `make demo-up` preflight→build→start deps→explicit migration/bootstrap/optional seed→app readiness; bootstrap dùng env/interactive secret input, giữ existing users. Seed idempotent, missing manifest là lỗi bootstrap evidence, không coi users-only là corpus ingest PASS. `make demo-down` không `-v`.
- [ ] `make verify` liệt kê từng check thực sự chạy/skipped/blocked; offline/fake mặc định. `make eval` mặc định REPORT_ONLY: audit captured primary/secondary results và frozen hashes, ghi rõ không phải benchmark run mới. Mọi execute/re-evaluation là lệnh riêng có explicit scope/approval; không tự chạy TEST/Ragas hoặc reload quota.
- [ ] Chạy clean disposable checkout theo runbook, install locked dependencies và chuẩn bị cache/generated outputs đã kiểm chứng; upload→ingest→chat/browser bằng fake providers trên packaged stack. Không dùng archived evaluator hoặc injected host fixture ẩn để vượt gate.
- [ ] Chứng minh PR + full workflow PASS trên exact candidate SHA, bổ sung manual dispatch/label trigger evidence; artifact retention không lộ sensitive content. Lưu `docs/results/phase8/ci/`; commit `ci: split core and full deployment acceptance`.

## Task 6 — P8.05–P8.06: Release report, portfolio và quyết định cuối

**Files:** Modify `README.md`, `docs/STATUS.md`, `CHANGELOG.md`; create `docs/implementation/phase-8.md`, `docs/results/phase8/acceptance.{md,json}`, `THIRD_PARTY_NOTICES.md`, root `LICENSE` **sau lựa chọn của chủ repo**, `docs/runbooks/deployment.md`, demo2–4phút và license inventory dưới `docs/results/phase8/`.

**Interfaces:** Gate report dùng schema Task5; mỗi A08 gắn command/log/commit/environment, không acceptance bằng tổng test count. Link giữ nguyên Phase7 release snapshot/provenance và limitation qualifiers.

- [ ] Review dependency/model/container/font licenses và chọn root license với chủ repo. Nếu chưa chọn hoặc third-party terms chưa xác minh, đánh dấu release gate BLOCKED; không tự gán license.
- [ ] Viết README setup thật, architecture/ADRs, profiles, admin bootstrap, migration/seed, network/TLS, backup/restore, measured results, hardware, security scope và limitation. Phân biệt HTTP judge latency với RAG end-to-end; không claim generation improvement có statistical significance khi paired CI chứa0. Không ghi CV metrics chưa đo.
- [ ] Chạy regression/build/lint/typecheck + required security environments; final independent code review và final source/annotation integrity. Tái sử dụng historical real-model evidence với scope rõ ràng; không trình fake regression thành real-model attack test mới.
- [ ] Chuẩn bị **riêng** live deployed upload→ingest→chat smoke trên synthetic data qua DeepSeek: nêu số calls, tokens và USD cap trước khi xin duyệt. Chưa có phê duyệt ngân sách cho Phase8 smoke; chưa gọi. Fake-only success không được ghi là DeepSeek live deployment PASS.
- [ ] Sau phê duyệt riêng, chạy bounded live smoke, ghi usage/cost/error/ACL/citations; không tái chạy TEST benchmark hoặc judge. Quay demo2–4phút, không lộ secret/personally identifying data và không công bố nếu chưa được yêu cầu.
- [ ] Reconcile A00–A08 và SEC01–SEC78 với exact evidence; outstanding mandatory gap ⇒ release INCOMPLETE/BLOCKED. Commit documentation/evidence, push execution branch, mở Draft PR; chưa merge tự động.
- [ ] Local tag `v1.0` chỉ sau approval riêng, chỉ trỏ commit đã kiểm chứng. Không publish tag/cloud/release hoặc merge bằng approval chuẩn bị plan hiện tại.

## Acceptance matrix — chưa gate Phase8 nào được đánh dấu PASS

|Gate|Task|Bằng chứng cần có trước nghiệm thu|
|---|---|---|
|A08-1 clean checkout bootstrap|1,5|Fresh checkout/build/config/preflight/migrate/bootstrap/seed và healthy stack; không local hidden fixtures|
|A08-2 live upload→ingest→chat|1,2,5,6|Deployed browser flow+READY/index/citations/ACL; fake regression riêng, bounded DeepSeek smoke được duyệt riêng|
|A08-3 reject insecure nonlocal|1,2|Fail-fast config, no internal published ports, TLS/origin/cookie/proxy/secret negative tests|
|A08-4 backup/restore|4|Disposable roundtrip, original DB/binary hashes, ACL, replacement-index verification và fail-before-mutation tests|
|A08-5 PR + full CI|5|Exact SHA/run IDs của PR core PG/Redis và full Milvus/Playwright workflow, trigger coverage và scanners|
|A08-6 safe observability|2,3|Required metrics/alerts, multi-process correctness, no-data behavior, private endpoint và secret/content sentinel tests|
|A08-7 README reproducible|5,6|Runbook executed on fresh checkout, licenses/notices, actual results/hardware/limits, demo|
|A08-8 mandatory gates|6|A00–A08 + SEC01–SEC78 traceability with original scopes; không missing evidence; owner release decision|

## Order, risk và handoff

Thứ tự: Task1 → Task2 → Task3 → Task4 → Task5 → Task6. Task3/4 chỉ bắt đầu khi Task1 shared volumes/network được kiểm chứng. Task5 nhận cả metrics và restore tests. Không tách thêm evaluator/UI hay đổi retrieval config để làm thuận lợi deployment.

Các quyết định cần trước release, không cản việc review plan: chọn root LICENSE; có chạy optional Grafana hay không (mặc định không); domain/certificate nếu muốn nonlocal profile (local demo không cần domain); duyệt chi phí live DeepSeek smoke; duyệt tag/publication riêng. Chưa có deployment target cloud, nên plan không giả định Render/AWS/VPS.

Self-review: đủ P8.01–P8.06/A08-1–A08-8, §3.0/§14 operations và security retention; mỗi Review Focus đã có task/test; interface names thống nhất. Existing gaps ghi dưới dạng việc cần xác minh, không tự nâng gate cũ. Toàn bộ checkbox implementation còn unchecked.

Plan này chưa cấp quyền thực thi. Đề xuất thực thi tuần tự theo `executing-plans` khi người dùng duyệt; chưa dựng stack, gọi API hoặc triển khai Phase8 ở lượt này.
