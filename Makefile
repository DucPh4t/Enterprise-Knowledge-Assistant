.PHONY: doctor setup setup-models lint test api generate-corpus audit-corpus freeze-benchmark dev-baseline

SHELL := /bin/zsh
ROOT_DIR := $(CURDIR)
BACKEND_DIR := $(ROOT_DIR)/backend
UV := uv
PYTHON_VERSION := 3.12

doctor:
	@python3 "$(ROOT_DIR)/scripts/doctor.py"

setup:
	$(UV) sync --directory "$(BACKEND_DIR)" --python $(PYTHON_VERSION) --group dev --group corpus

setup-models:
	$(UV) sync --directory "$(BACKEND_DIR)" --python $(PYTHON_VERSION) --group dev --group corpus --group models

generate-corpus:
	$(UV) run --directory "$(BACKEND_DIR)" python "$(ROOT_DIR)/scripts/generate_corpus.py" --seed 42

audit-corpus:
	$(UV) run --directory "$(BACKEND_DIR)" python "$(ROOT_DIR)/scripts/audit_corpus.py"

freeze-benchmark:
	$(UV) run --directory "$(BACKEND_DIR)" python "$(ROOT_DIR)/scripts/freeze_benchmark.py"

dev-baseline:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" python "$(ROOT_DIR)/scripts/run_dev_baseline.py"

lint:
	$(UV) run --directory "$(BACKEND_DIR)" ruff check app tests
	$(UV) run --directory "$(BACKEND_DIR)" ruff format --check app tests
	$(UV) run --directory "$(BACKEND_DIR)" mypy app

test:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" pytest

api:
	@mkdir -p -m 700 "$(ROOT_DIR)/.local/storage/documents"
	$(UV) run --directory "$(BACKEND_DIR)" uvicorn app.main:app_factory --factory --host 127.0.0.1 --port 8000 --workers 1
