# Enterprise Knowledge Assistant (EKA) — v1.0

Bilingual (Vietnamese/English) Enterprise RAG assistant for the synthetic organization **EKA Tech**, built following [ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md).

## Current Status

Primary Phase7 evaluation and the Ragas TEST supplement are human-accepted with
the documented limitations. The [integrated evaluation report](docs/results/evaluation.md)
covers R0–R5 retrieval,120single-turn/90multi-turn human ratings, accepted Luna C/F/CR,
security and latency/resources. The [final acceptance/release report](docs/results/phase7-final/acceptance-report.md)
records cleanup, verification and the accepted limitations. Historical evidence
and exact original execution sources are retained in the
[immutable archive and migration manifest](docs/archive/README.md). Phase7 was merged in [PR #6](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/pull/6)
at `646f140`. Phase0–8 are human-accepted; Phase8 acceptance on2026-12-13 explicitly
includes the documented security packaging, memory/swap and model limitations.
The approved real DeepSeek smoke passed3/3cases. See the
[Phase8 gates](docs/results/phase8/acceptance.md), [v1.0 release record](docs/results/phase8/release-v1.md),
[architecture](docs/architecture.md) and [start/login/demo guide](docs/runbooks/demo.md).
Release completion is verified against exact-SHA CI, PR7 merge and annotated tags.

## Quickstart (Local Host)

Prerequisites:
- Python 3.12 (`uv` recommended)
- Docker Desktop / Docker Engine (for infra starting Phase 3/4)
- Node.js (for frontend starting Phase 6)

```bash
cp .env.example .env
make doctor
make setup
make setup-frontend
uv sync --project evaluation/judge --python 3.12 --group dev --frozen
make lint
make test
make infra-up
make migrate
# Set a stable random JWT_SECRET of at least 32 bytes in .env first.
uv run --directory backend python -m app.cli.bootstrap_admin
make api
```

In separate terminals, run `make model-service`, `make worker`, then `make frontend`. Open `http://localhost:5173`; Vite proxies `/api` to the loopback API. Bootstrap credentials use environment variables or interactive prompts. Upload synthetic/public test documents through the UI. Real BGE models need the optional `make setup-models` environment and an initial model download. `LLM_PROVIDER=fake` explicitly selects offline generation; disabled DeepSeek returns503 rather than fake output.

Health endpoints:
- `GET http://127.0.0.1:8000/api/v1/health/live` -> `200 OK`
- `GET http://127.0.0.1:8000/api/v1/health/ready` -> `200` when PostgreSQL, Redis and Milvus are ready, otherwise `503`. Readiness requires no external LLM call.

## Phase 6 verification

`make lint`, `make test`, `make build-frontend` and `make test-integration` cover the typed client, parsers/auth, backend and isolated infrastructure regressions. With infrastructure running, install Chromium using `cd frontend && npx playwright install chromium`, then run `make test-e2e`. Playwright starts a disposable fixture API and Vite; stop an existing API on8000 first. Fixture users, schema, collection, Redis namespace and private files are synthetic and isolated. Test-control routes exist only in `backend/tests/e2e/server.py`, never in the production factory.

The optional live retrieval check uses a fresh fixture server: start `make model-service` with cached models, then `uv run --directory backend python -m tests.e2e.server --port 8002 --real-models` and `uv run --directory backend python -m tests.e2e.real_model_demo`. It uses real shared BGE embedding/reranking with fake generation and makes no paid LLM call. Browser traces are disabled because they can contain Authorization headers; only synthetic screenshots are retained locally.

## Model & Data Policy

- **Unit tests & CI:** 100% model-free and offline (`ALLOW_EXTERNAL_LLM=false`, fake providers).
- **Synthetic corpus only:** No real employee/company data or PII may ever be committed or sent to external APIs.
- **Local retrieval models (Phase 1+):** `BAAI/bge-m3` (MIT) and `BAAI/bge-reranker-v2-m3` (Apache-2.0) require an initial download on first use and are cached locally.
- **Generation LLM:** release deployment uses explicitly selected `deepseek-flash`, thinking disabled ([ADR0010](docs/adr/0010-explicit-deployment-deepseek-model.md)); historical Phase7 `deepseek-chat` measurements remain unchanged. Inference requires `DEEPSEEK_API_KEY`, explicit synthetic approval, `ALLOW_EXTERNAL_LLM` and cost controls. The start/demo guide defaults to fake generation with real local retrieval and no paid API.

## Documentation

- Specification: [ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md)
- Architecture Decisions: [docs/adr/0001-source-of-truth-and-storage.md](docs/adr/0001-source-of-truth-and-storage.md)
- Phase Reports: [docs/implementation/phase-0.md](docs/implementation/phase-0.md)
- Status Tracker: [docs/STATUS.md](docs/STATUS.md)

## Final Phase7 evaluation

[Integrated results](docs/results/evaluation.md) cover R0–R5 retrieval, primary human
rubric, the accepted Luna-only C/F/CR secondary evaluation, security, browser/RAG
latency/resources and multi-turn failure propagation. Means, denominators and
paired95%CIs are reported separately; generation CIs include0.

```sh
make ragas-audit   # offline validation of captured results; no model/API
make test-ragas    # strict schemas/quota/resume/migration tests with mock transport
```

Canonical implementation: `evaluation/ragas`, single CLI `evaluation/run_ragas.py`.
[Acceptance/release review](docs/results/phase7-final/acceptance-report.md),
[protocol](docs/results/ragas/protocol.md), [source archive/migration](docs/archive/README.md).
Frozen data, annotations and raw execution evidence are preserved. Phase8 does
not change those measurements or the selected retrieval configuration.

## Packaged deployment (Phase8)

Follow the [deployment runbook](docs/runbooks/deployment.md) for private environment
setup, cached models, explicit migrations/admin bootstrap and same-origin proxy.
The fake-provider acceptance profile is explicit; it never substitutes for a
configured real provider. HTTP binds loopback; nonlocal use requires TLS, Secure
cookies, exact origins and a configured trusted proxy. Private services and metrics
have no published ports.

[Clean-checkout verification](docs/runbooks/clean-checkout.md),
[backup/isolated restore](docs/runbooks/backup-restore.md),
[implementation](docs/implementation/phase-8.md),
[security remediation/limitations](docs/adr/0009-temporary-json-security-compatibility.md),
[acceptance evidence](docs/results/phase8/acceptance.md). The owner will record an actual
portfolio demo later; no placeholder video link is published. Historical synthetic
test-recording evidence is retained. [Final real-provider smoke/resources](docs/results/phase8/live/report.md)
are recorded separately (3/3cases,4totalHTTPattempts,0retries). Release model/thinking
are explicit env choices per [ADR0010](docs/adr/0010-explicit-deployment-deepseek-model.md).
Warm idle3.49GiB and sampled retrieval peak4.49GiB were measured on Docker Desktop
ARM64/two-vCPU affinity; swap was used. Actual cloud2OCPU/12GB was not measured. Code is
[MIT licensed](LICENSE); dependencies and models retain their
[own licenses](THIRD_PARTY_NOTICES.md). Generic `pip check` still FAILS one documented
PyMilvus dependency-name metadata exception ([ADR0009](docs/adr/0009-temporary-json-security-compatibility.md));
the explicit runtime/dependency verifier passes. No cloud24/7 deployment or Phase9 is included.
