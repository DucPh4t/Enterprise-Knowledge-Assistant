---
fixture_id: ENG-DEP-002
title: "Production Deployment and Release Runbook"
language: en
group_slugs: ["engineering"]
version: 2
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-DEP-002: Production Deployment and Release Runbook (Version 2)

**Document Code:** ENG-DEP-002  
**Version:** 2.0 (Effective `2026-01-01` — supersedes Version 1.0 effective `2025-01-01`)  
**Owner:** Platform Engineering & Release Operations (EKA Tech)  
**Scope:** All production backend services, ingestion workers, web applications, and database migrations deployed to `eks-eka-prd-ap-southeast-1`.  
**Related Policies:** ENG-DEP-001 (Staging Environment Deployment Runbook), ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard), ENG-OBS-001 (Monitoring, Logging and Alerting Standard).

## 1. Purpose and Summary of Version 2 Changes

This runbook defines the authoritative governance, progressive canary rollout mechanics, dual-approval controls, automated rollback thresholds, and Friday freeze policy for deploying software to the EKA Tech **production** environment. Effective `2026-01-01`, Version 2 replaces the legacy Tuesday/Thursday batch-window and manual rollback workflow defined in Version 1.

Key operational upgrades introduced in Version 2:

- **Progressive Canary Delivery:** Replaces single-step rolling updates with automated traffic shifting across **10% -> 50% -> 100%** canary stages backed by Argo Rollouts and Envoy weighted routing.
- **Dual Approval Gate:** Increases production release sign-off from 1 senior engineer to **2 approvals, including the designated service owner**.
- **Automated Rollback Guardrails:** Replaces manual 30-minute rollback targets with automated rollback completed within **10 minutes** of a trigger in Section 4.1. Canary HTTP `5xx` must exceed **0.5%** in two consecutive 60-second windows with at least 200 requests each. Core synchronous endpoint p95 latency must exceed **800ms** in three consecutive 60-second windows. The canary-stage crash and OOM triggers apply independently.
- **Continuous Weekday Delivery with Friday Freeze:** Replaces fixed Tue/Thu windows with weekday releases subject to a mandatory **Friday deploy freeze after 15:00 ICT**.

## 2. Deployment Eligibility, Freeze Windows, and Approvals

Production releases may execute Monday through Friday during normal engineering hours, provided all pre-flight checks, canary metrics templates, and dual approvals are present.

### 2.1 Mandatory Friday Deploy Freeze (`After 15:00 ICT`)

To protect weekend reliability and prevent unmonitored regressions from entering off-hours on-call shifts, a strict **Friday deploy freeze takes effect at 15:00 ICT** (`08:00 UTC`) every Friday and remains active until Monday `09:00 ICT`. No standard production rollout may be initiated or promoted past a canary pause gate after Friday `15:00 ICT`. The `eka-deploy` CLI and Argo Rollouts admission controller enforce this block automatically (`DEP-PRD-201`).

The same freeze rule applies starting at `15:00 ICT` on the last business day before any official Vietnam public holiday. Only declared `SEV-1` emergency hotfixes approved by the Incident Commander and VP of Engineering may bypass the freeze using `--break-glass-incident`.

### 2.2 Dual Approval Requirement

Every production release promotion pull request requires **2 independent approvals**, and one of those two approvers MUST be the registered **service owner** listed in `catalog-info.yaml` for the target microservice. Self-approval is disabled. Reviewers must confirm:

1. The exact immutable OCI image digest passed staging synthetic smoke checks (`ENG-DEP-001`) with zero warnings.
2. Any database migrations follow the expand-contract zero-downtime rules in `ENG-DB-001`.
3. Canary Prometheus analysis queries (`AnalysisTemplate`) cover all newly introduced API routes.

### 2.3 Production Deployment Control Matrix (Version 2)

