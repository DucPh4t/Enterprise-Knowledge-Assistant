# G7 · Toàn văn cuối cùng, Metadata & SHA-256 (Đã áp dụng G7.1–G7.4)

> `review_log.jsonl` vẫn 0 entries (chờ Human Review chính thức cuối cùng).

| ID | Effective Date | ACL | Words | content_sha256 |
|---|---|---|---:|---|
| `ENG-DEP-002_v2` | `2026-01-01` | `engineering` | 1584 | `031b906d4b9ba82b863e90ab13bdb5a425381731c5843d733afa229b23893436` |
| `ENG-INC-004_v2` | `2026-01-01` | `engineering` | 1627 | `548f9d178b597b4c1fc2c555e2b712d04c35f870e29d9667ade6a3b276d3a4a3` |
| `ENG-DR-001_v1` | `2026-01-01` | `engineering` | 1523 | `d821030675700650e4dd8aaac6d321267cf137343bbfc130de864c0fbb6f962f` |
| `MGT-BCP-001_v1` | `2026-01-01` | `management` | 1676 | `c47823045d7e2024c30bfeb8052d4d6b73ff7ddaad837dfb608bcf1fce916bbc` |

---

## ENG-DEP-002_v2

```markdown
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

```

---

## ENG-INC-004_v2

```markdown
---
fixture_id: ENG-INC-004
title: "Incident Response and On-Call Playbook"
language: en
group_slugs: ["engineering"]
version: 2
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-INC-004: Incident Response and On-Call Playbook (Version 2)

**Document Code:** ENG-INC-004  
**Version:** 2.0 (Effective `2026-01-01` — supersedes Version 1.0 effective `2025-01-01`)  
**Owner:** Site Reliability Engineering & Platform Operations (EKA Tech)  
**Scope:** All production infrastructure, core backend microservices, ingestion workers, AI inference gateways, and customer-facing web portals operated by EKA Tech.  
**Related Policies:** ENG-DEP-002 (Production Deployment and Release Runbook), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook), ENG-OBS-001 (Monitoring, Logging and Alerting Standard), ENG-DR-001 (Disaster Recovery, RPO/RTO Targets and Failover Drill Guide).

## 1. Purpose and Summary of Version 2 Revisions

This playbook governs production incident classification, rapid response SLAs, stakeholder communication cadences, blameless postmortem execution, and on-call compensation across EKA Tech engineering teams. Effective `2026-01-01`, Version 2 upgrades our operational commitments to align with enterprise SLA contracts signed in late 2025.

Key revisions from Version 1 (`2025-01-01`):

- **Faster SEV-1 Acknowledgment:** Tightens `SEV-1` PagerDuty acknowledgment SLA from 15 minutes down to **5 minutes** (`INC-ACK-201`).
- **Higher-Frequency Status Updates:** Requires stakeholder and status page updates every **30 minutes** during active `SEV-1` incidents (up from every 60 minutes).
- **Accelerated Blameless Postmortems:** Reduces postmortem turnaround from 5 business days to **48 hours** following incident resolution, explicitly enforcing a **blameless postmortem** methodology.
- **Formalized On-Call Stipend & Recovery:** Introduces a flat primary on-call standby stipend of **1,500,000 VND per week** (`1.5M VND/week`) plus **1 compensatory day off (comp day)** whenever a responder handles a **weekend SEV-1** incident.

## 2. Severity Matrix and Response SLAs (Version 2)

Every production anomaly impacting tenant availability, retrieval correctness, or access control isolation must be classified immediately upon declaration. A production SRE alert labeled P1 in communications is handled as SEV-1 when the production severity criteria below are met. Internal IT P1 uses the separate response SLA in `GEN-IT-001` v2.0.

| Severity | Customer & System Impact | Acknowledgment SLA | Status Update Cadence | Blameless Postmortem SLA |
| :--- | :--- | :--- | :--- | :--- |
| **SEV-1** | Full service outage, ACL/data boundary leak, or >10% API 5xx / p95 > 5s across tenants | **5 minutes** | Every **30 minutes** | Mandatory within **48 hours** |
| **SEV-2** | Partial feature loss, ingestion backlog > 2 hours, or single-region degradation | **15 minutes** | Every **60 minutes** | Mandatory within **72 hours** |
| **SEV-3** | Non-critical internal pipeline delay or isolated UI regression with documented workaround | **2 business hours** | Daily in Slack | Optional (mandatory if >2 repeats/quarter) |
| **SEV-4** | Minor visual defect or dev-tooling warning without customer visibility | **1 business day** | Jira comment only | Not required |

### 2.1 Rapid Escalation Ladder

PagerDuty enforces strict multi-tier escalation for `SEV-1` alerts:

1. **T+0 min:** Primary on-call engineer paged via mobile push, SMS, and automated voice call.
2. **T+5 min (`INC-ACK-201`):** If unacknowledged after **5 minutes**, PagerDuty simultaneously escalates to the secondary on-call engineer and posts a high-priority warning in `#eng-oncall-escalation`.
3. **T+10 min (`INC-ACK-202`):** If still unacknowledged, PagerDuty pages the Engineering Manager on duty and SRE Lead.
4. **T+15 min (`INC-ACK-203`):** Escalates to VP of Engineering for executive bridge activation.

