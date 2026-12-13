# Enterprise Knowledge Assistant

A Vietnamese/English knowledge assistant that answers questions from internal
policies with document citations, version-aware retrieval and group-based access
control. EKA includes document ingestion, persistent conversations, a browser UI
and a reproducible evaluation suite built on a synthetic company corpus.

The **v1.0** release runs as a private Docker Compose stack. Its local deployment
and evaluation scope is documented; it is not a claim of production cloud capacity.

## Features

- Upload Markdown/text, PDF and DOCX documents; track ingestion jobs and versions.
- Retrieve with dense vectors, BM25, hybrid fusion and optional local reranking.
- Restrict retrieval and source downloads by role, group ACL and active version.
- Stream validated answers and citations over SSE, with source drill-down and replay.
- Keep conversations and citation provenance in PostgreSQL, including multi-turn history.
- Authenticate with Argon2id passwords, short-lived JWTs and rotating refresh sessions.
- Run ingestion workers with leased PostgreSQL jobs, generation fencing and reconciliation.
- Operate with private metrics, locked dependencies and verified backup/restore procedures.

## Architecture

```mermaid
flowchart LR
    UI[React browser UI] --> Web[Nginx / same-origin proxy]
    Web --> API[FastAPI / authorization / SSE]
    API --> PG[(PostgreSQL)]
    API --> Redis[(Redis)]
    API --> Milvus[(Milvus)]
    API --> Models[Shared BGE model sidecar]
    API --> LLM[Explicit generation provider]
    PG --> Worker[Ingestion worker / reconciler]
    Worker --> Files[Private document storage]
    Worker --> Models
    Worker --> Milvus
```

PostgreSQL owns users, ACLs, document versions, jobs, index generations, messages and
citation provenance. Milvus holds the retrieval index; Redis supplies shared rate
and admission controls. One model sidecar serves local embedding/reranking. Only
the web ingress is published by default; storage, databases and metrics stay private.
See the [architecture overview](docs/architecture.md) and
[design decisions](docs/adr/0001-source-of-truth-and-storage.md).

## RAG pipeline

1. Validate an upload, parse its content and create token-aware chunks with locators.
2. Embed chunks with **BGE-M3** and build an isolated Milvus index generation.
3. Filter by access rights and document version; retrieve dense and/or BM25 candidates.
4. Combine hybrid candidates with reciprocal rank fusion and rerank with
   **BGE reranker v2 m3**.
5. Build a bounded context with source identifiers and conversation history.
6. Generate a structured response, validate citations, persist provenance and recheck
   access/version state before SSE delivery. Abstain when evidence is insufficient.

The selected R3 configuration was chosen on DEV: dense/sparse top-k `30`, fusion
`20`, RRF constant `60`, context top-k `5`, and lowercase/ASCII-folding analysis.
Frozen TEST results were not used for tuning. The existing service path reranks in
both retrieval and chat; that latency cost remains disclosed rather than redesigned.

## Technology stack

| Area | Components |
|---|---|
| API and persistence | Python 3.12, FastAPI, Pydantic, SQLAlchemy, Alembic, PostgreSQL 16 |
| Retrieval | Milvus 2.6, BM25, RRF, BGE-M3, BGE reranker v2 m3 |
| Model serving | PyTorch, Transformers, sentence-transformers; shared HTTP sidecar |
| Web | React 19, TypeScript, Vite, TanStack Query, React Router |
| Operations | Docker Compose, Nginx, Redis 7, Prometheus; optional Grafana |
| Verification | pytest, Ruff, mypy, Vitest, Playwright, GitHub Actions |
| Evaluation | Frozen retrieval benchmark, human rubric, isolated Ragas evaluator |

Deployment explicitly selects **DeepSeek Flash with thinking disabled**. Historical
quality experiments used `deepseek-chat`; their results are not relabeled as Flash
results. The secondary evaluator's sole judge is `cx/gpt-6-luna` through 9Router.
Neither the judge nor its dependencies are required by the serving stack.

## Docker Compose quick start

Requires Docker Engine/Desktop with Compose **2.24.4+**, Python 3.12 and `make`.
Image builds install locked dependencies; model weights are not baked into images.

This first walkthrough uses **explicit fake embedding/reranking and generation**.
It needs no API key or model weights and demonstrates application flows, not model
quality. Real-provider failures never silently fall back to fake answers.

