---
fixture_id: ENG-INC-004
title: "Incident Response and On-Call Playbook"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2025-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-INC-004: Incident Response and On-Call Playbook (Version 1)

**Document Code:** ENG-INC-004  
**Version:** 1.0 (Effective `2025-01-01`)  
**Owner:** Site Reliability Engineering & Platform Operations (EKA Tech)  
**Scope:** All production infrastructure, core backend services, data pipelines, and security-impacting availability disruptions across EKA Tech.  
**Related Policies:** ENG-DEP-002 (Production Deployment and Release Runbook), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook), ENG-DR-001 (Disaster Recovery, RPO/RTO Targets and Failover Drill Guide).

## 1. Purpose and Operational Objectives

This playbook defines how EKA Tech engineering teams detect, classify, acknowledge, mitigate, and learn from production service incidents. Consistent incident command prevents duplicated debugging effort, protects enterprise customer trust during degraded states, and establishes sustainable on-call expectations for engineering staff.

An incident is defined as any unplanned interruption, latency degradation, data integrity anomaly, or authorization boundary malfunction affecting production users or internal critical ingestion pipelines.

## 2. Severity Classification Matrix (Version 1)

Every declared incident must be assigned a severity level (`SEV-1` through `SEV-4`) upon creation. When impact is initially unclear, responders must err toward the higher severity and downgrade once blast radius is confirmed.

| Severity | Customer & System Impact | Acknowledgment SLA | Status Update Cadence | Postmortem Requirement |
| :--- | :--- | :--- | :--- | :--- |
| **SEV-1** | Complete production outage, multi-tenant data exposure, or >25% query failure rate | **15 minutes** | Every 60 minutes | Mandatory within **5 business days** |
| **SEV-2** | Major feature degradation (e.g., ingestion halted, elevated 5xx between 2%–25%) | **30 minutes** | Every 2 hours | Mandatory within **5 business days** |
| **SEV-3** | Minor localized bug or single non-critical worker retry loop with workaround | **4 business hours** | Daily in Slack | Optional (recommended if recurring) |
| **SEV-4** | Cosmetic UI defect or internal tooling glitch with zero customer impact | **Next business day** | Ticket updates only | Not required |

### 2.1 Escalation Thresholds

If the primary on-call engineer does not acknowledge a `SEV-1` PagerDuty alert within **15 minutes** (`INC-ACK-101`), PagerDuty automatically escalates the page to the secondary on-call engineer. If unacknowledged for an additional 10 minutes (`INC-ACK-102`), the page escalates directly to the Engineering Manager on duty.

## 3. Incident Command Roles and Responsibilities

For `SEV-1` and `SEV-2` incidents, structured role separation ensures technical responders can focus on mitigation without juggling executive status requests.

### 3.1 Incident Commander (IC)

The Incident Commander owns overall coordination, declares severity changes, authorizes emergency production rollbacks or hotfixes under `ENG-DEP-002`, and decides when to engage additional subject-matter experts. The primary on-call engineer acts as default IC until relieved by a senior SRE or Engineering Manager.

### 3.2 Operations Lead (Ops Lead)

The Operations Lead executes technical diagnosis, log inspection, database query termination, container restarts, or rollback commands. For straightforward incidents, the IC and Ops Lead may be the same engineer; during complex `SEV-1` outages lasting longer than 30 minutes, the IC must delegate hands-on terminal work to a dedicated Ops Lead.

### 3.3 Communications Lead (Comms Lead)

For `SEV-1` events, a Comms Lead (typically Customer Support Lead or Product Manager on rotation) drafts external status page updates (`status.eka.tech`) and posts internal stakeholder summaries in `#incidents-announce` every 60 minutes until resolution.

## 4. Incident Lifecycle and Response Procedure

### 4.1 Detection and Declaration

Incidents originate either from automated Prometheus/Alertmanager pages routed to PagerDuty or manual reports submitted via the Slack workflow command:

```bash
/incident declare \
  --severity SEV-1 \
  --service rag-api \
  --summary "Production query endpoint returning HTTP 503 across ap-southeast-1"
```

Executing `/incident declare` automatically provisions a dedicated Slack channel (`#inc-YYYYMMDD-<id>`), creates a linked Jira Incident issue, starts the war-room video bridge, and logs the official detection timestamp (`T0`).

### 4.2 Triage and Mitigation First

Responders must prioritize **service restoration over root-cause perfection**:

