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
| `INC-COMP-209` | Weekend SEV-1 mitigation logged | Auto-grant **1 comp day** in HRIS for eligible responders (§5.2); on-call stipends are processed separately by role and shift coverage (§5.1) |
| `INC-NOISE-210` | >2 false-positive off-hours pages in one 7-day shift | Mandatory alert tuning ticket auto-filed before next Monday handover |

SRE reviews alert hygiene, MTTA (< 5 min for SEV-1), MTTM (< 30 min for SEV-1), and responder sleep-interruption rates monthly to ensure on-call remains sustainable as EKA Tech scales.
