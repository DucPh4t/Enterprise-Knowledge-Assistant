---
fixture_id: ENG-DEP-002
title: "Production Deployment and Release Runbook"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2025-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-DEP-002: Production Deployment and Release Runbook (Version 1)

**Document Code:** ENG-DEP-002  
**Version:** 1.0 (Effective `2025-01-01`)  
**Owner:** Platform Engineering & Release Operations (EKA Tech)  
**Scope:** All production backend services, ingestion workers, web applications, and database migrations deployed to `eks-eka-prd-ap-southeast-1`.  
**Related Policies:** ENG-DEP-001 (Staging Environment Deployment Runbook), ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard).

## 1. Purpose and Production Scope

This runbook establishes the standardized release governance, scheduled deployment windows, pre-flight approval checks, and manual rollback criteria for deploying software artifacts to the EKA Tech **production** environment. Unlike the continuous auto-deploy model used for staging under `ENG-DEP-001`, production releases require human verification, scheduled change windows, and dedicated release monitoring to protect enterprise tenant SLAs.

All production deployments must promote an immutable container image digest that has already passed automated smoke verification in staging. Rebuilding a fresh image directly for production from an untested branch is strictly prohibited and blocked by the production admission controller (`OPA-PRD-004`).

### 1.1 Covered Production Tiers

This policy applies uniformly to all customer-facing APIs (`rag-api`, `auth-gateway`, `admin-console`), asynchronous ingestion pipelines (`doc-parser`, `embed-worker`), and configuration overlays managed under `overlays/production/`. Infrastructure-level changes to VPC routing, IAM roles, or RDS cluster parameter groups follow the same release window and approval controls.

## 2. Scheduled Release Windows and Approval Controls

To maximize engineering overlap with customer support teams in Vietnam and Singapore while avoiding peak morning login traffic, standard production deployments are restricted to fixed bi-weekly release windows.

### 2.1 Standard Release Window (`Tue/Thu 14:00–16:00 ICT`)

Standard feature and maintenance releases may only be initiated on **Tuesday and Thursday between 14:00 and 16:00 ICT** (`07:00–09:00 UTC`). Deployment initiation after 15:45 ICT is disallowed unless the release captain explicitly confirms the rollout and verification steps will conclude before 16:00 ICT.

Deployments outside the Tuesday/Thursday window are permitted only for declared `SEV-1` or `SEV-2` emergency hotfixes authorized under `ENG-INC-004`.

### 2.2 Required Approvals

Every production release pull request against `main` (or the release tag promotion PR in `gitops-manifests`) requires **1 senior engineer approval** (`Staff`, `Principal`, or designated `Senior Engineer` within the owning engineering department). The approving senior engineer must not be the author of the release commits and must verify that:

1. Staging integration tests and synthetic smoke checks passed for the exact artifact SHA.
2. Release notes list every Jira ticket included in the build, along with any feature flag defaults.
3. Database schema changes, if present, are backward compatible with the currently running production version.

### 2.3 Production Deployment Parameters Matrix (Version 1)

| Control Dimension | Production Policy (`ENG-DEP-002` v1) | Enforcement Mechanism | Failure Code |
| :--- | :--- | :--- | :--- |
| Standard Release Window | Tuesday & Thursday, `14:00–16:00 ICT` | Release calendar & CI window check | `DEP-PRD-101` |
| Minimum Approvals | 1 senior engineer approval | GitHub CODEOWNERS + branch rule | `DEP-PRD-102` |
| Rollout Strategy | Standard Kubernetes RollingUpdate (`25%` surge) | ArgoCD manual sync | `DEP-PRD-104` |
| Health Observation Period | 30 minutes manual dashboard monitoring | Release captain checklist | `DEP-PRD-105` |
| Rollback Trigger Threshold | HTTP 5xx error rate > `2%` over 5 minutes | Prometheus alert `ProdHigh5xx` | `DEP-PRD-106` |
| Rollback SLA | Manual rollback executed within `30 minutes` | `eka-deploy rollback --env prod` | `DEP-PRD-107` |
| Emergency Hotfix Override | Allowed 24/7 with Incident Commander sign-off | `--emergency-ticket INC-*` flag | `DEP-PRD-108` |

## 3. Pre-Deployment Checklist

At least 30 minutes before the `14:00 ICT` release window opens, the assigned Release Captain must complete and check off the pre-deployment template in `#eng-prod-releases`:

1. **Staging Parity Check:** Confirm the candidate commit SHA has run cleanly in staging for at least 2 hours with zero unresolved `DEP-STG-*` alerts.
2. **Dependency Freeze:** Verify no concurrent PostgreSQL maintenance, Redis cluster failover, or third-party identity provider maintenance is scheduled during `14:00–16:00 ICT`.
3. **Backup Checkpoint:** Confirm the most recent nightly PostgreSQL PITR backup succeeded and WAL archiving lag is below 30 seconds.
4. **Rollback Target Verification:** Record the currently active production Git SHA and container digest in the release thread so the manual rollback command can be executed without lookup delay.
5. **On-Call Alignment:** Tag the current primary on-call engineer from `ENG-INC-004` in `#eng-prod-releases` so they are aware of incoming production changes.

## 4. Production Release Execution Procedure

Production synchronization is never fully automatic in Version 1. A human operator initiates each deployment stage via the `eka-deploy` CLI after the GitOps promotion PR receives its required senior engineer approval.