```sh
git clone https://github.com/DucPh4t/Enterprise-Knowledge-Assistant.git
cd Enterprise-Knowledge-Assistant

# Create private service secrets without printing them or overwriting an existing env.
python3 - <<'PY'
from pathlib import Path
import os, secrets
private = Path('.local')
private.mkdir(exist_ok=True, mode=0o700)
os.chmod(private, 0o700)
values = {name: secrets.token_urlsafe(48) for name in
          ('EKA_POSTGRES_PASSWORD', 'EKA_MINIO_PASSWORD', 'JWT_SECRET')}
values.update(LLM_PROVIDER='fake', ALLOW_EXTERNAL_LLM='false',
              ALLOW_EXTERNAL_JUDGE='false', DEEPSEEK_API_KEY='')
lines = Path('infra/compose/deploy.env.example').read_text().splitlines()
lines = [line.split('=', 1)[0] + '=' + values[line.split('=', 1)[0]]
         if '=' in line and line.split('=', 1)[0] in values else line for line in lines]
fd = os.open(private / 'deploy.env', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as output:
    output.write('\n'.join(lines) + '\n')
PY

make demo-up DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy --test-profile'
docker compose --project-name eka-deploy --env-file .local/deploy.env \
  -f infra/compose/deploy.compose.yaml -f infra/compose/deploy.test.compose.yaml \
  --profile tools run --rm bootstrap-admin
```

Open **http://localhost:8080**. Bootstrap prompts for your admin email, display name
and password; log in with those credentials. There is no default password.
Upload a synthetic document, select an access group, wait for ingestion to become
ready, then ask a question and open its citation. Readiness requires no inference:

```sh
curl --fail http://localhost:8080/api/v1/health/ready
```

Stop without deleting accounts or documents:

```sh
make demo-down DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy --test-profile'
```

For **real local retrieval**, prepare the pinned BGE cache and omit the test override;
keep `LLM_PROVIDER=fake` for a no-API walkthrough. The
[start/login guide](docs/runbooks/demo.md) explains cache reuse and manual operation.
For real generation, configure an explicitly authorized provider, synthetic-data
scope and budget; the completed release smoke approval is not reusable.
[TLS, environment precedence and deployment profiles](docs/runbooks/deployment.md)
and [backup/restore](docs/runbooks/backup-restore.md) cover operational setup.

## Evaluation results

The frozen synthetic corpus contains **42 logical documents / 52 source versions**
and **723 evaluation chunks**. Retrieval evaluates 150 TEST questions, with quality
means on **110 positive questions**; 40 negative cases are diagnostics. Human
review covers **120 single-turn outputs and 90 multi-turn responses**.

| Retrieval mode | Evidence Coverage@5 | All Evidence@5 | Chunk Hit@5 | Chunk nDCG@5 |
|---|---:|---:|---:|---:|
| R0: dense | 0.8515 | 0.8182 | 0.8727 | 0.7416 |
| R1: BM25 | 0.8288 | 0.7727 | 0.8636 | 0.7345 |
| R2: hybrid | 0.7955 | 0.7545 | 0.8182 | 0.7184 |
| R3: hybrid + reranker | 0.9205 | 0.8818 | 0.9455 | 0.8327 |
| R4: dense + reranker | 0.8705 | 0.8364 | 0.8909 | 0.7938 |
| R5: BM25 + reranker | 0.8205 | 0.7818 | 0.8455 | 0.7534 |

**Human evaluation is primary.** Single-turn scores are normalized to `[0,1]`:

| Metric | R0 | R3 | Denominator per mode |
|---|---:|---:|---|
| Answer correctness | 0.8750 | 0.9083 | 60 |
| Faithfulness | 0.8295 | 0.8636 | 44 numeric; 16 correct-abstention N/A |
| Citation support | 0.8295 | 0.8636 | 44 numeric; 16 correct-abstention N/A |
| Policy adherence | 0.8833 | 0.9167 | 60 |

**Ragas is secondary**, calibrated on DEV and evaluated on the same frozen outputs:

| Metric | R0 | R3 | Valid R0 / R3 | N/A R0 / R3 |
|---|---:|---:|---:|---:|
| Rubric correctness | 0.875000 | 0.908333 | 60 / 60 | 0 / 0 |
| Faithfulness | 0.972973 | 0.981136 | 37 / 39 | 23 / 21 |
| Context recall | 0.856061 | 0.875000 | 44 / 44 | 16 / 16 |

Native Ragas faithfulness excludes incorrect refusals that human evaluation counts
as failures; these means have different eligibility sets. Context Precision failed
calibration and remains **UNRELIABLE**; Answer Relevancy is DEV diagnostic only.