## 3. Incident Command System (ICS) Roles

For every `SEV-1` and `SEV-2` declaration, the incident bot assigns three explicit roles inside the dedicated war-room channel (`#inc-YYYYMMDD-<id>`):

### 3.1 Incident Commander (IC)

The IC owns decision authority, time-boxes debugging hypotheses to 10-minute intervals, coordinates cross-squad specialists, and authorizes production emergency actions (such as canary aborts under `ENG-DEP-002` or regional failover under `ENG-DR-001`). The IC never runs ad-hoc diagnostic queries personally once a dedicated Operations Lead joins the bridge.

### 3.2 Operations Lead (Ops Lead)

The Ops Lead executes technical investigation, correlates recent deployment markers, inspects distributed traces in Grafana Tempo, and performs approved mitigations. All terminal mutations affecting production pods, feature flags, or database sessions must be announced in the incident channel immediately before execution (`[EXEC] ...`).

### 3.3 Communications Lead (Comms Lead)

For `SEV-1` incidents, the Comms Lead ensures internal stakeholders (`#incidents-announce`) and the public customer status portal (`status.eka.tech`) receive clear, non-speculative updates **every 30 minutes** (`INC-COM-204`). Even when no technical breakthrough has occurred since the last update, a `"Still investigating — next update in 30 minutes"` message is mandatory so customers and support teams never face radio silence.

## 4. Incident Response Workflow and Diagnostic Commands

### 4.1 Automated Incident Declaration and Telemetry Bundle

Any engineer or automated Alertmanager webhook triggers incident response via Slack or CLI:

```bash
eka-inc declare \
  --severity SEV-1 \
  --service rag-api \
  --title "Elevated 5xx and ACL filter timeout on /api/v1/query" \
  --page-comms-lead
```

Within 15 seconds, the automation opens `#inc-YYYYMMDD-<id>`, invites the primary/secondary responders, launches the Zoom/Meet war room, captures a 30-minute snapshot of recent `ENG-DEP-002` rollouts, and starts the automated 30-minute stakeholder update countdown timer.

### 4.2 Structured Mitigation Playbook

1. **Check Active Canaries First:** Run `eka-deploy rollout status --env production --all`. If any service deployed within the last 60 minutes exhibits elevated error rates, execute `eka-deploy rollout abort` immediately—do not debug forward while customers are impacted.
2. **Isolate Noisy Neighbors or Bad Traffic:** Check Envoy ingress dashboards for abusive tenant bursts or malformed batch uploads. Apply emergency per-tenant rate limits via `eka-api ratelimit set --tenant <id> --rpm 60 --ttl 30m`.
3. **Database & Dependency Health:** Inspect PostgreSQL lock waits (`pg_stat_activity` where `wait_event_type = 'Lock'`) and Redis memory eviction rates. Terminate runaway read queries exceeding `statement_timeout` safely using `pg_cancel_backend`.
4. **Security Escalation Crossover:** If logs reveal unauthorized cross-tenant data access, leaked credentials, or active exploitation, immediately invoke `ENG-SEC-001` (`eka-inc link-security --incident <id>`) and transfer legal/forensic coordination to AppSec.

### 4.3 Verification and Clean Closure

An incident moves from `Investigating` to `Monitoring` once customer-facing SLIs return within SLO thresholds (`5xx < 0.1%`, `p95 < 800ms`) for 15 consecutive minutes, and transitions to `Resolved` after 30 minutes of clean telemetry. The Comms Lead publishes the final resolution summary, and the bot opens the 48-hour blameless postmortem draft automatically.

## 5. On-Call Rotation, Stipend, and Compensatory Time Off

EKA Tech maintains a **1-week primary and secondary on-call rotation** running Monday `09:00 ICT` through the following Monday `09:00 ICT`. No engineer may be scheduled for primary rotation more than once every 4 weeks unless explicitly approved by their Engineering Manager during temporary staffing gaps.

