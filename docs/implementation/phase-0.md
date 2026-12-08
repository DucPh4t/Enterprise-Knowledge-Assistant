# Phase 0 Implementation Report — Bootstrap, Environment & Compatibility Audit

**Spec:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md`  
**Date:** 2026-12-08  
**Status:** DONE (Phase 0 skeleton & audit complete; live Milvus `đ→d` empirical smoke test noted below for Phase 3 infra spin-up)

---

## 1. Objectives

Deliver a clean, reproducible Python 3.12 backend skeleton with strict startup configuration validation, `X-Request-ID` correlation, structured JSON redacting logs, normalized domain errors, `/api/v1/health/live` (200), stub `/api/v1/health/ready` (503), `Makefile`, PR CI workflow, ADR-0001, and a verified hardware/API/license compatibility matrix (`P0.01`–`P0.05`, `A00-1`–`A00-8`).

## 2. Environment & Compatibility Matrix (`P0.01`, `A00-8`)

### Host Hardware & Runtimes (Measured)

| Component | Measured Value |
|---|---|
| OS / Kernel | macOS 26.3 (Build `25D125`), Darwin `25.3.0` (`arm64`) |
| CPU | Apple M4 (10 cores, ARM64) |
| Host RAM | 16 GiB (`17,179,869,824` bytes) |
| Docker Engine / Compose | Docker `29.0.1` (`aarch64`), Compose `v2.40.3-desktop.1` |
| Docker VM Memory | ~7.65 GiB (`8,217,448,448` bytes) |
| Disk Free | ~88.5–91 GiB on `/System/Volumes/Data` |
| Python (pinned) | CPython `3.12.12` (`/opt/homebrew/bin/python3.12`) |
| Package Manager | `uv 0.10.9` |
| Node / npm | `v25.2.1` / `11.6.2` |
| Recommended Host Profile | `LOCAL_RESOURCE_PROFILE=low_memory` (`CHAT_MAX_INFLIGHT_GLOBAL=1`), API/worker/model-service on host, PG/Redis/Milvus in Docker |

### Dependency, API & License Audit (`P0.01`)

| Component | Status | Verification & License Notes |
|---|---|---|
| **FastAPI (`0.165.2`)** | Verified locally | MIT License. Confirmed native `fastapi.sse.EventSourceResponse` and `fastapi.sse.ServerSentEvent` are present (`True`, `True`), ready for Phase 6 validated-answer SSE. |
| **Uvicorn (`0.56.0`), Pydantic (`2.14.4`), HTTPX (`0.29.0`)** | Verified locally | Permissive (BSD-3 / MIT). Locked in `backend/uv.lock`. |
| **DeepSeek API (`deepseek-chat`)** | Verified via official docs | OpenAI-compatible `POST https://api.deepseek.com/chat/completions`, supports `response_format={"type": "json_object"}` (requires `"json"` keyword in prompt), `max_tokens`, and returns `usage` token counts + prompt-cache hit breakdown. Offloads 3–6 GB local LLM RAM. **Synthetic/public corpus only**; gated by `ALLOW_EXTERNAL_LLM` and `LLM_MAX_COST_USD_PER_RUN`. Live API key smoke test scheduled for Phase 2 (`P2.06`). |
| **Local Embedding / Reranker (Phase 1+)** | License verified | `BAAI/bge-m3` (MIT), `BAAI/bge-reranker-v2-m3` (Apache-2.0). Will run inside shared `model-service` sidecar (Phase 4+) on CPU `float32` initially (MPS verified experimentally before enabling). |
| **Parsers (Phase 1+)** | License verified | `pypdf` (BSD-3-Clause), `python-docx` (MIT). No `PyMuPDF` (AGPL-3.0). |
| **Milvus 2.6.x / PyMilvus (Phase 3+)** | Docs verified; live container deferred to Phase 3 | Official Milvus standalone publishes native `linux/arm64` images and supports `FunctionType.BM25` + custom analyzer `{"tokenizer": "standard", "filter": ["lowercase", "asciifolding"]}` + `FLAT` exact dense index. Exact empirical check of whether Milvus `asciifolding` folds Vietnamese `đ/Đ → d` will run against live Milvus container in Phase 3 (`P3.03`, `A03-9`). |

## 3. Changes Made