1. **Correlate Recent Changes:** Run `eka-deploy history --env production --last 12h` to check whether a recent deployment or config update coincides with `T0`.
2. **Preserve Forensic Evidence:** Before restarting wedged containers, capture heap/thread profiles and export the last 15 minutes of error logs using `eka-obs dump --service <name> --window 15m`.
3. **Apply Safe Mitigation:** Prefer rolling back to the last known good revision (`ENG-DEP-002`), toggling a kill-switch feature flag, or scaling worker replicas before attempting live hot-patching.
4. **Verify Recovery:** Declare the incident `Mitigated` only after error rates and latency return within nominal thresholds for at least 15 consecutive minutes.

### 4.3 Resolution and Handover

If an incident spans an on-call shift boundary, the outgoing IC posts a structured handover summary in the incident channel covering current customer impact, ruled-out hypotheses, active mitigations, and pending follow-ups. The incoming IC explicitly types `ACK HANDOVER` before the outgoing engineer disconnects.

## 5. On-Call Rotation Structure (Version 1)

Production reliability relies on a predictable, equitable **1-week on-call rotation** across eligible backend and platform engineers.

### 5.1 Rotation Mechanics and Shift Boundaries

- **Shift Duration:** Each primary and secondary rotation lasts **1 week (7 consecutive calendar days)**, starting every **Monday at 09:00 ICT** and concluding the following Monday at `09:00 ICT`.
- **Eligibility:** Engineers join the rotation after completing 90 days of onboarding, shadowing one full 1-week primary shift, and passing the staging chaos-drill checklist.
- **Swap Policy:** Engineers may swap individual days or full weeks in PagerDuty with at least 24 hours notice, provided the replacement engineer belongs to the same service domain.
- **Shadow Coverage:** New hires pair with a senior primary responder during business hours without carrying solo after-hours paging responsibility.

### 5.2 On-Call Compensation and Recovery (Version 1)

Under Version 1 (`2025-01-01`), engineers serving a primary 1-week rotation receive standard overtime pay calculated solely on logged active incident intervention hours outside `09:00–18:00 ICT`, submitted via the monthly HR timesheet portal. No flat weekly standby stipend or automatic compensatory day off policy exists in Version 1; rest periods after late-night pages are arranged informally with the engineer's direct manager.

## 6. Postmortem Process (`5 Business Days` SLA)

Every `SEV-1` and `SEV-2` incident requires a written postmortem document stored in the internal Engineering Wiki under `Postmortems/2025/` and linked to the parent Jira Incident ticket.

### 6.1 Delivery Timeline and Review

The Incident Commander is responsible for drafting and publishing the completed postmortem within **5 business days** of incident resolution (`INC-PM-105`). Postmortems are reviewed during the weekly Thursday `Reliability Review` meeting attended by Engineering Managers and SRE leads.

### 6.2 Mandatory Postmortem Sections

Each postmortem must include:

1. **Executive Summary:** Plain-language description of what broke, duration of impact, and percentage of affected requests or tenants.
2. **Timeline (UTC and ICT):** Minute-by-minute record from trigger event (`T-trigger`), detection (`T0`), acknowledgment, mitigation, to full recovery.
3. **Root Cause & Contributing Factors:** Technical explanation using 5-Whys analysis covering code, infrastructure, alerting gaps, and process dependencies.
4. **Action Items:** Concrete Jira engineering tasks tagged `postmortem-action`, each assigned a single owner and target due date (P0 items due within 14 days; P1 items due within 30 days).

## 7. Incident Alerting Codes and Metrics Tracking

| Operational Code | Meaning | Escalation / Remediation |
| :--- | :--- | :--- |
| `INC-ACK-101` | SEV-1 page unacknowledged past `15 minutes` | Auto-escalate to secondary on-call in PagerDuty |
| `INC-ACK-102` | SEV-1 page unacknowledged past `25 minutes` | Auto-escalate to Engineering Manager on duty |
| `INC-COM-103` | Missed 60-minute SEV-1 stakeholder update | Bot reminder fired in `#inc-*` and `#incidents-announce` |
| `INC-PM-105` | Postmortem overdue past `5 business days` | Flagged in weekly Engineering Leadership reliability report |
| `INC-ROT-109` | Unassigned primary gap in next 14-day PagerDuty schedule | Alert sent to SRE Lead 7 days prior to gap |

SRE publishes a monthly reliability scorecard tracking Mean Time to Acknowledge (MTTA), Mean Time to Mitigate (MTTM), alert noise ratio (false-positive pages per week), and on-time postmortem completion rate. Any alert rule firing more than 3 non-actionable after-hours pages in a 1-week rotation must be tuned or demoted to ticket-only severity before the next shift begins.