| Control Dimension | Production Policy (`ENG-DEP-002` v2) | Enforcement Mechanism | Failure Code |
| :--- | :--- | :--- | :--- |
| Deployment Schedule | Mon–Fri continuous; **Friday deploy freeze after 15:00 ICT** | ArgoCD sync window + CLI gate | `DEP-PRD-201` |
| Minimum Approvals | **2 approvals including the service owner** | GitHub CODEOWNERS + Policy Bot | `DEP-PRD-202` |
| Canary Traffic Stages | Progressive **10% -> 50% -> 100%** traffic split | Argo Rollouts + Envoy ingress | `DEP-PRD-203` |
| Canary Bake Duration | 10 min at 10%, 15 min at 50%, full promotion at 100% | `Rollout.spec.strategy.canary` | `DEP-PRD-204` |
| Error Rate Auto-Rollback | HTTP 5xx error rate **> 0.5%** (2 consecutive 1-min intervals with ≥200 canary requests each; see Section 4.1) | Prometheus `AnalysisRun` | `DEP-PRD-205` |
| Latency Auto-Rollback | Endpoint **p95 latency > 800ms** (3 consecutive 1-min intervals on core synchronous endpoints; see Section 4.1) | Prometheus `AnalysisRun` | `DEP-PRD-206` |
| Auto-Rollback Completion SLA | Automated abort & drain within **10 minutes** | Argo Rollouts abort controller | `DEP-PRD-207` |
| Emergency Freeze Override | SEV-1 only with Incident Commander + VP Eng approval | `--break-glass-incident` | `DEP-PRD-208` |

## 3. Progressive Canary Rollout Mechanics (`10% -> 50% -> 100%`)

Production services deploy via Argo Rollouts declarative canary specifications. Traffic splitting operates at Layer 7 via the Envoy ingress gateway using weighted virtual services so canary pods receive representative live tenant requests.

### 3.1 Stage Breakdown and Bake Gates

1. **Pre-Rollout Migration Hook:** If new migrations exist, the `PreSync` Kubernetes Job runs `alembic upgrade head` under `lock_timeout=5s` and `statement_timeout=15s` before any canary traffic shifts.
2. **Canary Step 1 — 10% Traffic (10-Minute Bake):** Argo Rollouts spawns canary pods matching 10% of baseline capacity and shifts `10%` of live ingress traffic to the new revision. Every 60 seconds, the automated `AnalysisRun` queries Prometheus comparing canary `5xx` rate, `p95` latency, and pod crash counters against strict absolute thresholds.
3. **Canary Step 2 — 50% Traffic (15-Minute Bake):** If all 10 analysis intervals at 10% pass cleanly, traffic shifts automatically to `50%` for a 15-minute soak window. During this stage, downstream PostgreSQL connection utilization, Redis cache hit ratio, and retrieval worker queue latency are also evaluated.
4. **Canary Step 3 — 100% Full Promotion:** Upon passing all 15 intervals at 50%, traffic shifts to `100%` on the new revision. Stable replica pods from the prior revision remain scaled down (not deleted) for 60 minutes to enable sub-minute manual rollback if a delayed business-logic bug surfaces.

### 3.2 Initiating a Production Canary Release

After the promotion PR collects 2 approvals including the service owner, the release engineer triggers the rollout using:

```bash
eka-deploy rollout start \
  --env production \
  --service rag-api \
  --revision "$RELEASE_SHA" \
  --strategy canary-10-50-100 \
  --verify-approvals strict
```

Operators monitor live canary progression via `eka-deploy rollout watch --env production --service rag-api`, which streams step transitions, Prometheus metric values, and remaining bake timers directly in the terminal and mirrors status cards to `#eng-prod-releases`.

## 4. Automated Rollback Thresholds and 10-Minute Recovery SLA

Version 2 removes human hesitation during degraded releases by coupling canary telemetry directly to automated traffic reversion.

### 4.1 Automatic Abort Triggers