- **Repository foundation:** `.gitignore`, `.env.example`, `README.md`, `Makefile`, `CHANGELOG.md`, `.github/workflows/ci.yml`, `scripts/doctor.py`.
- **Backend package (`backend/`):**
  - `pyproject.toml` + `uv.lock` (Python 3.12, `fastapi==0.165.2`, `uvicorn==0.56.0`, `pydantic==2.14.4`, `pydantic-settings==2.16.4`, `httpx==0.29.0`, dev: `pytest==9.2.0`, `ruff==0.17.6`, `mypy==1.20.2`).
  - `app/core/config.py`: typed `Settings`, fixed `CHAT_MAX_INFLIGHT_PER_USER=1`, profile-derived `effective_chat_max_inflight_global`, repo-root `resolved_storage_root`, and full §3.0 normative startup validation (zero secret values leaked in errors).
  - `app/core/ids.py`: `X-Request-ID` validation/generation + `ContextVar`.
  - `app/core/errors.py`: centralized `DomainErrorCode` enum and typed domain exceptions.
  - `app/core/logging.py`: single-line JSON formatter with recursive key + pattern redaction (`Bearer`, `sk-...`, DB passwords, raw prompts/questions).
  - `app/schemas/common.py`: normalized `ErrorResponse` and `HealthLiveResponse`.
  - `app/api/v1/health.py` & `app/main.py`: FastAPI app factory, request-ID/access-log middleware, exception handlers, `GET /api/v1/health/live` (200), stub `GET /api/v1/health/ready` (503). No authless document routes.
- **Unit tests (`backend/tests/unit/`):** `test_health.py`, `test_config.py`, `test_logging_and_errors.py` (33 tests, 100% offline/model-free).
- **Docs:** `docs/adr/0001-source-of-truth-and-storage.md`, `docs/STATUS.md`, `docs/implementation/phase-0.md`.

## 4. Verification Commands & Results

```bash
make doctor
make setup
uv sync --directory backend --python 3.12 --group dev --frozen
make lint
make test
uv run --directory backend ruff check ../scripts/doctor.py
```

- `uv sync --frozen`: `Audited 35 packages in 0.54ms` (PASS)
- `ruff check app tests` & `ruff check ../scripts/doctor.py`: `All checks passed!` (PASS)
- `ruff format --check app tests`: `17 files already formatted` (PASS)
- `mypy app` (strict): `Success: no issues found in 12 source files` (PASS)
- `ALLOW_EXTERNAL_LLM=false pytest`: `33 passed in 0.70s` (PASS)
- FastAPI SSE check: `fastapi: 0.165.2 sse: True True` (PASS)

## 5. Acceptance Gates (`A00-1`–`A00-8`)

| Gate | Status | Evidence |
|---|---|---|
| `A00-1` | PASS | `make setup` and `uv sync --frozen` succeeded cleanly with Python 3.12.12 (`backend/uv.lock`). |
| `A00-2` | PASS | `test_health_live_returns_200_and_valid_request_id` (`GET /api/v1/health/live` -> `200`). |
| `A00-3` | PASS | `test_health_ready_stub_returns_503_normalized_error` (`GET /api/v1/health/ready` -> `503`). |
| `A00-4` | PASS | `make lint` (`ruff` + `mypy --strict`) and `make test` green; `.github/workflows/ci.yml` configured. |
| `A00-5` | PASS | `test_always_on_invariants_reject_invalid_values` + `test_production_rejects_insecure_defaults_without_leaking_secrets` (23 parametrized cases). |
| `A00-6` | PASS | All 33 unit tests pass inside no-network sandbox with `ALLOW_EXTERNAL_LLM=false` and zero model weights. |
| `A00-7` | PASS | `.env.example` uses `127.0.0.1` loopback and repo-relative `./.local/storage/documents`; verified via `make doctor` and `test_default_dev_settings_valid_and_host_storage_resolves_to_repo_root`. |
| `A00-8` | PASS | Hardware, Docker VM RAM (~7.65 GiB), FastAPI `0.165.2` native SSE, DeepSeek API contract, and dependency licenses documented above. |

## 6. Remaining Risks & Next Phase

- **Milvus `asciifolding` on Vietnamese `đ/Đ`:** Confirmed supported in official docs for general diacritics, but empirical testing of `đ/Đ → d` against live Milvus 2.6.x container remains to be measured in Phase 3 (`P3.03`).
- **Git repository not initialized yet:** Workspace is not currently a Git repo (left uninitialized until user confirms).
- **Starlette deprecation warning:** `fastapi.testclient` emitted a benign `StarletteDeprecationWarning` regarding `httpx` vs `httpx2` in Starlette `1.10.0`; monitor in future upgrades.
- **Next Phase:** **Phase 1 — Canonical Corpus Freeze, Parsing, Chunking & Local Embedding** (`P1.01`–`P1.06`, `A01-1`–`A01-17`, `SEC22`, `SEC37`).