All human and Ragas generation-quality paired 95% confidence intervals include
zero: **the generation-quality improvement is not statistically conclusive**.
Retrieval uses separate fact-family clustered comparisons. Zero observed ACL leaks
is scoped evidence, not proof against every attack. Historical browser first-visible
RAG latency is p50 **19.60 s** / p95 **25.40 s**; judge HTTP latency is a different
population. The [full evaluation report](docs/results/evaluation.md) preserves
all denominators, confidence intervals, provenance and failure cases.

## Project structure

```text
backend/
  app/               API routes, services, domain, providers, storage and workers
  alembic/           PostgreSQL schema migrations
  tests/             Unit, integration and browser-fixture support
evaluation/
  ragas/             Canonical secondary evaluator
  judge/             Isolated evaluator dependencies, fixtures and tests
  run_*.py           Explicit experiment/audit entrypoints
frontend/
  src/               React pages, typed API/auth/SSE client and components
  e2e/               Browser and packaged-deployment acceptance tests
infra/               Compose profiles, Nginx, metrics and dashboard provisioning
scripts/             Corpus preparation, deployment, backup and verification tools
data/                Synthetic sources, frozen benchmarks and review annotations
docs/                Architecture, ADRs, runbooks and retained experiment evidence
```

Historical result snapshots intentionally retain their original state and paths;
they are not live operational instructions. See the
[immutable archive guide](docs/archive/README.md) and
[repository audit](docs/maintenance/repository-audit.md) for retention decisions.
Private environments, runtime state, model caches and agent work records are not
product source or release assets.

## Development and testing

Development requires Python 3.12, `uv` and Node.js 24. Install locked environments:

```sh
uv sync --directory backend --python 3.12 --group dev --group corpus --frozen
uv sync --project evaluation/judge --python 3.12 --group dev --frozen
npm --prefix frontend ci

ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make lint
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test
npm --prefix frontend run build
make eval           # Read-only validation of captured results; no experiment or API
```

`make setup-models` adds the optional local model dependencies. To run real PG/Redis/
Milvus integration regressions, use disposable infrastructure with `make infra-up`
then `ALLOW_EXTERNAL_LLM=false make test-integration`. Browser tests also require
that infrastructure and a separately installed Playwright Chromium browser (`npm ci`
does not install it):

```sh
make infra-up
(cd frontend && npx playwright install chromium)
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test-e2e
```

Browser tests use isolated synthetic fixtures and fake generation. Keep the
fixture API port free. See [clean-checkout verification](docs/runbooks/clean-checkout.md)
for CI profiles and [the specification](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md)
for contracts. Benchmark runners are explicit experiments; they are not startup or
routine verification commands.

## Security and limitations

- Only synthetic company data is used. Never commit credentials, private env files,
  real employee data or model-account tokens. Private service secrets stay outside
  Git and image layers; do not publish resolved Compose configuration.
- Authentication, ACL/version rechecks, rate limits, private ingress and metrics,
  upload/parser constraints and generation fencing are covered by scoped tests.
  Nonlocal access requires TLS, secure cookies, exact origins and trusted proxies.
- **Generic `pip check` fails one documented PyMilvus dependency-name exception.**
  The upstream `orjson` distribution is replaced with the tested official meteorjson
  compatibility package. The explicit runtime verifier rejects other metadata errors;
  this is not presented as a clean `pip check`. See [ADR0009](docs/adr/0009-temporary-json-security-compatibility.md).
- The recorded strict dependency scan covered 91 packages with zero known advisories
  and zero skips at that scan. It is not a perpetual vulnerability guarantee.
- Release Flash validation consists of three synthetic live smoke cases. Historical
  quality and live-injection evaluations used the earlier model; they do not establish
  exhaustive Flash quality or safety. See [ADR0010](docs/adr/0010-explicit-deployment-deepseek-model.md).
- Docker Desktop ARM64 measurements used shared two-core affinity: warm idle mean
  **3.49 GiB**, sampled retrieval/rerank peak **4.49 GiB**, with worker memory pressure
  and about **178 MiB** readable swap. Cloud 2 OCPU / 12 GB is a conditional forecast,
  not measured cloud or swap-free capacity. [Resource evidence](docs/results/phase8/live/report.md).
- Evaluation uses a synthetic corpus, one human rater and one secondary judge. Small
  multi-turn samples, unaccented-Vietnamese retrieval, incomplete evidence coverage
  and the disclosed historical provenance limitations constrain generalization.

## License

EKA source is available under the [MIT License](LICENSE). Dependencies, model weights
and service images retain their own licenses; see [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md).