### 5.1 On-Call Stipend (`1.5M VND/week`)

Every engineer completing a full 7-day **primary on-call shift** receives a flat standby stipend of **1,500,000 VND per week** (`1.5M VND/week`), paid automatically through monthly payroll without requiring separate overtime claim spreadsheets. Engineers serving on the **secondary (backup) rotation** receive `500,000 VND/week`. If a shift is split mid-week via PagerDuty override, the stipend prorates strictly by whole calendar days covered (`~214,286 VND/day` primary).

### 5.2 Compensatory Day Off for Weekend SEV-1

To prevent responder burnout, any primary or secondary on-call engineer who actively participates in mitigating a **weekend `SEV-1` incident** (occurring between Friday `18:00 ICT` and Monday `09:00 ICT`, or on an official Vietnam public holiday) is automatically entitled to **1 paid compensatory day off (comp day)** (`INC-COMP-209`).

- The comp day is credited automatically in the HR leave system once the Jira Incident ticket transitions to `Resolved` with verified weekend `SEV-1` timestamps.
- Responders should take their comp day within **14 calendar days** of the incident (typically the immediately following Monday or Tuesday) after coordinating handoff with their squad lead.
- Comp days granted for weekend `SEV-1` response do not deduct from the employee's statutory annual leave balance.

## 6. Blameless Postmortem Standard (`48 Hours` SLA)

Version 2 codifies a strictly **blameless postmortem** culture. Human mistakes during stressful outages are treated as symptoms of inadequate guardrails, missing automation, unclear runbooks, or noisy alerts—never as grounds for individual blame or disciplinary action.

### 6.1 48-Hour Delivery and Review Process

For every `SEV-1` incident, the Incident Commander must publish a complete **blameless postmortem within 48 hours** of incident resolution (`INC-PM-205`). For `SEV-2` incidents, the deadline is 72 hours. Drafts are created in the `Postmortems/2026/` repository via PR so peer engineers can comment inline on timeline accuracy and systemic fixes.

### 6.2 Mandatory Blameless Postmortem Template

1. **Impact Summary:** Exact start/end timestamps (ICT & UTC), duration, affected endpoints, percentage of error budget consumed (`ENG-OBS-001`), and customer tickets linked.
2. **Timeline & Detection Analysis:** Objective log of automated alerts, operator decisions, and tool outputs. Explicitly note how many minutes elapsed between trigger, alert firing, acknowledgment, and mitigation.
3. **Systemic Contributing Factors:** Technical root causes and missing guardrails (e.g., absent canary metric, unindexed query, undocumented fallback flag). Prohibits language attributing root cause to `"engineer forgot"` or `"human carelessness"`.
4. **Corrective and Preventive Actions (CAPA):** Prioritized Jira tickets (`P0` due in 7 days, `P1` due in 21 days) tracked in the Tuesday Engineering Reliability Review. A `SEV-1` postmortem is not marked closed until all `P0` actions have assigned owners and committed sprint dates.

## 7. Incident Policy Codes and Operational Health Targets

| Policy / Alert Code | Condition | Automated System / Management Action |
| :--- | :--- | :--- |
| `INC-ACK-201` | SEV-1 page unacknowledged past **5 minutes** | Escalate to secondary on-call + alert `#eng-oncall-escalation` |
| `INC-ACK-202` | SEV-1 page unacknowledged past **10 minutes** | Escalate to Engineering Manager + SRE Lead |
| `INC-COM-204` | SEV-1 status update overdue past **30 minutes** | Automated Slack ping to IC and Comms Lead every 5 min |
| `INC-PM-205` | SEV-1 blameless postmortem overdue past **48 hours** | Escalate to VP Engineering; block non-urgent feature releases for owning squad |
| `INC-COMP-209` | Weekend SEV-1 mitigation logged | Auto-grant **1 comp day** in HRIS and log `1.5M VND/week` payroll ledger |
| `INC-NOISE-210` | >2 false-positive off-hours pages in one 7-day shift | Mandatory alert tuning ticket auto-filed before next Monday handover |

SRE reviews alert hygiene, MTTA (< 5 min for SEV-1), MTTM (< 30 min for SEV-1), and responder sleep-interruption rates monthly to ensure on-call remains sustainable as EKA Tech scales.

```

---

## ENG-DR-001_v1

```markdown
---
fixture_id: ENG-DR-001
title: "Disaster Recovery, RPO/RTO Targets and Failover Drill Guide"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# ENG-DR-001: Disaster Recovery, RPO/RTO Targets and Failover Drill Guide