Argo Rollouts immediately aborts an active canary and shifts `100%` of production traffic back to the prior stable revision if any of the following automated conditions trigger:

- **HTTP 5xx Error Budget Breach (`DEP-PRD-205`):** Canary HTTP `5xx` responses exceed **0.5%** of canary requests across 2 consecutive 60-second evaluation windows (minimum 200 requests per window to avoid low-volume noise).
- **p95 Latency Breach (`DEP-PRD-206`):** Canary HTTP **p95 latency exceeds 800ms** across 3 consecutive 60-second evaluation windows on core synchronous endpoints (`/api/v1/query`, `/api/v1/documents`, `/api/v1/auth/*`).
- **Container Crash / OOM Instability:** More than 2 canary pod restarts or any `OOMKilled` termination within a single canary stage.

### 4.2 Rollback Completion Guarantee (`Within 10 Minutes`)

From the instant a breach condition is detected by Prometheus, the automated rollback workflow—comprising Envoy route weight reset to `0%` canary / `100%` stable, active connection draining, canary replica scale-down, and post-revert health verification—must complete within **10 minutes** (typical execution time is 90 to 180 seconds). If automated rollback fails to converge within 10 minutes (`DEP-PRD-207`), PagerDuty immediately pages the primary on-call engineer at `SEV-2` severity under `ENG-INC-004`.

### 4.3 Manual Emergency Abort Command

Operators observing an uninstrumented functional anomaly (such as garbled citation formatting or missing UI components) may manually trigger the same automated rollback path at any point during or within 60 minutes after a rollout:

```bash
eka-deploy rollout abort \
  --env production \
  --service rag-api \
  --reason "Citation anchor rendering regression reported in QA"
```

## 5. Error Code and Triage Reference

| Error Code | Condition | Automated System Behavior | Follow-Up Engineering Action |
| :--- | :--- | :--- | :--- |
| `DEP-PRD-201` | Rollout triggered after Friday `15:00 ICT` | Command blocked prior to sync | Wait until Monday `09:00 ICT` or escalate SEV-1 break-glass |
| `DEP-PRD-202` | Fewer than 2 approvals or missing service owner | GitOps merge & CLI blocked | Request approval from listed `catalog-info.yaml` service owner |
| `DEP-PRD-204` | Missing Prometheus `AnalysisTemplate` metrics | Canary halts at 10% step | Verify service metrics scrape targets in `ENG-OBS-001` |
| `DEP-PRD-205` | Canary 5xx rate > `0.5%` in 2 consecutive 60-second windows with ≥200 requests each (Section 4.1) | Auto-rollback completes within 10 minutes of trigger detection | Inspect canary trace IDs in Tempo/Loki; fix before re-promoting |
| `DEP-PRD-206` | Canary p95 latency > `800ms` on core synchronous endpoints in 3 consecutive 60-second windows (Section 4.1) | Auto-rollback completes within 10 minutes of trigger detection | Profile slow DB queries or embedding batch stalls in staging |
| `DEP-PRD-207` | Automated rollback exceeded 10-minute SLA | PagerDuty SEV-2 page fired | Manually shift Envoy weight to `stable` and open incident channel |
| `DEP-PRD-208` | Break-glass override used without SEV-1 ID | Command rejected by admission hook | Attach verified SEV-1 incident ID and VP Eng approval token |

## 6. Post-Rollback Hygiene and Audit Compliance

Whenever an automated rollback triggers (`DEP-PRD-205` or `DEP-PRD-206`), the release pipeline automatically opens a high-priority follow-up ticket linked to the failed commit SHA and blocks re-deployment of the exact same container digest. Engineers must identify the root cause, add a regression test covering the failure mode, and promote a new SHA through staging before re-entering the production canary pipeline.

All rollout events, approval signatures, Prometheus analysis snapshots, and rollback timings are archived in the immutable `eka-prod-audit` ledger for 365 days to support SOC 2 Type II change-management audits.
