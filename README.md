# Enterprise Knowledge Assistant

[![CI](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/workflows/ci.yml)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](backend/pyproject.toml)
[![FastAPI 0.165.2](https://img.shields.io/badge/FastAPI-0.165.2-009688?logo=fastapi&logoColor=white)](backend/uv.lock)
[![React 19.3.1](https://img.shields.io/badge/React-19.3.1-149ECA?logo=react&logoColor=white)](frontend/package-lock.json)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](infra/compose/deploy.compose.yaml)
[![MIT License](https://img.shields.io/github/license/DucPh4t/Enterprise-Knowledge-Assistant)](LICENSE)

**Bilingual enterprise RAG with hybrid retrieval, local reranking and verifiable sources.**
EKA answers Vietnamese and English questions about internal policies, limits access
at the document level, and retrieves active document versions. It combines a browser
workspace with ingestion, persistent conversations and reproducible evaluation on a
synthetic company corpus.

The system makes retrieval and answer quality inspectable: compare six retrieval
configurations, follow citations back to their sources, and distinguish grounded
answers from insufficient evidence. Authorization and version checks extend through
retrieval, conversation history and answer delivery. The **v1.0** release targets a
private local Docker Compose stack; production cloud capacity has not been established.

## Demo

[![Watch the EKA demo: upload a policy, ask a question and verify its source](docs/media/eka-demo.png)](docs/media/eka-demo.mp4)

**[Watch the 59-second demo](docs/media/eka-demo.mp4)** · [English captions](docs/media/eka-demo.en.srt) · [Media credits](docs/media/CREDITS.md)

Real local application footage with synthetic data: sign-in, document group ACLs,
English questions and answers, source/version inspection, and insufficient-evidence
abstention. Processing waits are shortened; the earlier capture and reading hold
are labelled in the video.

## Key features

| Area | Capabilities |
|---|---|
| Document management | Markdown/text, PDF and DOCX uploads; processing jobs, versions and private binary storage |
| Retrieval and generation | Dense + BM25 retrieval, RRF fusion, BGE reranking, bounded context and insufficient-evidence abstention |
| Authentication and access | Argon2id passwords, JWT/rotating refresh sessions, roles and document group ACLs |
| Conversations and citations | Persistent multi-turn history, source drill-down, reauthorized replay and application-level SSE delivery |
| Evaluation | Frozen DEV/TEST inputs, R0–R5 ablations, primary human rubric and calibrated secondary Ragas metrics |
| Deployment and observability | Private Compose services, shared model sidecar, leased jobs/reconciliation, metrics and verified backup/restore |

## Evaluation highlights

| Result | Scope |
|---|---|
| **92.05% Evidence Coverage@5** | Selected R3 configuration; mean over **110 positive** retrieval TEST questions |
| **94.55% Chunk Hit@5** | Same R3 / 110-positive population |
| **0.9083 / 1.0 human answer correctness** | Normalized ordinal rubric score on 60 R3 single-turn outputs; **not** a fully-correct-answer percentage |
| **150 frozen retrieval TEST questions** | 110 positives + 40 abstention diagnostics; TEST was not used for tuning |
| **120 single-turn + 90 multi-turn responses human-rated** | R0/R3, with per-metric eligibility reported below |
| **9/9 release CI checks passed** | Historical `v1.0` commit [`8c9a5f1`](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/commit/8c9a5f1cc2d532cffe961e6634eb8cbf5c408450): [core](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/49136640705), [security/native](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/49136640663), [full/packaged](https://github.com/DucPh4t/Enterprise-Knowledge-Assistant/actions/runs/49136640642) |

Historical generation experiments used **`deepseek-chat`**, not the release
`deepseek-flash` model. **All human and Ragas generation-quality paired 95% CIs
include zero**; mean differences do not establish a statistically conclusive
improvement. [Results and denominators](#evaluation--ablation-study) remain separate
from the release's three-case operational smoke.

## System architecture

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 15, "rankSpacing": 25, "padding": 8}}}%%
flowchart TB
    UI[React frontend] --> Web[Nginx proxy]
    subgraph Serving[Serving stack]
        Web --> API[FastAPI]
        API --> BGE[Shared BGE service]
        Worker[Ingestion worker] --> BGE
        Reconciler[Reconciler]
    end
    subgraph Private[Private infrastructure]
        PG[(PostgreSQL)]
        Redis[(Redis)]
        Milvus[(Milvus)]
        Files[Private documents]
    end
    API --> PG & Redis & Milvus
    Worker --> PG & Milvus & Files
    Reconciler --> PG
    API --> DeepSeek[External DeepSeek]
    Prometheus[Prometheus: optional] -. metrics .-> API
    Grafana[Grafana: optional] --> Prometheus
```

The diagram shows principal dependencies rather than every RPC/storage edge.
The API also serves private source files, and the reconciler inspects index/storage
state. Prometheus scrapes API, model service, worker and reconciler; Grafana queries
Prometheus when their optional profiles are enabled.

PostgreSQL is authoritative for identities, ACLs, document versions, jobs, active
index generations, messages and citation provenance. Milvus supplies vector/BM25
search; Redis supplies shared rate limits. Only loopback web ingress is
published by default. Databases, binaries, model service and metrics are private.
[Architecture details](docs/architecture.md) describe the service boundaries.

## Document ingestion pipeline

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 20, "rankSpacing": 22, "padding": 8}}}%%
flowchart TD
    Upload["Authenticated document upload"] --> Validate["Validation and private storage"]
    Validate --> Queue["Document version and PostgreSQL job queue"]
    Queue --> Worker["Worker: leased SKIP LOCKED job"]
    Worker --> Parse["Parse document and sanitize text"]
    Parse --> Chunk["Token-aware chunking with source locators"]
    Chunk --> Embed["Local BGE-M3 embeddings"]
    Embed --> Persist["Persist immutable chunks in PostgreSQL"]
    Persist --> Index["Write isolated Milvus index generation"]
    Index --> Fence["Verify lease and active-generation fencing"]
    Fence --> Ready["Activate generation/version; document READY"]
```

Lease checks fence intermediate writes as well as activation. An interrupted or
superseded generation is not published as the current document index; reconciliation
handles interrupted work. Upload acceptance and document readiness are distinct states.

## RAG query pipeline

The diagram follows the default **R3** path, including its two reranking passes.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 20, "rankSpacing": 22, "padding": 8}}}%%
flowchart TD
    Query["User query and authentication"] --> Scope["ACL, active-version and generation scope"]
    Scope --> History["Load authorized conversation history; build H0 query"]
    History --> Dense["Dense retrieval"] & BM25["BM25 retrieval"]
    Dense & BM25 --> Fusion["Reciprocal rank fusion"]
    Fusion --> Rank1["Authorize candidate text; BGE rerank 1"]
    Rank1 --> Hydrate["Reload authorized chunks; add reusable history sources"]
    Hydrate --> Rank2["ChatService BGE rerank 2"]
    Rank2 --> Enough{"Usable context?"}
    Enough -- No --> Abstain["Insufficient-evidence abstention"]
    Enough -- Yes --> Context["Select context; construct prompt with history"]
    Context --> Guard["Pre-generation authorization/version recheck"]
    Guard --> Generate["Generate complete structured LLM response"]
    Generate --> Validate["Validate citations and normalize answer or abstention"]
    Validate --> Save["Recheck access/version; persist answer and provenance"]
    Abstain --> Save
    Save --> Recheck["Authorization/version checkpoint before delivery batches"]
    Recheck --> SSE["Application-level answer/citation SSE events"]
```

**Streaming semantics:** the provider does not stream native LLM tokens to the
browser. SSE can send metadata/progress while work runs; the complete structured
answer is validated and persisted before answer `delta`/`citations` events are
emitted. Delivery checkpoints can stop output if access or source state changes.

The selected DEV configuration is dense/sparse top-k **30**, fusion **20**, RRF
constant **60**, context top-k **5**, FLAT/COSINE and lowercase/ASCII-folding analysis.
Double reranking is an existing implementation cost, not an optimized-away step.

## Technology stack

Versions below reflect the repository lockfiles and Compose/Docker definitions.

| Area | Components |
|---|---|
| API | Python 3.12; FastAPI 0.165.2; Pydantic 2.14.4 |
| Persistence | PostgreSQL 16; SQLAlchemy 2.1.10; Alembic 1.20.1; Redis 7.4 |
| Retrieval | Milvus 2.6.11 / PyMilvus 2.6.18; BM25 and RRF |
| Local models | BGE-M3; BGE reranker v2 m3; sentence-transformers 5.7.0; Transformers 5.27.0; Linux CPU PyTorch 2.15.0 |
| Frontend | React 19.3.1; TypeScript 5.9.3; Vite 7.3.8; TanStack Query; React Router |
| Operations | Docker Compose; Nginx 1.28.0; Prometheus 3.5.0; optional Grafana 12.3.0 |
| Evaluation and tests | Ragas 0.4.4 in an isolated environment; pytest, Ruff, mypy, Vitest and Playwright |

Release generation explicitly selects **DeepSeek Flash, thinking disabled**.
The sole secondary judge is `cx/gpt-6-luna` through 9Router; it is not a serving
stack dependency. Model revisions and historical generator settings are recorded
in the [evaluation report](docs/results/evaluation.md).

## Quick start

Prerequisites: Docker Engine/Desktop with Compose **2.24.4+**, Python **3.12** and
`make`. Builds install locked dependencies; runtime model downloads are disabled.

| Mode | Models / API | Isolation |
|---|---|---|
| **1. Application walkthrough** | Fake retrieval + fake generation; no weights/API key | `eka-demo-fake`, port 8080 |
| **2. Local retrieval** | Real cached BGE + fake generation; no external inference | `eka-demo-local`, port 8081 |
| **3. Live generation** | Real BGE + DeepSeek; separate authorization, credentials and budget | `eka-demo-live`, port 8082 |

**`make demo-up` forces external LLM/judge inference off.** Mode 3 requires a
separately authorized direct-Compose procedure; changing an env flag cannot enable
paid traffic through `demo-up`. Fake mode is explicit, never fallback.

```sh
git clone https://github.com/DucPh4t/Enterprise-Knowledge-Assistant.git
cd Enterprise-Knowledge-Assistant
```

Create `.local/demo-fake.env` using the short **[private environment preparation](docs/runbooks/demo.md#private-environment)**
step (`mode = 'fake'`); it generates private secrets and refuses to overwrite an
existing file. Then start mode 1 and create your admin account:

```sh
make demo-up DEPLOY_ARGS='--env-file .local/demo-fake.env --project eka-demo-fake --test-profile'
docker compose --project-name eka-demo-fake --env-file .local/demo-fake.env \
  -f infra/compose/deploy.compose.yaml -f infra/compose/deploy.test.compose.yaml \
  --profile tools run --rm bootstrap-admin
```

1. Open **http://localhost:8080** and log in with the email/password you entered
   at bootstrap. No default credentials are published.
2. In **Tài liệu**, upload [`GEN-HBK-001_v2.md`](data/synthetic/sources/general/GEN-HBK-001_v2.md),
   set a title, select **All users**, and wait for **Sẵn sàng** (READY).
3. Ask: **“Khung giờ lõi (Core Hours) hằng ngày là từ mấy giờ đến mấy giờ?”**
   Source §2.1 specifies **10:00–16:00**, including a flexible 60-minute lunch break
   within 11:30–13:30. Open a citation and its source to inspect the supporting text.
   This is the verified source fact; fake generation returns a deterministic context
   snippet and is not expected to reproduce a real-model answer.

```sh
curl --fail http://localhost:8080/api/v1/health/ready
make demo-down DEPLOY_ARGS='--env-file .local/demo-fake.env --project eka-demo-fake --test-profile'
```

Shutdown preserves volumes/accounts/documents. Reuse the same env and project when
restarting. **Do not reuse fake-embedding index/volumes for real BGE**: modes have
separate projects, collections, ports and subnets. Follow the
[local-model/cache instructions](docs/runbooks/demo.md#real-bge-retrieval) for mode 2
and the [live-generation boundary](docs/runbooks/demo.md#live-generation) for mode 3.

Measured real-stack reference points: warm idle mean **3.489 GiB**, sampled retrieval
peak **4.492 GiB**, prepared model-cache footprint **6.757 GiB**. These measurements
include worker memory pressure and swap; they are **not tested minimum requirements**.
Images, dependency downloads and volumes need additional disk. See the
[resource scope](docs/results/phase8/live/report.md) before sizing Docker or cloud.

## Evaluation & ablation study

The frozen synthetic corpus has **42 logical documents / 52 source versions** and
**723 evaluation chunks**. R0–R5 each evaluate **150 TEST queries**: quality means
use **110 positives**; the remaining **40 negatives** are abstention diagnostics,
not quality-zero observations. Configuration selection used DEV only.

| Retrieval mode | Evidence Coverage@5 | All Evidence@5 | Chunk Hit@5 | Chunk nDCG@5 |
|---|---:|---:|---:|---:|
| R0: dense | 0.8515 | 0.8182 | 0.8727 | 0.7416 |
| R1: BM25 | 0.8288 | 0.7727 | 0.8636 | 0.7345 |
| R2: hybrid | 0.7955 | 0.7545 | 0.8182 | 0.7184 |
| R3: hybrid + reranker | 0.9205 | 0.8818 | 0.9455 | 0.8327 |
| R4: dense + reranker | 0.8705 | 0.8364 | 0.8909 | 0.7938 |
| R5: BM25 + reranker | 0.8205 | 0.7818 | 0.8455 | 0.7534 |

R3–R0 Chunk nDCG@5 delta is **+0.0911 [95% CI +0.0333, +0.1566]**
(82 fact-family clusters, 1,000 resamples). These unadjusted retrieval comparisons
do not establish generation-quality improvement; R3–R4 coverage/hit CIs touch zero.

### Human evaluation — primary

Single-turn: 60 questions × R0/R3 = **120 reviewed outputs**. Multi-turn:
15 conversations × 3 turns × R0/R3 = **90 reviewed responses**. One human rater
used randomized mode-blind packets; C/F/S scores are normalized by dividing by 2,
while policy adherence is binary. Correctness is a rubric mean, not exact-match accuracy.

| Scope / mode | Reviewed | F/S numeric (N/A) | Correctness | Faithfulness | Citation support | Policy adherence |
|---|---:|---:|---:|---:|---:|---:|
| Single-turn R0 | 60 | 44 (16) | 0.8750 | 0.8295 | 0.8295 | 0.8833 |
| Single-turn R3 | 60 | 44 (16) | 0.9083 | 0.8636 | 0.8636 | 0.9167 |
| Multi-turn R0 | 45 | 36 (9) | 0.8889 | 0.8750 | 0.8750 | 0.9111 |
| Multi-turn R3 | 45 | 36 (9) | 0.9222 | 0.9167 | 0.9167 | 0.9333 |

Only correct abstentions receive F/S=N/A; wrong refusals remain failures. Strict
all-three-turn conversation success is **10/15 R0**, **11/15 R3**. Conditional quality
failure propagation is **1/2 R0**, **0/1 R3**: tiny transition populations, not a
causal or robust comparative result.

### Ragas evaluation — secondary

DEV-calibrated judge: **`cx/gpt-6-luna`**. Frozen single-turn outputs only;
360 planned observations, **284 valid / 76 N/A / 0 invalid**, no retries.

| Metric | R0 | R3 | Valid R0 / R3 | N/A R0 / R3 |
|---|---:|---:|---:|---:|
| Rubric correctness | 0.875000 | 0.908333 | 60 / 60 | 0 / 0 |
| Faithfulness | 0.972973 | 0.981136 | 37 / 39 | 23 / 21 |
| Context recall | 0.856061 | 0.875000 | 44 / 44 | 16 / 16 |

Native faithfulness excludes incorrect refusals included as human failures, so those
means have different eligibility sets. Context Precision remains **UNRELIABLE**
after failed DEV calibration; Answer Relevancy is diagnostic on DEV only.

### Uncertainty and timing scope

All human/Ragas generation-quality paired 95% CIs include zero. For example, human
single-turn correctness R3–R0 is **+0.033333 [−0.033898, +0.105263]**; Ragas
correctness is **+0.033333 [−0.032801, +0.098361]**. No statistically conclusive
generation-quality gain is claimed. Full metric CIs, eligibility, failures and
original execution provenance are retained in the [official report](docs/results/evaluation.md).

| Timing population | Measurement | Interpretation |
|---|---|---|
| Historical Chromium/SSE first visible answer | p50 19,599.8 ms / p95 25,395.8 ms; 30 measured queries | Historical shared-sidecar RAG, not native token streaming or release Flash latency |
| Secondary judge HTTP + body + guard | p50 3,166.8 ms / p95 7,705.7 ms; 360 requests | Separate judging workload; excludes the RAG pipeline |
| Release Flash live smoke | 3,079.11–8,775.87 ms; median 4,230.42 ms; N=3 | Three synthetic operational cases; no p95/CI or quality-benchmark claim |

## Project structure

```text
backend/
  app/               HTTP API, domain/services, ingestion/retrieval/generation, workers
  alembic/           PostgreSQL schema migrations
  tests/             Unit/integration regressions and browser fixture support
frontend/
  src/               React pages/components and typed auth/API/SSE client
  e2e/               Browser and packaged-deployment tests
evaluation/
  ragas/             Canonical secondary evaluator and source-integrity verification
  judge/             Isolated dependencies, fixtures and offline tests
data/                Synthetic sources, frozen benchmarks and human annotations
infra/               Compose, Nginx, Prometheus and optional Grafana provisioning
scripts/             Corpus preparation, deployment, backup and verification tools
docs/                Architecture, ADRs, runbooks, official reports and history bindings
.github/workflows/   Core, security/native-platform and full deployment CI
```

## Development, testing & CI

Development uses Python 3.12, `uv` and Node.js 24. Install locked test environments:

```sh
uv sync --directory backend --python 3.12 --group dev --group corpus --frozen
uv sync --project evaluation/judge --python 3.12 --group dev --frozen
npm --prefix frontend ci
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make lint
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test
npm --prefix frontend run build
make eval                         # Captured-result audit; no new scoring or API
```

`make setup-models` adds local model dependencies. For isolated infrastructure and
browser regressions, keep fixture ports free and run:

```sh
make infra-up
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test-integration
(cd frontend && npx playwright install chromium)
ALLOW_EXTERNAL_LLM=false ALLOW_EXTERNAL_JUDGE=false make test-e2e
```

CI separates core/unit/frontend, security/native amd64–arm64, and full integration/
packaged Compose checks, using synthetic fixtures and fake generation. Initial
installation/CI image pulls need network; inference is disabled. Benchmark runners
are explicit experiments, not routine startup/verification commands.
[Clean-checkout guidance](docs/runbooks/clean-checkout.md) documents the profiles.

## Security & known limitations

- **Access boundaries:** document ACLs and version/generation checks extend through
  retrieval, history, citations and delivery. Observed zero leaks and test coverage
  are scoped evidence, not a guarantee against all attacks. Nonlocal access requires
  TLS, secure cookies, exact origins and trusted proxies. Never commit credentials,
  private envs, real employee data or account tokens.
- **Dependency metadata:** generic `pip check` still FAILS one PyMilvus dependency-name
  exception. Official meteorjson compatibility replaces vulnerable upstream orjson;
  the explicit verifier rejects other metadata errors. See [ADR0009](docs/adr/0009-temporary-json-security-compatibility.md).
- **Model migration:** the Flash release smoke covers three synthetic cases, not a
  replacement for historical `deepseek-chat` quality/injection results or exhaustive
  new-model safety. See [ADR0010](docs/adr/0010-explicit-deployment-deepseek-model.md).
- **Evaluation limits:** synthetic corpus, one human rater and one secondary judge;
  generation CIs include zero. Incomplete evidence coverage and unaccented-Vietnamese
  retrieval remain documented failure cases.
- **Latency and memory:** double reranking adds work. Worker memory pressure and about
  178 MiB readable swap were observed on Docker Desktop ARM64/shared two-core affinity.
  Cloud 2 OCPU / 12 GB and swap-free capacity have not been measured; forecasts are
  conditional. No production throughput/SLA claim is made.
- **Historical provenance:** original generation used a dirty working tree; clean
  retrieval replay does not repair generation provenance. Canonical NUL normalization,
  immutable source archives and subsequent source migrations are explicitly traced,
  not rewritten as new measurements. [Evidence and limitations](docs/results/evaluation.md#failure-analysis-and-limitations).

## Documentation

| Guide | Purpose |
|---|---|
| [Architecture](docs/architecture.md) | Services and data boundaries |
| [Implementation specification](ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md) | Contracts and acceptance requirements |
| [Evaluation report](docs/results/evaluation.md) | Full results, denominators, CIs and failure analysis |
| [Security matrix](docs/results/sec01-sec78-matrix.md) | Requirement-to-evidence mappings and scope |
| [Deployment guide](docs/runbooks/deployment.md) | Private profiles, TLS and operational configuration |
| [Demo runbook](docs/runbooks/demo.md) | Mode-specific setup, cache reuse, login and source inspection |
| [Backup and restore](docs/runbooks/backup-restore.md) | Isolated recovery procedure |
| [Architecture decisions](docs/adr/0001-source-of-truth-and-storage.md) | Source-of-truth decision; subsequent numbered ADRs are in the same directory |
| [Historical evidence](docs/archive/README.md) | Immutable archive and source-migration lineage |
| [Release notes](CHANGELOG.md) | Release history and accepted limitations |

## License

[MIT](LICENSE) for EKA source. Models, dependencies and service images retain their
own licenses; see [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md).