**Document Code:** ENG-DR-001  
**Owner:** Site Reliability Engineering & Cloud Infrastructure (EKA Tech)  
**Scope:** All production compute clusters, PostgreSQL databases, object storage buckets, Redis caches, and DNS/ingress routing operated across primary region `ap-southeast-1` (Singapore) and warm disaster recovery region `ap-northeast-1` (Tokyo).  
**Related Policies:** ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DB-001 (PostgreSQL Schema Migration, Locking and Backup Standard), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-OBS-001 (Monitoring, Logging and Alerting Standard).

## 1. Purpose and Disaster Classification

This guide establishes EKA Tech's Recovery Point Objective (RPO) and Recovery Time Objective (RTO) commitments by service criticality tier, documents the technical failover architecture between `ap-southeast-1` and `ap-northeast-1`, and specifies the mandatory quarterly game-day drill cadence required to prove recoverability under real operational pressure.

A **Disaster Event** is distinct from a localized single-AZ pod crash or single-service software bug. Disaster Recovery (DR) activation is reserved for catastrophic infrastructure loss—such as prolonged multi-AZ outage in `ap-southeast-1`, irreparable corruption of the primary PostgreSQL cluster, regional network blackhole, or regional cloud control-plane unavailability exceeding 20 minutes with no provider ETA.

## 2. Service Criticality Tiers and RPO/RTO Targets

Every production microservice and data store must register an explicit DR tier in `catalog-info.yaml`. `MGT-BCP-001` governs corporate crisis declaration, coordination, and business recovery, and its Crisis Tiers are assigned independently of the technical Service DR Tiers below (Crisis Tier-1 is not automatically equivalent to Service DR Tier-1). Because the two plans have separate scopes and start events (`T_disaster` for DR vs. formal crisis declaration for BCP), compute each plan's absolute deadline from its own start event rather than blindly taking `min(RTO_BCP, RTO_DR)`. Where both plans measure the same service or dataset and the same recovery outcome, satisfy all commitments simultaneously by meeting the earliest applicable deadline; BCP RTO targets never relax technical DR requirements. Recovery budgets are enforced strictly by tier:

| DR Service Tier | Representative EKA Tech Services | RPO Target (Max Data Loss) | RTO Target (Max Downtime) | Replication Topology | DR Verification Cadence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier-1 (Mission Critical)** | `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | **15 minutes** | **1 hour** (`60 minutes`) | Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR | **Quarterly game-day drill** (full failover) |
| **Tier-2 (Business Important)** | `doc-parser`, `embed-worker`, `admin-console`, asynchronous ingestion queues, usage billing aggregator | **4 hours** | **8 hours** | Pilot-light cluster + 4-hour snapshot replication + rebuildable stateless workers | **Quarterly game-day drill** (staged recovery) |
| **Tier-3 (Internal / Analytical)** | Internal BI warehouse sync, offline evaluation dashboards, staging synthetic generators | **24 hours** | **48 hours** | Cold backup restore from daily S3 encrypted archive | Semi-annual tabletop & restore check |

### 2.1 Interpreting RPO and RTO Measurements

For Tier-1 PostgreSQL, under 60 seconds is the normal WAL-shipping lag target. Lag above 3 minutes triggers the early warning `DR-LAG-101` for WAL or S3 CRR. The 15-minute RPO limits the recovery-point gap measured at failure.

- **Recovery Point Objective (RPO):** Measured as the elapsed time between the last durable committed transaction replicated safely into `ap-northeast-1` and the exact timestamp of the primary region failure (`T_disaster`). For **Tier-1 services**, asynchronous WAL shipping plus cross-region S3 replication must keep actual replication lag strictly under **15 minutes** (operational alert fires early at 3 minutes lag, code `DR-LAG-101`). For **Tier-2 services**, state checkpointing guarantees maximum loss of **4 hours**.
- **Recovery Time Objective (RTO):** Measured from the formal `DR-ACTIVATE` declaration timestamp until the promoted `ap-northeast-1` region passes synthetic multi-tenant health verification and serves live production traffic (`5xx < 0.5%`, `p95 < 800ms`). **Tier-1 RTO is 1 hour (60 minutes)**; **Tier-2 RTO is 8 hours**.

## 3. Regional Failover Architecture (`ap-southeast-1` -> `ap-northeast-1`)

### 3.1 Compute and Stateless Service Layer

The DR Kubernetes cluster (`eks-eka-dr-ap-northeast-1`) runs continuously in **warm standby** mode at 25% of baseline Tier-1 pod capacity with pre-pulled immutable OCI images synchronized automatically whenever `ENG-DEP-002` completes a production promotion. During failover, Cluster Autoscaler and Karpenter scale Tier-1 deployments from 25% to 100% capacity within 6 minutes.

### 3.2 Data Layer and Split-Brain Prevention

1. **PostgreSQL Warm Replica:** `pg-dr-standby.ap-northeast-1` continuously replays WAL segments from the primary cluster and falls back to cross-region S3 `pgBackRest` archives (`ENG-DB-001`) if direct streaming breaks.
2. **Object Storage (Documents & Artifacts):** Bucket `eka-prod-documents-ap-southeast-1` uses S3 Cross-Region Replication (CRR) with Replication Time Control (RTC) targeting `99.99%` object replication within **15 minutes** into `eka-prod-documents-ap-northeast-1`.
3. **Fencing Against Split-Brain (`DR-FENCE-502`):** Before promoting `pg-dr-standby` to read-write primary, the failover orchestrator executes mandatory fencing—revoking primary ingress DNS routes, applying an emergency VPC NACL deny rule on the primary database subnet (if reachable), and incrementing the global fencing epoch token in the neutral multi-region coordination store. Promoting the DR database without confirmed fencing is blocked (`DR-FENCE-502`) to prevent divergent writes if `ap-southeast-1` recovers mid-failover.

### 3.3 DNS Routing and TTL Hygiene

External endpoints (`api.eka.tech`, `app.eka.tech`) are fronted by Route 53 latency/health-checked records configured with a strict **60-second TTL**. Automated health checks probe `/health/ready` from three independent regions every 10 seconds, preventing stale client DNS caches from dragging out the 1-hour Tier-1 RTO window.

## 4. Step-by-Step Regional Failover Runbook

Activation of a full regional failover requires joint authorization from the **Incident Commander (`ENG-INC-004`)** and **VP of Engineering (or CTO)** logged in the active `SEV-1` war room.

### 4.1 Phase 1 — Declare DR and Fence Primary (T+0 to T+10 min)

```bash
eka-dr declare \
  --incident "$SEV1_INCIDENT_ID" \
  --from-region ap-southeast-1 \
  --to-region ap-northeast-1 \
  --tier tier-1 \
  --authorize-token "$EXEC_APPROVAL_TOKEN"
