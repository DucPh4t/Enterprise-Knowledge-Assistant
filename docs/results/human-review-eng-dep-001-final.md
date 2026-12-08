# Human Review Final Verification — `ENG-DEP-001_v1`

- **Item ID:** `ENG-DEP-001_v1` ([ENG-DEP-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DEP-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `4a1644308635d235c9c3dc74e4a33592a2ec4ad0cecf309115be3f70994ab83e`
- **Diff §5.2 (`DEP-STG-105`):**
  - Trước: `DEP-STG-105 | Smoke suite returned HTTP 5xx or latency > 1200ms`
  - Sau: `DEP-STG-105 | Smoke suite returned an unhandled HTTP 5xx or p95 latency >= 1200ms`

## Toàn văn cuối cùng

````markdown
---
fixture_id: ENG-DEP-001
title: "Staging Environment Deployment Runbook"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-DEP-001: Staging Environment Deployment Runbook

**Document Code:** ENG-DEP-001  
**Owner:** Platform Engineering & Release Operations (EKA Tech)  
**Scope:** All backend microservices, worker fleets, web frontends, and ML inference containers deployed to the shared `staging` cluster (`eks-eka-stg-ap-southeast-1`).  
**Related Policies:** ENG-DEP-002 (Production Deployment and Release Runbook), ENG-GIT-001 (Git Branching, Code Review and CI Standards), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard).

## 1. Purpose and Environment Boundaries

This runbook defines the mandatory operational procedures, approval controls, automated rollout gates, synthetic data lifecycle, and recovery steps for deploying software artifacts to the EKA Tech **staging** environment. Staging mirrors production container topology, network ingress policies, and PostgreSQL minor engine versions at 25% compute capacity so engineering teams can verify integration contracts, schema migrations, and retrieval quality before promoting release candidates to production under `ENG-DEP-002`.

The staging environment is strictly isolated from production customer data. No production database snapshot, production OAuth client secret, or real tenant PII may ever be restored or mirrored into staging. All tenant accounts, documents, and query traffic in staging are generated from the approved synthetic seed fixtures.

### 1.1 Staging vs. Development Sandboxes

Engineers must distinguish between ephemeral feature previews (`dev-pr-*` namespaces) and the shared `staging` environment:

- Feature previews spin up on demand when a pull request carries the `deploy-preview` label and tear down automatically 24 hours after PR closure.
- The shared `staging` environment represents the continuously integrated release candidate state of the `develop` branch and serves QA regression suites, cross-service contract verification, and product acceptance reviews.

## 2. Release Trigger and Approval Controls

Unlike production releases governed by `ENG-DEP-002`, staging deployments follow a continuous delivery model designed for rapid integration feedback while preserving baseline stability.

### 2.1 Branch Trigger and Merge Prerequisites

Deployments to staging are triggered automatically upon every merge commit to the `develop` branch. Direct pushes to `develop` are blocked by repository branch protection rules. Before a pull request may merge into `develop`, all of the following conditions must be satisfied:

1. **Peer Code Review:** At least **1 peer approval** from an active member of the owning engineering squad (excluding the PR author) is required. Service owner sign-off is not mandatory for staging merges unless the pull request modifies shared infrastructure Terraform modules under `infra/staging/`.
2. **CI Pipeline Green:** All required GitHub Actions checks (`lint`, `unit-test`, `typecheck`, `container-build`, and `migration-dry-run`) must complete with exit code `0`.
3. **Artifact Digest Immutability:** The CI builder publishes an OCI image tagged with the 40-character Git SHA (`registry.internal.eka.tech/core/<service>:<git-sha>`) and signs the manifest with Cosign keyless attestation. Mutable tags such as `latest` or `develop` are rejected by the staging Kubernetes admission webhook (`OPA-STG-012`).

### 2.2 Staging Deployment Parameters Matrix

| Control Dimension | Staging Policy (`ENG-DEP-001`) | Enforcement Mechanism | Failure Code |
| :--- | :--- | :--- | :--- |
| Trigger Branch | Auto-deploy on merge to `develop` | GitHub Actions + ArgoCD webhook | `DEP-STG-101` |
| Minimum Approvals | 1 peer approval (same squad) | GitHub branch protection | `DEP-STG-102` |
| Deployment Window | 24/7 continuous (no Friday freeze) | ArgoCD auto-sync enabled | N/A |
| Rollout Strategy | RollingUpdate (`maxSurge=1`, `maxUnavailable=0`) | Kubernetes Deployment spec | `DEP-STG-104` |
| Synthetic DB Reset Window | Daily at `02:00 UTC` (09:00 ICT) | CronJob `stg-db-seed-reset` | `DEP-STG-108` |
| Smoke Test Timeout | 180 seconds post-readiness | `eka-deploy --verify-smoke` | `DEP-STG-105` |
| Auto-Rollback Trigger | Readiness probe failure > 3 min, `CrashLoopBackOff` > 3 min, or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` |
| Log Retention (Staging) | 7 days hot storage in Loki | Cluster logging operator | N/A |

## 3. Automated Deployment Pipeline Walkthrough

When a pull request merges into `develop`, the `deploy-staging.yml` workflow executes five deterministic stages within a target total runtime of 8 minutes.

### 3.1 Stage 1: Immutable Build and SBOM Generation

The pipeline compiles the application image using BuildKit with remote registry layer caching and generates a CycloneDX Software Bill of Materials (SBOM). Static vulnerability scanning via Trivy runs in warning mode for `MEDIUM` findings and blocks staging promotion only on `CRITICAL` vulnerabilities with an available upstream fix (`DEP-STG-103`).

### 3.2 Stage 2: Pre-Deploy Schema Migration

If the diff includes files under `backend/migrations/versions/`, the pipeline launches a short-lived Kubernetes Job (`migration-<service>-<short-sha>`) prior to updating application pods. The migration job enforces `ENG-DB-001` lock safety parameters (`lock_timeout=5s`, `statement_timeout=15s`) against the staging PostgreSQL instance (`pg-stg-primary.internal.eka.tech:5432`). If the migration job exits non-zero, ArgoCD aborts the rollout (`DEP-STG-107`) and posts the tail of `stderr` to `#eng-staging-deploys`.

### 3.3 Stage 3: Kubernetes Rolling Sync

ArgoCD detects the updated image digest in the `gitops-manifests` repository under `overlays/staging/<service>/kustomization.yaml` and performs a rolling update with `maxSurge: 1` and `maxUnavailable: 0`. Each container must pass both `/health/live` and `/health/ready` HTTP probes returning status `200 OK` within 45 seconds of container start.

### 3.4 Stage 4: Automated Synthetic Smoke Suite

Immediately after all replicas report `Ready`, the pipeline runs the non-destructive staging smoke suite using the internal CLI:

```bash
eka-deploy verify \
  --env staging \
  --service rag-api \
  --revision "$GIT_SHA" \
  --smoke-suite core-endpoints \
  --timeout 180s \
  --output json
```

The smoke suite validates authentication token issuance against the staging IdP mock, executes 10 golden retrieval queries against the synthetic corpus, verifies hybrid vector+BM25 response latency stays strictly below `1200ms` p95 (`p95 < 1,200 ms` passes; `p95 >= 1,200 ms` fails) on staging hardware, and confirms zero unhandled `5xx` responses across the sample batch.

### 3.5 Stage 5: Deployment Telemetry and Notification

Upon smoke verification success, `eka-deploy` emits a deployment marker annotation to Grafana (`env=staging`, `service=<name>`, `sha=<short-sha>`) and posts a concise summary card to `#eng-staging-deploys` containing the commit range, migration revision, and smoke latency report.

## 4. Synthetic Test Database Reset Window and State Management

Because multiple squads execute integration tests, document ingestion workflows, and destructive ACL experiments in staging throughout the day, database state inevitably accumulates drift and orphaned test artifacts.

### 4.1 Daily Reset Schedule (`02:00 UTC`)

Every day at **02:00 UTC** (09:00 ICT), the `stg-db-seed-reset` Kubernetes CronJob executes an automated 12-minute maintenance window:

1. **Traffic Drain:** The staging API gateway switches to maintenance banner mode (`HTTP 503` with `Retry-After: 720` and header `X-EKA-Maintenance: stg-daily-reset`).
2. **Schema Rebuild and Seed Restore:** The job drops transient tenant schemas, runs `alembic upgrade head`, and loads the signed deterministic synthetic dataset snapshot (`synthetic_seed_v2026_q1.sql.zst`), including all 5 ACL group fixtures and synthetic vector indexes.
3. **Object Storage Synchronization:** MinIO bucket `eka-stg-documents` is synchronized with the canonical synthetic fixture blobs; any ad-hoc files uploaded during the previous 24 hours are purged.
4. **Post-Reset Health Verification:** The CronJob runs `eka-deploy verify --env staging --smoke-suite seed-integrity` to confirm document counts, chunk counts, and ACL boundaries match the seed checksum before lifting the maintenance banner.

### 4.2 Requesting a Temporary Reset Pause

If a QA engineer or squad requires staging data to persist across the `02:00 UTC` boundary for a multi-day soak test or external partner demo, they may pause the next scheduled reset once (maximum 24-hour deferral) by executing:

```bash
eka-deploy db-reset pause \
  --env staging \
  --reason "JIRA-EKA-4812 soak test" \
  --expires-hours 24
```

Back-to-back reset deferrals exceeding 48 hours require Platform Engineering approval because stale synthetic indexes degrade integration test reproducibility.

## 5. Manual Override, Debugging, and Rollback Procedures

Although staging deploys automatically on merge to `develop`, engineers frequently need to re-run a failed sync, pin a temporary hotfix build, or roll back a broken integration commit so other squads are not blocked.

### 5.1 Rollback Triggers and Execution

If a staging rollout fails smoke verification (`DEP-STG-105`), or independently experiences a readiness probe failure > 3 minutes or leaves pods in `CrashLoopBackOff` > 3 minutes (`DEP-STG-106`), ArgoCD automatically reverts the `overlays/staging/<service>` manifest to the previous healthy Git SHA. To trigger a manual rollback when a subtle functional regression escapes the smoke suite, run:

```bash
eka-deploy rollback \
  --env staging \
  --service rag-api \
  --to-last-good \
  --reason "Broken ACL filter on /api/v1/query"
```

After rolling back staging, the author of the offending commit must open a revert PR or forward-fix PR against `develop` within 2 business hours; otherwise, the next unrelated merge to `develop` will re-introduce the broken commit.

### 5.2 Common Staging Error Codes and Triage Actions

| Error Code | Root Cause | Immediate Triage Action |
| :--- | :--- | :--- |
| `DEP-STG-101` | Webhook delivery timeout between GitHub and ArgoCD | Run `eka-deploy sync --env staging --service <name> --force-refresh` |
| `DEP-STG-102` | PR merged via admin override without 1 peer approval | Audit event logged; trigger manual peer sign-off and document in `#eng-staging-deploys` |
| `DEP-STG-104` | Insufficient cluster CPU/RAM quota during rolling surge | Inspect `kubectl describe pod -n staging`; terminate stale `dev-pr-*` pods if needed |
| `DEP-STG-105` | Smoke suite returned an unhandled HTTP 5xx or p95 latency >= 1200ms | Inspect Grafana staging dashboard and Loki logs filtered by `revision=<sha>` |
| `DEP-STG-107` | Alembic migration failed lock or syntax constraint | Check migration job logs; ensure migration follows `ENG-DB-001` expand-contract rules |
| `DEP-STG-108` | Daily `02:00 UTC` synthetic DB reset failed checksum | Page Platform on-call in Slack (non-paging severity); re-run `stg-db-seed-reset` manually |

## 6. Security Hygiene and Access Controls in Staging

Engineers belonging to the `engineering` group receive read-only log access and controlled CLI deployment permissions in staging via short-lived OIDC tokens (`eka-auth login --role stg-deployer`, TTL 4 hours). Direct SSH access to staging worker nodes is disabled. Ephemeral `kubectl exec` sessions into staging application pods require a justification flag (`--reason`) and are streamed to the immutable audit sink for 90 days.

Secrets used by staging services (such as synthetic Stripe test keys, sandbox LLM API tokens, and internal staging database passwords) are fetched at pod startup via External Secrets Operator from the `stg/` path in HashiCorp Vault. Hardcoding even staging-only credentials in `.env` files committed to Git violates `ENG-SEC-001` and triggers automated pre-receive hook rejection.

## 7. Compliance and Revision History

This runbook is reviewed semi-annually by Platform Engineering. All squads deploying services to the shared staging cluster must conform to `ENG-DEP-001` starting `2026-01-01`. Requests to modify the `02:00 UTC` database reset schedule or staging smoke criteria must be submitted via an RFC pull request to the `platform-policies` repository.
````
