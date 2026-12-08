# Enterprise Knowledge Assistant (EKA)

Bilingual (Vietnamese/English) Enterprise RAG assistant for the synthetic organization **EKA Tech**, built following [ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md).

## Current Status

See [docs/STATUS.md](docs/STATUS.md) and [CHANGELOG.md](CHANGELOG.md). Currently at **Phase 0 (Bootstrap, Environment & Compatibility Audit)**.

## Quickstart (Phase 0 — Local Host)

Prerequisites:
- Python 3.12 (`uv` recommended)
- Docker Desktop / Docker Engine (for infra starting Phase 3/4)
- Node.js (for frontend starting Phase 6)

```bash
cp .env.example .env
make doctor
make setup
make lint
make test
make api
```

Health endpoints (Phase 0):
- `GET http://127.0.0.1:8000/api/v1/health/live` -> `200 OK`
- `GET http://127.0.0.1:8000/api/v1/health/ready` -> `503 Service Unavailable` (stub until Phase 4 infra is wired)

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
