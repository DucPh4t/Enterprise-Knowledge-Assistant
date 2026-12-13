FROM python:3.12.12-slim-bookworm@sha256:593bd06efe90efa80dc4eee3948be7c0fde4134606dd40d8dd8dbcade98e669c AS build
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
RUN pip install --no-cache-dir uv==0.9.17
WORKDIR /app/backend
COPY backend/pyproject.toml backend/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project --group corpus
COPY backend/app ./app
COPY backend/alembic.ini ./
COPY backend/alembic ./alembic
RUN uv sync --frozen --no-dev --group corpus

FROM build AS model-build
RUN uv sync --frozen --no-dev --group corpus --group models

FROM python:3.12.12-slim-bookworm@sha256:593bd06efe90efa80dc4eee3948be7c0fde4134606dd40d8dd8dbcade98e669c AS runtime
RUN groupadd --gid 10001 eka && useradd --uid 10001 --gid eka --create-home eka && mkdir -p /data/documents /models && chown -R eka:eka /data /models
WORKDIR /app/backend
COPY --from=build /app/backend /app/backend
ENV PATH=/app/backend/.venv/bin:$PATH PYTHONUNBUFFERED=1 HF_HOME=/models HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
COPY data/synthetic/sources /app/data/synthetic/sources
COPY data/synthetic/corpus.lock.json /app/data/synthetic/corpus.lock.json
COPY data/benchmark/principals.json /app/data/benchmark/principals.json
USER 10001:10001
HEALTHCHECK --interval=15s --timeout=5s --start-period=15s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/v1/health/live', timeout=3)"
CMD ["python", "-m", "app.cli.serve", "--host", "0.0.0.0"]

FROM runtime AS models
COPY --from=model-build /app/backend/.venv /app/backend/.venv
USER 10001:10001
HEALTHCHECK --interval=15s --timeout=5s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/internal/health/live', timeout=3)"
CMD ["uvicorn", "app.model_service_main:app_factory", "--factory", "--host", "0.0.0.0", "--port", "8001", "--no-access-log"]
