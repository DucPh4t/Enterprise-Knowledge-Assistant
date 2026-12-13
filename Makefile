.PHONY: doctor setup setup-models lint test api generate-corpus audit-corpus freeze-benchmark dev-baseline infra-up infra-down test-milvus eval-retrieval migrate seed model-service worker reconciler reconcile-apply test-integration-core test-integration

infra-up:
	docker compose -f "$(CURDIR)/infra/compose/core.compose.yaml" up -d
	docker compose -f "$(CURDIR)/infra/compose/milvus.compose.yaml" up -d

infra-down:
	docker compose -f "$(CURDIR)/infra/compose/milvus.compose.yaml" down
	docker compose -f "$(CURDIR)/infra/compose/core.compose.yaml" down

migrate:
	$(UV) run --directory "$(BACKEND_DIR)" alembic upgrade head

seed:
	$(UV) run --directory "$(BACKEND_DIR)" python -m app.cli.seed

model-service:
	$(UV) run --directory "$(BACKEND_DIR)" uvicorn app.model_service_main:app_factory --factory --host 127.0.0.1 --port 8001 --workers 1

worker:
	$(UV) run --directory "$(BACKEND_DIR)" python -m app.workers.worker

reconciler:
	$(UV) run --directory "$(BACKEND_DIR)" python -m app.workers.reconciler

reconcile-apply:
	$(UV) run --directory "$(BACKEND_DIR)" python -m app.cli.reconcile --apply

test-integration-core:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" pytest -m "integration_core and not milvus" -p no:cacheprovider tests/integration

test-integration:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" pytest -m "integration_core or milvus" -p no:cacheprovider tests/integration

test-milvus:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(CURDIR)/backend" pytest -m milvus -p no:cacheprovider tests/integration

eval-retrieval:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(CURDIR)/backend" python "$(CURDIR)/evaluation/run_retrieval.py"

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
	"$(CURDIR)/backend/.venv/bin/ruff" check evaluation/ragas evaluation/run_ragas.py evaluation/judge/tests
	"$(CURDIR)/backend/.venv/bin/ruff" format --check evaluation/ragas evaluation/run_ragas.py evaluation/judge/tests
	"$(CURDIR)/backend/.venv/bin/ruff" check --config backend/pyproject.toml scripts/check_deploy_config.py scripts/stack_backup.py scripts/deploy_stack.py scripts/verify_release.py scripts/phase8
	"$(CURDIR)/backend/.venv/bin/ruff" format --check --config backend/pyproject.toml scripts/check_deploy_config.py scripts/stack_backup.py scripts/deploy_stack.py scripts/verify_release.py scripts/phase8
	$(UV) run --directory "$(BACKEND_DIR)" ruff check app tests
	$(UV) run --directory "$(BACKEND_DIR)" ruff format --check app tests
	$(UV) run --directory "$(BACKEND_DIR)" mypy app
	npm --prefix "$(ROOT_DIR)/frontend" run typecheck

test:
	ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false RAGAS_DO_NOT_TRACK=true "$(CURDIR)/evaluation/judge/.venv/bin/pytest" evaluation/judge/tests -q
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" pytest
	npm --prefix "$(ROOT_DIR)/frontend" test

api:
	@mkdir -p -m 700 "$(ROOT_DIR)/.local/storage/documents"
	$(UV) run --directory "$(BACKEND_DIR)" python -m app.cli.serve

.PHONY: frontend setup-frontend test-e2e build-frontend

setup-frontend:
	npm --prefix "$(ROOT_DIR)/frontend" ci

frontend:
	npm --prefix "$(ROOT_DIR)/frontend" run dev

build-frontend:
	npm --prefix "$(ROOT_DIR)/frontend" run build

test-e2e:
	ALLOW_EXTERNAL_LLM=false npm --prefix "$(ROOT_DIR)/frontend" run e2e

.PHONY: ragas-audit test-ragas
ragas-audit:
	ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false RAGAS_DO_NOT_TRACK=true "$(CURDIR)/evaluation/judge/.venv/bin/python" evaluation/run_ragas.py --mode audit

test-ragas:
	ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false RAGAS_DO_NOT_TRACK=true "$(CURDIR)/evaluation/judge/.venv/bin/pytest" evaluation/judge/tests -q

.PHONY: ragas-history-audit
ragas-history-audit:
	ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false RAGAS_DO_NOT_TRACK=true "$(CURDIR)/evaluation/judge/.venv/bin/python" evaluation/run_ragas.py --mode audit-history

.PHONY: demo-up demo-down verify eval test-security web
demo-up:
	python3 scripts/deploy_stack.py up $(DEPLOY_ARGS)

demo-down:
	python3 scripts/deploy_stack.py down $(DEPLOY_ARGS)

verify:
	python3 scripts/verify_release.py $(VERIFY_ARGS)

eval:
	ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false RAGAS_DO_NOT_TRACK=true "$(CURDIR)/evaluation/judge/.venv/bin/python" evaluation/run_ragas.py --mode audit

test-security:
	ALLOW_EXTERNAL_LLM=false $(UV) run --directory "$(BACKEND_DIR)" pytest -m "integration_core or milvus" -p no:cacheprovider tests/integration

web:
	npm --prefix "$(ROOT_DIR)/frontend" run dev
