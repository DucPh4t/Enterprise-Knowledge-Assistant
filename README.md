# Enterprise Knowledge Assistant (EKA)

Bilingual (Vietnamese/English) Enterprise RAG assistant for the synthetic organization **EKA Tech**, built following [ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md).

## Current Status

Primary Phase7 evaluation and the Ragas TEST supplement are human-accepted with
the documented limitations. The [integrated evaluation report](docs/results/evaluation.md)
covers R0–R5 retrieval,120single-turn/90multi-turn human ratings, accepted Luna C/F/CR,
security and latency/resources. The [final acceptance/release report](docs/results/phase7-final/acceptance-report.md)
records cleanup, verification and remaining pre-merge review. Historical evidence
and exact original execution sources are retained in the
[immutable archive and migration manifest](docs/archive/README.md). This cleanup
has not been merged; Phase8 implementation has not started.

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
- **Generation LLM (Phase 2+):** DeepSeek API (`deepseek-chat`) via `DEEPSEEK_API_KEY` on authorized synthetic corpus only, gated by `ALLOW_EXTERNAL_LLM` and `LLM_MAX_COST_USD_PER_RUN`.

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
Frozen data, annotations and raw execution evidence are preserved. No merge or
Phase8 implementation is included in this finalization.