```

This command records `T_declare`, activates the `#inc-*` DR timeline tracker, fences primary region write ingress, and captures the exact last replicated LSN (`pg_last_wal_replay_lsn()`) to measure realized RPO.

### 4.2 Phase 2 — Promote Database and Scale Compute (T+10 to T+30 min)

```bash
eka-dr promote-db \
  --target-region ap-northeast-1 \
  --verify-fence \
  --max-rpo-minutes 15

eka-dr scale-compute \
  --target-region ap-northeast-1 \
  --tier tier-1 \
  --capacity-percent 100
```

Once `pg-dr-standby` opens for read-write traffic, `eka-dr` updates HashiCorp Vault dynamic database endpoints in `ap-northeast-1`, flushes stale Redis session prefixes, and scales `auth-gateway` and `rag-api` to 100% production replica counts.

### 4.3 Phase 3 — Synthetic Verification and DNS Cutover (T+30 to T+50 min)

Before shifting live customer traffic, the Operations Lead runs the full Tier-1 verification suite against the private DR ingress endpoint (`dr-verify.internal.eka.tech`), confirming authentication, ACL document isolation, hybrid search accuracy, and write persistence. Upon green verification, execute DNS traffic shift:

```bash
eka-dr cutover-dns \
  --target-region ap-northeast-1 \
  --weight 100 \
  --verify-ssl
```

Confirm live production traffic flows cleanly to `ap-northeast-1` before `T+60 min` (meeting the **1-hour Tier-1 RTO**).

### 4.4 Phase 4 — Tier-2 Recovery (`Within 8 Hours`)

After Tier-1 services stabilize for 30 minutes, Platform Engineering triggers staged recovery of **Tier-2** services (`doc-parser`, `embed-worker`, `admin-console`) from the most recent 4-hour checkpoint (`eka-dr scale-compute --tier tier-2`), replaying pending document ingestion jobs from the replicated dead-letter/pending manifest table within the **8-hour Tier-2 RTO**.

## 5. Quarterly Game-Day Failover Drills

Written DR plans decay rapidly as microservices, IAM policies, and database extensions evolve. Therefore, EKA Tech conducts mandatory **quarterly game-day drills** (scheduled on the second Thursday of Q1, Q2, Q3, and Q4, alternating between shadow-traffic failover and live-region evacuation).

### 5.1 Quarterly Drill Scope and Success Criteria

