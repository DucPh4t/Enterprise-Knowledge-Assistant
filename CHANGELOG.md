# Changelog

All notable changes to Enterprise Knowledge Assistant (EKA) are documented here.

## [Unreleased]

### Phase 0 — Bootstrap, Environment & Compatibility Audit
- Initialized repository layout, `.gitignore`, `.env.example`, `README.md`, `Makefile`, and PR CI workflow (`.github/workflows/ci.yml`).
- Added Python 3.12 backend package (`backend/pyproject.toml`, `backend/uv.lock`) with Ruff, mypy (strict), and pytest.
- Implemented typed Settings with §3.0 normative startup configuration validation (`app/core/config.py`), HTTP correlation IDs (`app/core/ids.py`), structured JSON redacting logger (`app/core/logging.py`), centralized domain error hierarchy (`app/core/errors.py`), FastAPI app factory (`app/main.py`), `/api/v1/health/live` (200), and stub `/api/v1/health/ready` (503).
- Added read-only `scripts/doctor.py`, `docs/adr/0001-source-of-truth-and-storage.md`, `docs/STATUS.md`, and `docs/implementation/phase-0.md`.