### 4.1 Step 1: Promote Artifact Digest

The Release Captain updates `overlays/production/<service>/kustomization.yaml` with the staging-verified image digest and triggers a pre-flight validation check:

```bash
eka-deploy plan \
  --env production \
  --service rag-api \
  --revision "$RELEASE_SHA" \
  --window-check strict
```

If invoked outside `Tue/Thu 14:00–16:00 ICT` without an authorized emergency incident ticket, the CLI terminates with error code `DEP-PRD-101`.

### 4.2 Step 2: Execute Pre-Deploy Database Migrations

For releases containing Alembic migrations, execute the production migration job manually prior to rolling application containers:

```bash
eka-deploy migrate \
  --env production \
  --service rag-api \
  --revision "$RELEASE_SHA" \
  --lock-timeout 5s \
  --statement-timeout 15s
```

The Release Captain monitors `pg_stat_activity` during execution to ensure no blocked queries accumulate on hot tables (`documents`, `document_chunks`, `audit_events`).

### 4.3 Step 3: Trigger Rolling Application Deployment

Once migrations complete cleanly, initiate the rolling update across the production replica set:

```bash
eka-deploy apply \
  --env production \
  --service rag-api \
  --revision "$RELEASE_SHA" \
  --strategy rolling
```

Kubernetes replaces pods in batches (up to 25% surge, 0 unavailable), verifying `/health/ready` on each new pod before draining connections from old pods with a 30-second `terminationGracePeriodSeconds` drain window.

### 4.4 Step 4: Post-Deploy Manual Observation

Following pod rollout completion, the Release Captain actively watches the `Production Service Overview` Grafana dashboard for **30 minutes**, inspecting:

- Aggregate HTTP `5xx` error percentage across all `/api/v1/*` routes.
- Median and p95 request latency by endpoint group.
- Container memory RSS growth and garbage collection pause spikes.
- Asynchronous worker queue depth in Redis/Celery.

## 5. Manual Rollback Criteria and Recovery Workflow

In Version 1 of this runbook, production rollbacks are **operator-initiated (manual)** based on Grafana telemetry and Prometheus alerting.

### 5.1 Mandatory Rollback Thresholds

The Release Captain must immediately initiate a manual rollback if any of the following conditions occur during or after deployment:

- **HTTP 5xx Error Spike:** Sustained HTTP `5xx` error rate exceeds **2%** of total production requests over a 5-minute evaluation window (`DEP-PRD-106`).
- **Critical Functional Regression:** Verified failure of user authentication, ACL enforcement, or citation rendering reported by QA smoke checks or customer support.
- **Unbounded Resource Exhaustion:** Application pods restart repeatedly due to `OOMKilled` (`exit code 137`) or database connection pool saturation exceeding 90% for more than 3 minutes.

### 5.2 Rollback Execution SLA (`30 Minutes`)

Once a rollback condition is observed, the Release Captain must execute the manual rollback and restore the prior healthy revision within **30 minutes**:

```bash
eka-deploy rollback \
  --env production \
  --service rag-api \
  --to-revision "$PREVIOUS_GOOD_SHA" \
  --reason "5xx error rate exceeded 2% threshold (DEP-PRD-106)"
```

Because Version 1 relies on manual rollback decisions and full rolling replacement, engineers must ensure every schema migration deployed in Step 2 remains backward-compatible with `$PREVIOUS_GOOD_SHA`. Destructive `DROP COLUMN` statements must never be bundled in the same release as application code changes.

### 5.3 Error Code Reference

| Error Code | Trigger Condition | Required Operator Response |
| :--- | :--- | :--- |
| `DEP-PRD-101` | Release attempted outside Tue/Thu `14:00–16:00 ICT` | Defer to next scheduled window or attach `--emergency-ticket` |
| `DEP-PRD-102` | Missing 1 senior engineer approval on release PR | Obtain sign-off from designated senior engineer in CODEOWNERS |
| `DEP-PRD-105` | Post-deploy health checks incomplete or unverified | Hold release sign-off; extend observation until telemetry stabilizes |
| `DEP-PRD-106` | Production HTTP 5xx error rate exceeded `2%` | Initiate manual rollback immediately; target completion within 30 minutes |
| `DEP-PRD-107` | Manual rollback exceeded 30-minute SLA | Escalate to Incident Commander under `ENG-INC-004` as SEV-2 or SEV-1 |
| `DEP-PRD-108` | Emergency hotfix flag used without valid incident ID | Verify active PagerDuty/Jira incident reference before retrying |

## 6. Emergency Hotfix Procedure

When an active `SEV-1` or `SEV-2` outage requires a production fix outside the Tuesday/Thursday `14:00–16:00 ICT` window, the Incident Commander may authorize an out-of-band hotfix. The hotfix branch is cut from the active production tag (`hotfix/<incident-id>`), requires 1 senior engineer approval, must still pass unit tests and container scanning, and is deployed with `--emergency-ticket <INC-ID>`. Within 24 hours after recovery, the hotfix commit must be cherry-picked back into `develop` to prevent regression on the next scheduled release.

## 7. Governance and Audit Trail

Every production deployment command writes an immutable JSON audit record (actor identity, Git SHA, approver handle, start/end timestamps, and final status) to the `eka-prod-audit` bucket with a 365-day retention lock. Engineering leadership reviews deployment failure rates and rollback durations monthly to guide future automation investments.