1. **Q1 & Q3 (Live Staging-Mirror / Shadow Production Game-Day):** Exercises complete automated scripts (`eka-dr declare`, database fencing, promotion, compute autoscaling, and synthetic traffic replay) using isolated production-scale datasets without customer downtime.
2. **Q2 & Q4 (Controlled Production Region Evacuation):** Shifts live production traffic from `ap-southeast-1` to `ap-northeast-1` for a 2-hour soak window during low-traffic hours (`Sunday 02:00–04:00 ICT`), followed by controlled failback once replication re-syncs.
3. **Pass Criteria:** Realized **Tier-1 RPO <= 15 minutes**, realized **Tier-1 RTO <= 60 minutes**, realized **Tier-2 RPO <= 4 hours**, realized **Tier-2 RTO <= 8 hours**, zero cross-tenant ACL regressions, and zero manual ad-hoc console edits outside Terraform/CLI scripts.

### 5.2 Failback Procedure

Never fail back immediately to a newly recovered primary region. After `ap-southeast-1` stability is confirmed by the cloud provider for at least 24 hours, SRE re-initializes `ap-southeast-1` PostgreSQL as a streaming replica of `ap-northeast-1` (`pg_basebackup` + WAL catchup), drains S3 reverse replication until zero delta remains, and executes a planned zero-data-loss switchover during a scheduled maintenance window.

## 6. DR Error Codes and Compliance Reporting

| Error Code | Condition | Required Engineering Action |
| :--- | :--- | :--- |
| `DR-LAG-101` | Tier-1 PostgreSQL WAL or S3 CRR lag > 3 min (approaching 15-min RPO) | Page SRE/DB On-Call (`SEV-2`); throttle batch backfills immediately |
| `DR-FENCE-502` | Attempted DB promotion without verified primary fencing | Halt promotion; manually verify primary VPC NACL and Route 53 detachment |
| `DR-FO-501` | Tier-1 failover script failed verification or exceeded 45-min warning mark | Engage Incident Commander and Cloud Infrastructure Lead for manual override |
| `DR-DRILL-601` | Quarterly game-day drill breached RPO/RTO target or missed quarter window | Mandatory blameless postmortem within 48 hours (`ENG-INC-004`) + repeat drill within 30 days |

Signed quarterly game-day drill reports—capturing exact measured RPO, RTO, command transcripts, and remediation tickets—are archived in `s3://eka-prod-audit/dr-drills/` for 3 years to satisfy enterprise customer due-diligence questionnaires and ISO 27001 business continuity audits.

```

---

## MGT-BCP-001_v1

```markdown
---
fixture_id: MGT-BCP-001
title: "Executive Business Continuity and Crisis Communication Plan"
language: en
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Executive Business Continuity and Crisis Communication Plan

**Document Control:** `MGT-BCP-001` | **Version:** 1.0 | **Effective Date:** January 1, 2026 | **Owner:** Chief Operating Officer & Chief Information Security Officer | **Audience:** Executive Management (`management`)

## 1. Purpose, Scope, and Resilience Mandate

This Executive Business Continuity and Crisis Communication Plan (`MGT-BCP-001`) establishes EKA Tech's formal command architecture, recovery service levels, external messaging controls, and readiness testing cadence for high-impact operational, cybersecurity, legal, or physical disruptions. Because enterprise clients rely on EKA Tech for mission-critical knowledge retrieval and compliance governance, leadership must execute coordinated response protocols rapidly and without improvised messaging.

The plan applies across all EKA Tech corporate offices, multi-region cloud production environments, executive leadership functions, and Tier-A sub-processors supporting core platform availability. Routine software defects and isolated customer support escalations remain governed by standard Site Reliability Engineering (SRE) runbooks unless upgraded to a formal corporate crisis under the severity criteria below.

### 1.1 Strategic Continuity Objectives

1. **Life Safety and Personnel Welfare First:** In any physical facility disruption, natural disaster, or civil emergency, confirming employee safety and activating remote work contingencies take precedence over commercial system restoration.
2. **Rapid Executive Mobilization:** EKA Tech guarantees formal crisis command center activation within 60 minutes of declaring any Severity-1 (SEV-1) or Tier-1 corporate crisis event.
3. **Single-Voice External Integrity:** All public communications, customer security advisories, media responses, and regulatory disclosures flow through a single verified approval chain to prevent contradictory statements or premature legal admissions.
4. **Continuous Readiness Verification:** Continuity capabilities are validated proactively through mandatory quarterly tabletop exercises rather than assumed from static binder documentation.

## 2. Crisis Classification and Recovery Service Objectives

EKA Tech classifies operational disruptions into three corporate crisis tiers based on customer blast radius, data confidentiality exposure, financial materiality, and regulatory reporting obligations. Only the Chief Executive Officer, Chief Operating Officer, Chief Technology Officer, or Chief Information Security Officer may formally declare or downgrade a Tier-1 or Tier-2 corporate crisis.

| Crisis Tier | Defining Trigger Conditions | Command Center Activation SLA | Target Recovery Time Objective (RTO) | Target Recovery Point Objective (RPO) | Executive Incident Commander |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Tier-1 (Critical / SEV-1) | Multi-tenant production outage > 30 min, confirmed unauthorized data disclosure, ACL bypass incident, ransomware, or catastrophic headquarters loss | Within 60 minutes of declaration | <= 4 hours (core retrieval & auth) | <= 15 minutes (transactional DB & ACL index) | Chief Operating Officer (CEO oversight) |
| Tier-2 (High / SEV-2) | Single-region degradation > 2 hours, critical third-party LLM/cloud provider outage, major payroll/ERP failure, or credible public reputational threat | Within 2 hours of declaration | <= 8 hours | <= 1 hour | VP Engineering or Functional VP |
| Tier-3 (Localized / SEV-3) | Isolated customer connector failure, non-production environment outage, or localized office utility disruption without customer SLA breach | Virtual triage within 4 hours | <= 24 hours | <= 4 hours | On-Call Engineering Lead / Operations Manager |

The table classifies corporate crises independently of Engineering's technical Service DR Tiers under `ENG-DR-001` (Crisis Tier-1 does not automatically imply Service DR Tier-1). Each plan has its own scope, start event, and accountability; compute each absolute deadline from its respective start event rather than simply taking `min(RTO_BCP, RTO_DR)`. Where both plans apply to the same service or dataset and measure the same recovery outcome, satisfy both commitments simultaneously by meeting the earlier deadline; corporate BCP targets never relax technical DR recovery limits.

### 2.1 Crisis Command Center Activation Protocol

Upon declaration of a Tier-1 crisis, the Executive Crisis Coordinator triggers the automated out-of-band alerting bridge (independent of EKA Tech's primary corporate identity and chat infrastructure in case primary credentials are compromised). The virtual and physical crisis command center must reach full operational activation within 60 minutes, staffed by the following core Executive Crisis Team (ECT) roles:

- **Executive Incident Commander (COO):** Chairs command calls, arbitrates cross-functional resource reallocations, approves recovery trade-offs, and maintains the live Executive Situation Log.
- **Technical Recovery Lead (CTO / VP Engineering):** Directs engineering war rooms, cloud failover execution, forensic snapshotting, and service restoration verification.
- **Security & Forensic Lead (CISO):** Leads containment, credential rotation, evidence preservation, root-cause scoping, and liaison with external incident response retainers.
- **Legal & Regulatory Lead (General Counsel):** Evaluates contractual SLA remedies, Data Processing Agreement breach clocks (including the 72-hour notification window), cyber-insurance notice requirements, and statutory filings.
- **Communications & Customer Trust Lead (VP Marketing / Customer Success):** Drafts internal updates, customer status bulletins, executive talking points, and press holding statements.

During active Tier-1 response, the ECT convenes synchronized 15-minute command briefings every two hours until containment is confirmed, transitioning to twice-daily executive checkpoints during full remediation and post-incident recovery.

## 3. Business Continuity and Technical Failover Architecture

To satisfy Tier-1 RTO and RPO commitments, EKA Tech maintains active-passive multi-availability-zone production clusters with encrypted cross-region point-in-time database replication. Critical authentication directories, customer Access Control Lists, document storage buckets, and vector/lexical index snapshots are backed up continuously to immutable, air-gapped object vaults protected by hardware-enforced retention locks.

### 3.1 Continuity of Core Corporate Functions

Beyond production SaaS infrastructure, EKA Tech preserves continuity for four non-engineering corporate functions during prolonged disruptions:

1. **Finance and Treasury Operations:** Dual-bank disbursement authority, offline encrypted payroll rosters, and pre-authorized emergency liquidity credit lines allow payroll and Tier-A cloud infrastructure invoices to clear uninterrupted for up to 30 calendar days.
2. **Customer Support and Enterprise Tamponade:** Follow-the-sun support routing shifts ticket queues automatically between domestic operations and APAC regional staff using an independent helpdesk identity fallback.
3. **Corporate Access and Endpoint Continuity:** Pre-provisioned hardware security keys and zero-trust VPN fallback profiles ensure the Executive Crisis Team can access forensic tools and out-of-band communication channels even if primary SSO experiences an outage.
4. **Key Personnel Succession:** Every ECT primary member designates a trained named deputy who participates in quarterly drills and holds pre-vetted administrative credentials held in break-glass vaults.

## 4. Crisis Communication Governance and Approval Controls

Unmanaged communication during a crisis frequently amplifies reputational, legal, and contractual damage far beyond the underlying technical incident. EKA Tech enforces strict channel discipline and mandatory executive sign-off across all stakeholder audiences.

### 4.1 External Press Statements and Mandatory Dual Approval

All external press statements, media interviews, social media advisories, public blog post-mortems, and formal regulatory breach disclosures strictly require joint CEO + Legal approval prior to release. No employee, executive, advisor, or external public relations agency is authorized to issue public commentary, confirm unverified root causes, speculate on financial liability, or respond off-the-record to journalists without documented written clearance from both the Chief Executive Officer and General Counsel.

Where an incident involves confirmed customer data impact, Legal coordinates individualized customer notices aligned with contractual DPA commitments while simultaneously preparing a synchronized holding statement approved by CEO + Legal in case details reach external press channels.

### 4.2 Stakeholder Communication Escalation Matrix

| Stakeholder Group | Primary Communication Owner | Approval Authority Required | Initial Notification Target | Update Cadence (Tier-1 Active) | Approved Delivery Channel |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Board of Directors | Chief Executive Officer | CEO (Legal review if security/regulatory) | Within 4 hours of Tier-1 declaration | Every 12 hours or major milestone | Encrypted executive email & Board portal |
| Affected Enterprise Customers | VP Customer Success & CISO | Legal + COO (CEO for Tier-1 breach) | Within 2 hours (outage) / per DPA clock (<= 72h for breach) | Every 2 hours (outage) / daily (remediation) | Authenticated Trust Status Page & named TAM notice |
| External Press & Public Media | Communications Lead | Joint CEO + Legal approval (mandatory) | Only upon approved release trigger | As authorized per milestone | Official EKA Tech Newsroom & designated spokesperson |
| Regulators & Data Protection Authorities | General Counsel (Legal) | Joint CEO + Legal approval | Within statutory deadline (typically <= 72 hours) | Per regulatory inquiry schedule | Official regulatory filing portal |
| All EKA Tech Employees | Chief Operating Officer & HR | COO + Legal | Within 2 hours of Tier-1 declaration | Every 8 hours during active crisis | Out-of-band internal broadcast & verified company Slack |

## 5. Readiness Testing, Quarterly Tabletop Exercises, and Audits

A continuity plan that is not regularly tested degrades rapidly as architecture, cloud topology, and personnel evolve. EKA Tech mandates structured **quarterly tabletop exercises** led jointly by the COO and CISO with mandatory attendance from all Executive Crisis Team primaries and designated deputies.

### 5.1 Annual Quarterly Tabletop Rotation Schedule

Each calendar year executes four distinct crisis scenarios so leadership validates both technical failover and executive communication discipline under realistic time pressure:

- **Q1 Exercise:** Multi-tenant cloud availability outage and regional failover simulation testing the 60-minute command center activation SLA and customer status page cadence.
- **Q2 Exercise:** Simulated cybersecurity intrusion and suspected cross-tenant ACL exposure testing forensic containment, 72-hour DPA notice drafting, and joint CEO + Legal press statement approval workflows.
- **Q3 Exercise:** Critical Tier-A third-party vendor / AI foundation model outage combined with APAC regional customer escalation.
- **Q4 Exercise:** Compounding corporate crisis combining executive impersonation/ransomware extortion and hostile media inquiry, validated alongside an annual external penetration test review.

Within ten business days following each quarterly tabletop exercise, the CISO and COO issue a formal After-Action Report (AAR) cataloging response time gaps, tool friction, updated contact trees, and binding remediation tickets tracked to closure in the Monthly Executive Risk Committee.

## 6. Post-Incident Review and Plan Maintenance

Following any real Tier-1 or Tier-2 crisis, the Executive Crisis Team conducts a blameless Post-Incident Review within five business days of service restoration. Root causes, timeline deviations, communication bottlenecks, and customer SLA credit obligations are documented and presented at the next Board Risk briefing.

This Business Continuity and Crisis Communication Plan is reviewed and re-ratified annually by the Executive Leadership Team, or immediately following any material acquisition, new regional cloud deployment, or executive team reorganization. Out-of-band contact rosters and break-glass credential audits are verified on the first business day of every quarter.

```
