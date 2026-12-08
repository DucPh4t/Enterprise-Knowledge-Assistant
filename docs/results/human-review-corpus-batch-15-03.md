# Human Review Corpus — Batch 15-03 (15 tài liệu)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 26 accepted / 253 pending (tổng 279 items). Toàn bộ 15 tài liệu dưới đây đang ở trạng thái `pending`.

## Bảng Inventory Batch 15-03

| # | Item ID | Version | Effective Date | ACL | `content_sha256` | Trạng thái | Ghi chú |
|---:|---|---:|---|---|---|---|---|
| 1 | `ENG-INC-004_v2` | 2 | `2026-01-01` | `engineering` | `1840cd9137c109580b8a863b17d3fc53b3fa08cf17d7eb6575be278a24f4c883` | `pending` | REVISE mới sửa |
| 2 | `GEN-COM-001_v1` | 1 | `2026-01-01` | `all` | `1cf36444ddbfa59678fb926299b948dc42e870be1e279a8ee017e6b00a4e2e71` | `pending` | REVISE mới sửa |
| 3 | `GEN-ETH-001_v1` | 1 | `2026-01-01` | `all` | `301b06f17b76ae94afe1de4940dfc8ab3f6d57664b52a4f35eff43e0e25df538` | `pending` | REVISE mới sửa |
| 4 | `HR-LEAVE-007_v2` | 2 | `2026-01-01` | `all` | `6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6` | `pending` | REVISE mới sửa |
| 5 | `FIN-BUD-001_v1` | 1 | `2026-01-01` | `finance` | `f9ab6bbe1f84b417bdbf2127c0e4794ee34bf78470c3efbbe565f9c57d94c96a` | `pending` | REVISE mới sửa |
| 6 | `ENG-AI-001_v1` | 1 | `2026-01-01` | `engineering` | `693cf4fa46754f50a07c938c3c16d89d3274b23004b8bd27b7227385d87af93e` | `pending` | Chưa duyệt |
| 7 | `ENG-API-001_v1` | 1 | `2026-01-01` | `engineering` | `c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8` | `pending` | Chưa duyệt |
| 8 | `ENG-DB-001_v1` | 1 | `2026-01-01` | `engineering` | `ba0404c94d8f2d2f92bad1e09c72faf69cb6f5ab8aef2d9347b0df81a670210d` | `pending` | Chưa duyệt |
| 9 | `ENG-DEP-001_v1` | 1 | `2026-01-01` | `engineering` | `664f5855c8db4da05df152e60e86b30ed60e9517ee351e01f6b259fa2fff04e1` | `pending` | Chưa duyệt |
| 10 | `ENG-GIT-001_v1` | 1 | `2026-01-01` | `engineering` | `4ed3e51afd9190cda47939bd6727455dd97b5c76a9d7600f92203793a3985c22` | `pending` | Chưa duyệt |
| 11 | `ENG-OBS-001_v1` | 1 | `2026-01-01` | `engineering` | `9d1021490384f757cce5fb631849b535d434ae7a0403491702d3849d6c0315f1` | `pending` | Chưa duyệt |
| 12 | `ENG-SEC-001_v1` | 1 | `2026-01-01` | `engineering` | `23c26c0c8d46cdd7cb0a8ee00e1b42b90b2668ba9e75015cacb628db0b8b75f8` | `pending` | Chưa duyệt |
| 13 | `FIN-INV-001_v1` | 1 | `2026-01-01` | `finance` | `af739ac1f28b0b111d6c1c1e542b032a6099d64c2b57a074f94f40fe700c2b17` | `pending` | Chưa duyệt |
| 14 | `GEN-OFC-001_v1` | 1 | `2026-01-01` | `all` | `51bcaa441ba9cdc89a56a5980d03260bd19f2938b95e85dc3f636c6cfc0c70ff` | `pending` | Chưa duyệt |
| 15 | `MGT-KPI-001_v1` | 1 | `2026-01-01` | `management` | `f2b912d83049c3036fc5f48c2072d4eff4b7e93bbbcb58d8b9927f64f2bea2eb` | `pending` | Chưa duyệt |

---

## 1. `ENG-INC-004_v2`

- **Item ID:** `ENG-INC-004_v2` ([ENG-INC-004_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-INC-004_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `1840cd9137c109580b8a863b17d3fc53b3fa08cf17d7eb6575be278a24f4c883`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §7 `INC-COMP-209`: Sửa thành auto-grant 1 comp day cho eligible responder (§5.2); on-call stipend xử lý riêng theo role và shift coverage (§5.1). Lưu ý: `test-070:E-T070-3` giữ span cũ và sẽ được cập nhật ở batch benchmark.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất (`test-070:E-T070-3` sẽ đồng bộ ở batch benchmark).

### Toàn văn tài liệu

````markdown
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
````

---

## 2. `GEN-COM-001_v1`

- **Item ID:** `GEN-COM-001_v1` ([GEN-COM-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-COM-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: txt`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `1cf36444ddbfa59678fb926299b948dc42e870be1e279a8ee017e6b00a4e2e71`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §3.2 Review Closure and Escalation: Đóng review khi hết review window tương ứng (5 ngày làm việc cho standard, 2 ngày làm việc cho fast-track được duyệt) và chỉ đánh dấu APPROVED khi không còn blocking objection.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-COM-001
title: "Internal Communications, Meeting Etiquette and Knowledge Base Standards"
language: en
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Internal Communications, Meeting Etiquette and Knowledge Base Standards

Document ID: `GEN-COM-001` | Version: `1.0` | Effective Date: `2026-01-01` | Owner: Internal Operations & Engineering Enablement | Scope: All EKA Tech departments and personnel.

## 1. Purpose and Asynchronous-First Philosophy

### 1.1 Purpose of Communication Standards

In a Hybrid-First organization spanning multiple teams and flexible working hours (08:00–19:00), disciplined communication is essential to protect deep-focus work while keeping cross-functional initiatives aligned. This standard defines which tool to use for each type of communication, sets clear Slack response-time expectations, formalizes the Request for Comments (RFC) review process, establishes meeting hygiene and recording consent rules, and governs knowledge lifecycle management inside `EKA-Wiki`.

### 1.2 Core Communication Principles

1. **Default to Public and Asynchronous**: Whenever information is not confidential (such as HR, payroll, legal, or security-sensitive data), communicate in public team channels or written documents rather than closed direct messages so colleagues can search and learn without repeated interruptions.
2. **Write Clearly and Concisely**: Lead with the decision needed, context summary, and explicit deadline (BLUF — Bottom Line Up Front). Avoid sending bare greeting messages ("Hi", "Are you there?") without stating the question in the same message.
3. **Respect Focus Blocks**: Respect calendar "Focus Time" blocks and Slack "Do Not Disturb" statuses unless an active P1 production outage or time-critical security incident requires immediate intervention.

## 2. Channel Taxonomy and Slack Response SLAs

### 2.1 Official Channel Selection Guide

Choosing the right communication medium prevents critical decisions from getting buried in ephemeral chat history:

- **Slack (`ekatech.slack.com`)**: Intended for day-to-day operational coordination, quick clarifications, incident triage (`#inc-*`), and social connection. Slack is NOT a permanent system of record; any architectural decision or policy clarification reached in Slack must be summarized and linked in `EKA-Wiki` or Jira within 1 business day.
- **Corporate Email (`@ekatech.example.com`)**: Intended for external correspondence with customers, vendors, and auditors, formal company-wide policy announcements (`all-staff@ekatech.example.com`), legal notices, and binding approval trails.
- **Knowledge Base (`EKA-Wiki`)**: The single authoritative source of truth for standard operating procedures (SOPs), product specifications, architectural decision records (ADRs), onboarding guides, and post-mortems.
- **Issue Trackers (`Jira` / `Linear`)**: Authoritative systems for task execution, sprint commitments, bug triage, and release sign-offs.

### 2.2 Slack Response-Time Expectations (SLAs)

To eliminate always-on burnout while maintaining responsive collaboration, EKA Tech sets clear, reasonable response-time expectations during standard business hours (aligned with core hours 10:00–16:00 local time):

- **Direct Messages (DMs) and Operational Mentions (`#ops-*`, `#support-*`)**: Expected initial acknowledgment or substantive response within **4 business hours** during the recipient's working day. If a full answer requires investigation, acknowledge receipt with an emoji or brief note stating when the full answer will arrive.
- **Standard Public Channel Questions (`#eng-*`, `#prod-*`, `#help-*`)**: Expected response within **1 business day** (8 business hours).
- **Urgent Production or Security Incidents (`#it-emergency-p1`, `#inc-*`)**: Paged via PagerDuty/Opsgenie rather than relying solely on Slack; on-call responders follow the governing incident policy. A production SRE P1 is classified as production SEV-1 when it meets the `ENG-INC-004` v2.0 criteria, with acknowledgment within 5 minutes. Internal IT P1 has a separate 30-minute initial response SLA under `GEN-IT-001` v2.0.
- **After-Hours Boundary**: There is **zero expectation** to monitor or reply to Slack messages or emails outside **08:00–19:00 local time**, on weekends, or during approved paid time off (unless formally rostered on a paid On-Call shift). Employees working flexible schedules outside core hours are encouraged to use Slack's scheduled-send feature for non-urgent messages.
- **Channel Broadcast Discipline**: Use of `@channel` or `@here` in channels with more than 30 members is restricted to genuine time-sensitive announcements or active outages; never use `@here` for routine reminders or surveys.

### 2.3 Channel Naming Conventions

All public Slack channels must follow standardized prefixes for discoverability: `#team-*` for permanent department rooms, `#proj-*` for time-boxed initiatives (archived within 30 days of launch), `#help-*` for internal Q&A queues, `#inc-*` for active incident war rooms, and `#social-*` for optional community interests.

## 3. Request for Comments (RFC) and Decision Review Standards

### 3.1 When an RFC Is Required

Any proposal that introduces significant architectural changes, modifies shared APIs or data schemas, alters cross-team operational workflows, or updates company-wide policies requires a written **Request for Comments (RFC)** document published in the `EKA-Wiki` RFC library (`RFC-YYYY-NNN`) prior to implementation.

### 3.2 Standard 5-Business-Day RFC Review Timeline

To guarantee inclusive asynchronous feedback across flexible schedules without creating decision bottlenecks, EKA Tech mandates a structured RFC review cycle:

- **Standard RFC Review Window**: Once an author publishes a complete RFC draft and announces it in `#rfc-announcements` and relevant stakeholder channels, reviewers have exactly **5 business days** to read, leave inline comments, raise technical or compliance concerns, and register sign-off or objections.
- **Minor Revision or Fast-Track RFCs**: Low-risk, easily reversible changes affecting at most two teams may request a shortened review window of **2 business days**, provided the relevant Engineering Manager or Department Head explicitly endorses the fast-track label in the RFC header.
- **Review Closure and Escalation**: The RFC author must respond to every substantive comment within 1 business day of posting. At the end of the applicable review window (5 business days for standard RFCs, or 2 business days for approved fast-track RFCs), the designated Decision Owner (DRI — Directly Responsible Individual) marks the RFC status as `APPROVED` and records the decision date only if no unresolved blocking objections remain. If a blocking disagreement persists when the applicable review window closes, the author schedules a focused 30-minute synchronous resolution meeting with the dissenting reviewers and the relevant Vice President within 2 business days to make a final binding call.

### 3.3 Worked Example of an RFC Timeline

Suppose a Backend Staff Engineer publishes `RFC-2026-042` proposing a new vector-index partitioning schema on Monday at 11:00 AM and posts the review link in `#rfc-announcements` and `#team-search`. The standard 5-business-day review window runs through the following Monday at 11:00 AM (excluding public holidays). Security and Infrastructure engineers leave feedback on Tuesday and Wednesday; the author updates the draft and resolves all threads by Thursday afternoon. Because no blocking objections remain by Monday at 11:00 AM, the VP of Engineering marks `RFC-2026-042` as `APPROVED`, and implementation begins in the next sprint.

## 4. Meeting Etiquette and Mandatory Recording Consent

### 4.1 Pre-Meeting Hygiene and Duration Defaults

Meetings are the most expensive synchronous resource in the company. Organizers must observe the following standards for every internal meeting:

- **Written Agenda Requirement**: Every meeting scheduled for **30 minutes or longer** must include a clear written objective, bulleted agenda, and links to any pre-read materials in the calendar invite at least **24 hours before the meeting start time**. Invitees have the explicit right to decline any non-urgent meeting of 30 minutes or more that lacks an agenda 24 hours prior.
- **Speedy Meeting Defaults**: Configure default calendar durations to **25 minutes** (instead of 30) and **50 minutes** (instead of 60) so participants have a 5- to 10-minute transition buffer between consecutive calls.
- **Camera and Participation Norms**: For small collaborative sessions (under 10 attendees) and 1-on-1 check-ins, keeping cameras enabled is encouraged to build rapport, while respecting temporary camera-off needs for bandwidth constraints or personal privacy. For hybrid meetings with both office and remote participants, every in-room attendee should join via a room conference console or individual muted device so remote colleagues have equal audio clarity and visual presence.
- **Action Items and Notes**: Every decision-making meeting must designate a note-taker who posts concise decisions, action owners, and target due dates in the linked `EKA-Wiki` meeting notes page (and shares the link in the relevant Slack channel) within **24 hours** of adjournment.

### 4.2 Mandatory Recording Consent and Retention Rules

Recording meetings can benefit absent teammates and onboarding, but unannounced recording undermines psychological safety and raises privacy compliance risks:

1. **Explicit Consent Announcement**: Before activating video/audio recording or AI transcription bots (including built-in Google Meet / Zoom recording features), the host MUST announce the intent to record verbally AND confirm via visual banner or chat notice, giving participants an opportunity to object or ask for sensitive segments to be paused.
2. **Prohibited Recording Contexts**: Recording is strictly prohibited during 1-on-1 performance coaching sessions, HR disciplinary hearings, confidential legal consultations, and anonymous ethics interviews—unless explicitly authorized in writing by Legal & Compliance.
3. **90-Day Automatic Retention Limit**: All standard internal meeting recordings stored on company cloud drives are **automatically purged after 90 calendar days**. Recordings of lasting institutional value (such as quarterly All-Hands briefings, architecture deep dives, or formal training workshops) must be moved to the designated `EKA-Wiki` archive library with an assigned Content Owner tag and classification label before day 90.

## 5. Knowledge Base (`EKA-Wiki`) Authoring and Lifecycle Standards

### 5.1 Mandatory Document Metadata and Ownership

Every canonical policy, technical runbook, or architecture specification published in `EKA-Wiki` must include a standardized metadata header containing: Document ID, Content Owner (named role or team alias, never left unassigned), Classification Level (`PUBLIC`, `INTERNAL`, or `CONFIDENTIAL`), Last Verified Date, and Effective Version. Pages without an assigned owner are flagged automatically by the quarterly governance bot.

### 5.2 180-Day Verification Cycle and Deprecation Protocol

Stale documentation creates operational errors and pollutes enterprise search results (including our Enterprise Knowledge Assistant index):

- Every canonical page in `EKA-Wiki` must be reviewed and re-verified by its Content Owner at least once every **180 calendar days** (6 months).
- Pages overdue for verification by more than 30 days automatically display a prominent yellow `STALE — VERIFY WITH OWNER` banner and trigger a weekly Slack reminder to the owning team channel.
- When a policy or system architecture is superseded by a newer version, the Content Owner must **never silently delete** the historical record if audit retention applies; instead, move the superseded page into the `_Archive` namespace, prepend `[DEPRECATED — SUPERSEDED BY <New Doc ID>]` to the title, and insert a direct link to the active canonical version at the top of the page.
````

---

## 3. `GEN-ETH-001_v1`

- **Item ID:** `GEN-ETH-001_v1` ([GEN-ETH-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-ETH-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `301b06f17b76ae94afe1de4940dfc8ab3f6d57664b52a4f35eff43e0e25df538`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §2.2 Strictly Prohibited Items: Tách bạch cấm tuyệt đối (bribes, kickbacks, facilitation payments, cash/cash equivalents, personal loans, extravagant entertainment) với government officials (chỉ xem xét khi hợp pháp + explicit prior written clearance của General Counsel, không miễn trừ chống hối lộ).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-ETH-001
title: "Code of Business Conduct and Anti-Harassment Policy"
language: en
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Code of Business Conduct and Anti-Harassment Policy

Document ID: `GEN-ETH-001` | Version: `1.0` | Effective Date: `2026-01-01` | Owner: Legal, Risk & Compliance Department | Scope: All EKA Tech employees, officers, directors, contractors, and interns globally.

## 1. Purpose, Core Principles, and Applicability

### 1.1 Purpose and Ethical Commitment

EKA Tech is built on long-term trust with our enterprise customers, technology partners, regulators, and colleagues. This Code of Business Conduct and Anti-Harassment Policy establishes non-negotiable ethical standards governing commercial integrity, gifts and hospitality, conflict of interest disclosure, respectful workplace conduct, anti-bribery compliance, and confidential whistleblowing channels. Compliance with this Code is a mandatory condition of employment and engagement with EKA Tech.

### 1.2 Scope of Coverage

This policy applies universally to every full-time employee, probationary hire, part-time worker, intern, executive officer, and third-party contractor acting on behalf of EKA Tech across all office locations, remote work environments, digital collaboration channels (including Slack, email, and video conferences), business travel, and company-sponsored off-site events. All personnel must complete the annual ethics recertification course (`ETH-101`) within 30 calendar days of hire and every January thereafter.

Full-time hires also follow the earlier internal `ETH-101` onboarding milestone in `GEN-HBK-001`. They must meet both the onboarding deadline and the company-wide 30-calendar-day deadline. The separate `SEC-101` security and internal AI course follows the seven-business-day onboarding deadline in `HR-ONB-001` v2.0.

## 2. Business Gifts, Hospitality, and Anti-Bribery Standards

### 2.1 Zero Tolerance for Bribery and Facilitation Payments

EKA Tech strictly prohibits offering, promising, giving, soliciting, or accepting bribes, kickbacks, improper commissions, or facilitation payments to or from any commercial partner or public official, whether directly or through an intermediary. No business objective, sales quota, or local custom ever justifies violating anti-corruption laws, including applicable Vietnamese anti-corruption statutes, the U.S. Foreign Corrupt Practices Act (FCPA), and the UK Bribery Act.

### 2.2 Business Gifts and Hospitality Threshold ($50 USD)

Modest, customary courtesies exchanged in the ordinary course of business may strengthen professional relationships, provided they never create an obligation or appear to influence a commercial decision. EKA Tech enforces strict quantitative thresholds:

- **Standard Pre-Approval Threshold**: Employees may accept or offer nominal business gifts, promotional merchandise, or routine hospitality valued at **$50 USD or less** (or local currency equivalent) per recipient per calendar year without prior written approval, provided the exchange is transparent, infrequent, and unrelated to an active procurement tender or contract renewal.
- **Gifts Exceeding $50 USD**: Any gift or hospitality valued above **$50 USD** must be politely declined at the point of offer. If declining would cause severe cultural offense (such as an unsolicited gift presented during a formal executive visit), the employee must report the item in writing to Legal & Compliance via `ethics.ekatech.example.com` within **5 business days** of receipt. Legal & Compliance will determine whether the item must be returned, donated to an approved charity, or raffled across the company.
- **Strictly Prohibited Items (Regardless of Value)**: Bribes, kickbacks, facilitation payments, cash, and cash equivalents (including bank transfers, cryptocurrency, gift cards redeemable for cash, or prepaid debit cards) are strictly prohibited without exception; personal loans and extravagant entertainment are likewise prohibited. Gifts offered to or received from government officials may not be independently offered or accepted and may only be considered in lawful circumstances with explicit prior written clearance from the General Counsel (legal clearance never waives anti-bribery prohibitions).
- **Active Procurement Freeze**: During an active vendor selection, RFP evaluation, or contract pricing negotiation, the permissible gift and hospitality limit drops to **$0 USD** for all evaluation committee members and decision-makers until 30 calendar days after contract execution.

### 2.3 Worked Example of Gift Evaluation

Suppose a cloud infrastructure vendor sends a Senior Platform Engineer a luxury mechanical keyboard valued at $185 USD during the company's annual contract renewal cycle. Even outside a renewal period, $185 USD exceeds the $50 USD annual threshold and cannot be retained for personal use. Furthermore, because an active renewal negotiation is underway, the $0 USD procurement freeze applies. The engineer must decline the package and return it to the vendor, or—if already delivered to the office mailroom—submit a disclosure report to Legal & Compliance within 5 business days so the item can be returned with a formal notice explaining EKA Tech's ethics policy.

## 3. Conflicts of Interest and Mandatory Disclosure

### 3.1 Definition of Actual and Potential Conflicts

A conflict of interest arises whenever an employee's personal, financial, family, or external professional interests compete with—or could reasonably appear to impair—their duty to act objectively in the best interests of EKA Tech. Common conflict scenarios include:

- Holding a financial ownership stake exceeding 1% (or any management, advisory, or board role) in a current or prospective EKA Tech customer, competitor, or supplier.
- Participating in recruiting, supervising, promoting, or approving expenses for a close personal relation (spouse, domestic partner, parent, sibling, child, or household member).
- Engaging in outside employment, freelance software engineering, or paid consulting that utilizes company time, company laptops, proprietary code, or overlaps with EKA Tech's enterprise knowledge-management product domain.
- Directing company business toward a vendor owned or operated by a family member or close friend without competitive bidding and recusal.

### 3.2 Mandatory 10-Business-Day Written Disclosure Rule

Transparency protects both the individual and the company. Having a potential conflict is not automatically a policy violation; concealing one is a severe breach of trust.

- Every employee must submit a formal written **Conflict of Interest Disclosure Form (`COI-FORM`)** through the Legal & Compliance portal (`ethics.ekatech.example.com`) within **10 business days** of discovering an actual or potential conflict of interest, or **prior to entering** any affected vendor transaction, hiring decision, or outside advisory engagement—whichever comes first.
- Legal & Compliance and the employee's Department Head will review the disclosure within 10 business days and issue a documented mitigation plan, which may include recusal from specific vendor evaluations, reassignment of reporting lines, or written approval with guardrails for non-competing external activities (such as unpaid open-source maintenance or university guest lecturing).
- Newly hired personnel must disclose any pre-existing outside board seats, equity holdings in direct competitors, or relatives employed at EKA Tech within 10 business days of their start date.

## 4. Anti-Harassment, Discrimination, and Respectful Workplace

### 4.1 Zero-Tolerance Commitment

EKA Tech maintains a strict zero-tolerance policy against unlawful discrimination, bullying, and harassment of any kind. Every colleague has the right to a safe, inclusive, and dignified work environment free from conduct that demeans, intimidates, or creates a hostile atmosphere based on race, ethnicity, nationality, religion, gender, gender identity, sexual orientation, marital status, pregnancy, age, disability, socioeconomic background, or any other protected characteristic.

### 4.2 Prohibited Behaviors

Prohibited conduct encompasses verbal, physical, visual, and digital behaviors, whether occurring inside company offices, during remote meetings, in private Slack direct messages, or at off-site team retreats:

1. **Sexual Harassment**: Unwelcome sexual advances, requests for sexual favors, sexually explicit jokes or imagery, unwanted physical contact, or conditioning employment benefits, promotions, or project assignments on submission to such conduct (quid pro quo harassment).
2. **Verbal and Digital Harassment**: Slurs, derogatory stereotypes, persistent mocking, profanity directed at colleagues, public humiliation in code reviews or Slack channels, or circulating offensive memes and graphics.
3. **Abusive Supervision and Bullying**: Repeated threats, deliberate exclusion from essential work communications, sabotaging a colleague's deliverables, or abusing managerial authority to intimidate subordinates.

### 4.3 Bystander Responsibility and Managerial Duty

All managers and team leads carry an affirmative obligation to model respectful conduct and immediately escalate any witnessed or reported harassment to HR Business Partners or Legal & Compliance—even if the affected individual asks for the matter to be kept informal. Managers are strictly prohibited from conducting unauthorized private investigations into harassment allegations.

## 5. Confidential Reporting, Ethics Hotline, and Non-Retaliation

### 5.1 Reporting Channels and Anonymous Hotline (`EKA-ETHICS-247`)

Employees, contractors, and external stakeholders who witness or suspect a violation of this Code are encouraged to speak up immediately through any of the following protected channels:

- **24/7 Anonymous Ethics Hotline**: Call or submit an encrypted case via the independent third-party hotline code **`EKA-ETHICS-247`** (accessible globally in both Vietnamese and English via toll-free intake and web portal `ethics.ekatech.example.com`). Reporters may choose to remain completely anonymous and track investigation updates using a randomized 12-digit case PIN.
- **Direct Internal Escalation**: Contact the Chief Legal & Compliance Officer (`compliance@ekatech.example.com`), the Head of People Operations (`hr-ethics@ekatech.example.com`), or—if an allegation involves executive leadership—directly escalate to the Chair of the Audit Committee of the Board of Directors.

### 5.2 Investigation Standards and SLA

Every ethics report is handled with strict confidentiality on a strict need-to-know basis:

1. Legal & Compliance acknowledges receipt of every submitted report within **2 business days**.
2. An independent investigator (internal Legal/HR specialist or external counsel for senior-level allegations) reviews documentary evidence and conducts structured, unbiased interviews with the reporter, relevant witnesses, and the respondent.
3. Standard investigations conclude within **30 calendar days** from intake, with interim status notifications provided to the reporter every 14 calendar days if complex forensic review requires an extension.
4. Substantiated violations result in proportionate disciplinary action ranging from mandatory coaching and written warning to demotion, bonus forfeiture, contract termination, or immediate dismissal for cause, as well as referral to law enforcement where criminal acts occur.

### 5.3 Strict Non-Retaliation Guarantee

EKA Tech strictly prohibits any form of retaliation against anyone who reports a suspected ethics concern in good faith, refuses to participate in unethical conduct, or cooperates in an internal investigation. Retaliation—including unjustified negative performance reviews, exclusion from key projects, demotion, hostile reassignment, or social ostracism—constitutes an independent, terminable offense, even if the underlying good-faith allegation is ultimately unsubstantiated. Conversely, knowingly fabricating malicious false accusations is itself a violation of this Code subject to disciplinary action.
````

---

## 4. `HR-LEAVE-007_v2`

- **Item ID:** `HR-LEAVE-007_v2` ([HR-LEAVE-007_v2.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-LEAVE-007_v2.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `2`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `6ee5f1692d014f6cb1e44d197196dd178e3a16d73a7c473ff674891e0653eda6`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §5.1: Bổ sung phân hoạch đầy đủ bao gồm 1,5 ngày và 4,5 ngày (`0,5–1` ngày: báo trước >=1 ngày; `>1` đến `<5` ngày: >=3 ngày; `>=5` ngày: >=7 ngày + người dự phòng).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: HR-LEAVE-007
title: "Chính sách nghỉ phép năm và nghỉ ốm"
language: vi
group_slugs: ["all"]
version: 2
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# CHÍNH SÁCH NGHỈ PHÉP NĂM VÀ NGHỈ ỐM

**Mã tài liệu:** HR-LEAVE-007  
**Phiên bản:** 2.0 (Thay thế Phiên bản 1.0 ngày 01/01/2025)  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2026  
**Đối tượng áp dụng:** Toàn thể nhân viên EKA Tech  

---

## 1. Mục đích, phạm vi và tóm tắt thay đổi

### 1.1 Mục đích và phạm vi áp dụng

Chính sách **HR-LEAVE-007** (Phiên bản 2.0) quy định chi tiết về chế độ nghỉ phép năm hưởng nguyên lương, phép thâm niên, chuyển phép năm và nghỉ ốm tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Văn bản có hiệu lực từ ngày **01/01/2026** và thay thế hoàn toàn Phiên bản 1.0.

Chính sách áp dụng cho toàn thể nhân viên chính thức ký hợp đồng lao động xác định thời hạn hoặc không xác định thời hạn tại các văn phòng và đội ngũ làm việc từ xa của EKA Tech. Nhân viên thử việc được tích lũy phép theo tháng thực tế nhưng chỉ sử dụng sau khi ký hợp đồng chính thức. Chế độ nghỉ không lương, kết hôn, tang chế và thai sản được quy định tại chính sách `HR-LEAVE-008`.

### 1.2 Tóm tắt các cập nhật chính trong Phiên bản 2.0

Kể từ ngày 01/01/2026, EKA Tech điều chỉnh 4 nội dung trọng tâm sau so với Phiên bản 1.0:

1. **Rút ngắn chu kỳ phép thâm niên:** Cộng thêm 1 ngày phép năm sau mỗi **3 năm** làm việc liên tục (thay cho 5 năm ở bản 1.0).
2. **Tăng hạn mức chuyển phép năm:** Nâng mức chuyển tiếp tối đa sang Quý 1 năm kế tiếp từ 3 ngày lên **5 ngày**.
3. **Điều chỉnh nghỉ ốm không cần giấy bác sĩ:** Giới hạn tối đa **2 ngày liên tiếp** cho mỗi đợt bệnh (thay cho hạn mức cũ 3 ngày/năm), kèm trần tự khai 6 ngày/năm.
4. **Chuẩn hóa đăng ký nửa ngày và lịch báo trước:** Tự động đồng bộ trạng thái nghỉ nửa ngày với lịch làm việc chung và yêu cầu báo trước 7 ngày làm việc cho kỳ nghỉ từ 5 ngày liên tiếp trở lên.

---

## 2. Nghỉ phép năm

### 2.1 Tiêu chuẩn ngày phép cơ bản

Nhân viên chính thức được nghỉ 12 ngày phép mỗi năm. Hạn mức 12 ngày phép cơ bản này áp dụng cho một năm dương lịch đầy đủ (01/01 đến 31/12) với 100% tiền lương theo hợp đồng. Nhân viên gia nhập giữa năm được tính phép theo tỷ lệ thực tế: 1,0 ngày phép cho mỗi tháng làm việc đủ công chuẩn.

Nhân viên nhận việc từ ngày 01 đến ngày 15 của tháng được tính đủ 1,0 ngày phép; nhận việc từ ngày 16 đến cuối tháng được tính 0,5 ngày phép cho tháng đầu. Nhân viên được phép đăng ký nghỉ theo đơn vị tối thiểu 0,5 ngày (ca sáng hoặc ca chiều).

### 2.2 Phép cộng thêm theo thâm niên

Từ ngày 01/01/2026, nhân viên chính thức được cộng thêm 1 ngày phép năm sau mỗi 3 năm làm việc liên tục tại EKA Tech. Mốc cộng phép áp dụng tại năm thứ 3, 6, 9, 12, 15 và 18, với mức trần cộng thêm tối đa là 6 ngày phép thâm niên mỗi năm.

Phòng Nhân sự tự động rà soát và cập nhật hồi tố số dư phép thâm niên trên hệ thống EKA HRM cho toàn bộ nhân sự đang làm việc tính đến ngày 01/01/2026. Thời gian thử việc liền kề và thời gian nghỉ thai sản theo luật định được tính đầy đủ vào thâm niên liên tục.

### 2.3 Quy định chuyển phép năm sang Quý 1 năm sau

Trường hợp nhân viên chưa sử dụng hết quỹ phép trong năm dương lịch, EKA Tech cho phép chuyển tối đa 5 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp. Số ngày phép chuyển tiếp được ưu tiên trừ trước khi nhân viên tạo đơn nghỉ trong Quý 1 và hết hạn vào 23:59 ngày 31/03.

Phần phép chuyển tiếp chưa dùng sau ngày 31/03 cũng như số dư vượt quá 5 ngày vào cuối ngày 31/12 sẽ tự động hết hiệu lực và không được quy đổi thành tiền mặt. Hệ thống EKA HRM gửi thông báo nhắc nhở tự động vào đầu tháng 10 và đầu tháng 12 để nhân viên chủ động sắp xếp lịch nghỉ.

---

## 3. Chế độ nghỉ ốm

### 3.1 Nghỉ ốm không cần giấy xác nhận của bác sĩ

Theo Phiên bản 2.0, nhân viên chính thức được nghỉ ốm hưởng 100% lương mà không cần giấy bác sĩ tối đa 2 ngày liên tiếp cho mỗi đợt bệnh, với tổng trần nghỉ ốm tự khai không vượt quá 6 ngày làm việc trong một năm dương lịch.

Nếu đợt bệnh kéo dài sang ngày làm việc liên tiếp thứ 3 trở đi, nhân viên bắt buộc đi khám tại cơ sở y tế hợp pháp và nộp Giấy chứng nhận nghỉ việc hưởng bảo hiểm xã hội (mẫu C65-HD) hoặc xác nhận của bác sĩ kể từ ngày thứ 3. Quy định mới vừa tạo linh hoạt cho các cơn bệnh nhẹ ngắn ngày vừa bảo đảm an toàn sức khỏe khi bệnh kéo dài.

### 3.2 Nghỉ ốm có giấy y tế và quyền lợi bảo hiểm xã hội

Các ngày nghỉ ốm có chứng từ bảo hiểm xã hội hợp lệ (từ ngày liên tiếp thứ 3 trong đợt bệnh hoặc sau khi hết trần 6 ngày tự khai/năm) được hưởng trợ cấp ốm đau từ Quỹ Bảo hiểm xã hội ở mức 75% mức lương đóng bảo hiểm của tháng liền kề. Thời gian hưởng tối đa trong năm là 30, 40 hoặc 60 ngày làm việc tùy theo tổng thời gian đóng bảo hiểm xã hội.

Nhân viên cần tải bản chụp chứng từ lên cổng EKA HRM trong vòng 3 ngày làm việc kể từ khi đi làm lại và nộp bản gốc cho bộ phận C&B trong vòng 7 ngày làm việc để giải quyết chế độ đúng kỳ.

---

## 4. Bảng so sánh quy định giữa Phiên bản 1.0 và Phiên bản 2.0

| Hạng mục chính sách | Phiên bản 1.0 (2025) | Phiên bản 2.0 (2026) | Ghi chú |
|---|---|---|---|
| Phép năm cơ bản | 12 ngày/năm | 12 ngày/năm | Nhân viên chính thức |
| Phép thâm niên | +1 ngày mỗi 5 năm | +1 ngày mỗi 3 năm | Trần tối đa +6 ngày |
| Chuyển phép sang Q1 | Tối đa 3 ngày (hạn 31/03) | Tối đa 5 ngày (hạn 31/03) | Không quy đổi tiền |
| Nghỉ ốm không giấy bác sĩ | Tối đa 3 ngày/năm | Tối đa 2 ngày liên tiếp/đợt | Trần 6 ngày tự khai/năm |
| Báo trước nghỉ dài (≥5 ngày) | Tối thiểu 5 ngày làm việc | Tối thiểu 7 ngày làm việc | Kèm kế hoạch bàn giao |

---

## 5. Quy trình đăng ký, phê duyệt và quyết toán phép tồn

### 5.1 Đăng ký nghỉ và thời hạn báo trước

Đơn nghỉ phép năm và nghỉ ốm được khởi tạo trên cổng **EKA HRM** và tự động đồng bộ trạng thái vắng mặt sang Google Workspace và Slack sau khi duyệt. Thời hạn báo trước tối thiểu đối với nghỉ phép năm:

1. **Nghỉ từ 0,5 đến hết 1 ngày:** Báo trước tối thiểu 1 ngày làm việc.
2. **Nghỉ trên 1 ngày đến dưới 5 ngày liên tiếp:** Báo trước tối thiểu 3 ngày làm việc.
3. **Nghỉ từ 5 ngày liên tiếp trở lên:** Báo trước tối thiểu 7 ngày làm việc và chỉ định rõ người phụ trách dự phòng.

Trường hợp nghỉ ốm đột xuất, nhân viên báo trực tiếp cho Quản lý trước 09:00 sáng ngày nghỉ đầu tiên và hoàn tất đơn trên EKA HRM trong vòng 24 giờ sau khi đi làm trở lại.

### 5.2 Thanh toán phép tồn và kỷ luật tuân thủ

Khi chấm dứt hợp đồng lao động theo quy trình `HR-OFF-001`, số ngày phép năm của năm hiện hành chưa sử dụng được quy đổi thành tiền mặt theo lương hợp đồng và chi trả trong kỳ quyết toán cuối cùng. Nếu nhân viên đã ứng trước vượt số phép tích lũy thực tế, phần chênh lệch sẽ được khấu trừ vào lương quyết toán. Mọi trường hợp nghỉ không phép hoặc khai báo gian dối đều bị xử lý theo Nội quy lao động của EKA Tech.
````

---

## 5. `FIN-BUD-001_v1`

- **Item ID:** `FIN-BUD-001_v1` ([FIN-BUD-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-BUD-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `f9ab6bbe1f84b417bdbf2127c0e4794ee34bf78470c3efbbe565f9c57d94c96a`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** §2.3 & §4.1: Dẫn chiếu ngưỡng vốn hóa `$1,000` + `>12` tháng và ngưỡng riêng `$2,500/project` cho Leasehold Improvements; phân loại duy nhất theo thứ tự ưu tiên `Tier 4 → Tier 3 → Tier 2 → Tier 1` và xử lý zero-budget denominator.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-BUD-001
title: "Departmental Budget Planning and Variance Control Policy"
language: en
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Departmental Budget Planning and Variance Control Policy

**Document ID:** FIN-BUD-001  
**Version:** 1.0  
**Effective Date:** January 1, 2026  
**Policy Owner:** Financial Planning & Analysis (FP&A), EKA Tech  
**Access Classification:** Internal — Finance Group (`finance`)

## 1. Purpose, Scope and Budget Governance

### 1.1 Policy Objective
This policy defines EKA Tech's structured methodology for annual operating and capital budget formulation, rolling quarterly forecast refreshes, monthly actual-versus-budget variance monitoring, and mid-year budget reallocations. Disciplined financial planning aligns departmental spending with strategic revenue targets, protects operating margins and cash runway, and enforces transparent executive accountability across every corporate cost center.

### 1.2 Scope and Fiscal Calendar
This policy governs all organizational departments, engineering squads, commercial units, and corporate support functions operating within EKA Tech. EKA Tech observes a calendar fiscal year running from **January 1 through December 31**, subdivided into four fiscal quarters (Q1: Jan–Mar, Q2: Apr–Jun, Q3: Jul–Sep, Q4: Oct–Dec). All budgets are maintained in both local functional currency (VND) and consolidated reporting currency (USD) using fixed annual planning exchange rates published by FP&A prior to budget kickoff.

### 1.3 Roles and Cost Center Ownership
Each operational department is assigned a unique four-digit Cost Center Code and a designated **Budget Owner** (typically a Department Head or VP). Budget Owners bear direct responsibility for preparing realistic bottom-up spend estimates, authorizing requisitions within their approved envelope, participating in quarterly re-forecasting, and explaining material deviations from plan. The FP&A team acts as central coordinator, challenging assumptions, consolidating company-wide profit-and-loss (P&L) models, and advising the Chief Financial Officer (CFO) and Executive Committee.

## 2. Annual Budget Planning Cycle and November 15 Lock

### 2.1 Zero-Based and Driver-Based Budgeting Methodology
EKA Tech employs a hybrid driver-based and zero-based budgeting approach. Core recurring spend—such as headcount salaries, payroll taxes, cloud production infrastructure, and enterprise software licenses—is modeled from operational drivers (approved hiring plans, customer volume growth, and contracted license seats). Discretionary non-headcount categories—including marketing campaigns, external consulting, travel and entertainment (T&E), and team events—are justified from zero each year rather than automatically rolled forward from prior-year spend.

### 2.2 Annual Planning Calendar and Mandatory Lock Date
To ensure executive leadership and the Board of Directors have finalized operating allocations well ahead of the new fiscal year, EKA Tech enforces a strict annual budgeting schedule culminating in an **annual budget lock on November 15** each calendar year:

| Planning Milestone | Target Date | Responsible Parties | Required Deliverable |
|---|---|---|---|
| Strategic Targets & Planning Assumptions Release | September 15 | CEO, CFO, FP&A | Top-down revenue targets, hiring envelopes, FX planning rate |
| Departmental Bottom-Up Budget Submissions | October 15 | All Budget Owners | Cost center OpEx, CapEx, and Headcount templates in FP&A portal |
| FP&A Challenge & Cross-Department Consolidation | October 16 – October 31 | FP&A + Department VPs | Consolidated P&L draft, headcount reconciliation, gap analysis |
| Executive Committee Budget Review & Trade-Offs | November 1 – November 10 | CEO, CFO, Executive Team | Final adjustments to departmental envelopes and strategic reserves |
| **Annual Budget Lock** | **November 15** | **CFO & FP&A** | **Frozen baseline annual budget uploaded to ERP; no further baseline edits** |
| Board of Directors Formal Ratification | First week of December | CFO, CEO, Board | Ratified FY operating plan and authorized Q1 hiring requisitions |

Once the annual budget lock occurs on **November 15**, baseline budget figures in the ERP system are permanently frozen as the official "Original Plan" benchmark for the entire upcoming fiscal year. Subsequent changes in business outlook are captured exclusively through the quarterly forecast refresh mechanism rather than rewriting the locked November 15 baseline.

### 2.3 Budget Categories and Cost Classification
Departmental submissions must separate spending cleanly into four distinct control pools:
1. **Personnel & Compensation (Headcount Pool):** Base salaries (aligned with synthetic corporate bands), statutory payroll contributions, variable KPI bonus accruals, and recruiting fees. Unspent headcount dollars resulting from delayed hiring may not be repurposed into discretionary vendor spend without CFO authorization.
2. **Operating Expenses (OpEx Pool):** Cloud hosting, SaaS subscriptions, marketing programs, professional services, travel and hospitality, office rent, and training.
3. **Capital Expenditures (CapEx Pool):** Capitalized laptops, server equipment, office build-outs, and furniture meeting the $1,000 unit capitalization threshold and >12-month useful life requirement in `FIN-PRC-002` (Leasehold Improvements are governed by their separate $2,500 per-project threshold in `FIN-PRC-002`).
4. **Corporate Contingency Reserve:** A central buffer (3% to 5% of total OpEx) managed exclusively by the CFO to absorb unforeseen regulatory, macroeconomic, or emergency security costs.

## 3. Quarterly Forecast Refresh Protocol

### 3.1 Rolling Quarterly Re-Forecasting Cadence
Because technology markets and hiring velocity evolve throughout the year, EKA Tech conducts a mandatory **quarterly forecast refresh** at the beginning of every fiscal quarter (Q1 refresh in April covering Q2–Q4, Q2 refresh in July covering Q3–Q4, and Q3 refresh in October covering Q4). Actual closed results from completed months are locked into the model, while remaining quarters of the fiscal year are updated with refreshed revenue projections, revised start dates for open headcount requisitions, and updated cloud consumption trajectories.

### 3.2 Forecast Submission and Sign-Off Deadlines
By **Business Day 6** following quarter close, Accounting publishes final departmental actuals. Budget Owners must update their remaining-year forecast templates in the FP&A planning workspace by **Business Day 10**, documenting key operational drivers behind any revision exceeding 5% of prior forecast. FP&A consolidates the updated full-year outlook and presents the Quarterly Forecast Package to the CFO and Executive Committee by Business Day 15. Importantly, a quarterly forecast refresh updates cash-flow visibility and executive projections, but does not automatically grant incremental spending authority above the locked November 15 annual budget without formal supplemental approval.

## 4. Monthly Variance Monitoring and CFO Escalation Controls

### 4.1 Variance Analysis Thresholds and Mandatory CFO Narrative
Within 7 business days after each month-end close, FP&A distributes the Departmental Budget-vs-Actuals Scorecard to all Budget Owners and executive leadership. Strict variance accountability applies to both monthly and quarterly actual results compared against the locked annual budget and latest quarterly forecast.

Specifically, any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 (triggered whenever either the percentage or absolute dollar threshold is breached) requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication. Unfavorable variances are classified into a single tier in strict descending precedence (Tier 4 → Tier 3 → Tier 2 → Tier 1; Tier 3 applies when not already Tier 4). If a zero-budget denominator makes percentage variance undefined, do not fabricate a percentage; note the limitation and apply the determinable absolute dollar condition. The escalation framework for unfavorable variances is detailed below:

| Variance Severity Tier | Monthly / Quarterly Unfavorable Variance Trigger (Highest-Precedence Match) | Required Explanation & Documentation | Review & Approval Authority |
|---|---|---|---|
| Tier 1 — Within Tolerance | Not Tier 4/3/2, and `<= 5%` and `<= $2,500` | No written memo required; routine FP&A tracking | Budget Owner |
| Tier 2 — Advisory Watch | Not Tier 4/3, and (`> 5%` or `> $2,500`) | Brief 2–3 line commentary inside FP&A variance portal | FP&A Manager + Department Head |
| Tier 3 — Material Variance (CFO Escalation) | Not Tier 4, and (**`> 10%` or `> $5,000`**) | **Formal written CFO narrative explanation (Root Cause + Recovery Plan)** | **CFO + Department VP** |
| Tier 4 — Critical Overrun | `> 20%` or `> $25,000` or cumulative YTD unfavorable variance `> 10%` | Mandatory CFO narrative + immediate freeze on discretionary POs | CFO + CEO |

### 4.2 Required Content of a CFO Narrative Explanation
A compliant CFO narrative explanation memo must address four explicit elements:
1. **Timing vs. Permanent Classification:** Clearly distinguish whether the overrun represents a timing shift (e.g., an annual invoice billed in March instead of April that will self-correct next quarter) or a permanent structural cost increase.
2. **Root Cause Attribution:** Identify specific drivers such as unplanned cloud compute spikes, vendor price hikes, unbudgeted contractor backfill, or misclassified GL journal entries.
3. **Mitigation and Offset Plan:** Detail concrete offsetting savings within the same cost center over the remaining quarters to return full-year spend to budget.
4. **Forward Forecast Impact:** Confirm whether the variance alters the full-year outlook in the upcoming quarterly forecast refresh.

Favorable variances (underspending) exceeding 15% or $15,000 also require a brief FP&A note to verify that planned strategic initiatives are not stalled and that all incurred vendor liabilities have been properly accrued.

## 5. Budget Reallocations, Supplemental Requests and Year-End Rules

### 5.1 Intra-Departmental Reallocations and Supplemental Funding
Budget Owners may reallocate up to $10,000 per quarter across non-headcount OpEx sub-accounts within their own cost center (for example, shifting funds from conference travel to digital marketing) upon FP&A logging. Transfers between separate departments, conversions between CapEx and OpEx pools, or use of unspent headcount savings for vendor spend require explicit CFO approval. Requests for new incremental funding outside the locked November 15 budget require a formal Supplemental Budget Request demonstrating incremental ROI or regulatory necessity, approved by the CFO (up to $50,000) or CEO and Board Chair (above $50,000).

### 5.2 Prohibition of Year-End "Use-It-or-Lose-It" Spending
Unspent departmental budget balances expire cleanly at 11:59 PM on December 31 and do not automatically roll over into the following fiscal year. EKA Tech strictly prohibits accelerated fourth-quarter "use-it-or-lose-it" spending, unnecessary prepayments, or artificial purchase orders designed solely to exhaust remaining allocations. Procurement and FP&A review all discretionary requisitions submitted after November 15 to verify genuine current-year operational delivery and adherence to accrual accounting rules.
````

---

## 6. `ENG-AI-001_v1`

- **Item ID:** `ENG-AI-001_v1` ([ENG-AI-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-AI-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `693cf4fa46754f50a07c938c3c16d89d3274b23004b8bd27b7227385d87af93e`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chính sách sử dụng AI nội bộ và bảo mật dữ liệu (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-AI-001
title: "Quy định sử dụng mô hình AI và bảo vệ dữ liệu trong phát triển phần mềm"
language: vi
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# ENG-AI-001: Quy định sử dụng mô hình AI và bảo vệ dữ liệu trong phát triển phần mềm

**Mã tài liệu:** ENG-AI-001  
**Đơn vị sở hữu:** Hội đồng Quản trị AI (AI Governance) & Đội Bảo mật Ứng dụng AppSec (EKA Tech)  
**Phạm vi áp dụng:** Toàn bộ kỹ sư phần mềm, kỹ sư dữ liệu, kỹ sư ML/AI, quản lý kỹ thuật và cộng tác viên kỹ thuật sử dụng công cụ AI hỗ trợ lập trình hoặc xây dựng, tinh chỉnh, tích hợp mô hình AI/LLM vào sản phẩm của EKA Tech.  
**Tài liệu liên quan:** ENG-SEC-001 (Quy trình xử lý lỗ hổng và sự cố bảo mật kỹ thuật), ENG-DEP-002 (Quy trình triển khai Production), ENG-OBS-001 (Chuẩn giám sát hệ thống, Logging và Alerting nội bộ).

## 1. Mục đích và Nguyên tắc cốt lõi

Trí tuệ nhân tạo tạo sinh (Generative AI) và các mô hình ngôn ngữ lớn (LLM) là thành phần lõi của nền tảng Enterprise Knowledge Assistant và hỗ trợ mạnh mẽ kỹ sư phần mềm. Tuy nhiên, việc sử dụng AI thiếu kiểm soát tiềm ẩn nguy cơ rò rỉ mã nguồn mật, lộ thông tin định danh cá nhân (PII), tấn công tiêm lệnh (prompt injection) và sai lệch hành vi khi nhà cung cấp âm thầm cập nhật trọng số.

Quy định `ENG-AI-001` thiết lập ba nguyên tắc bắt buộc trên toàn khối Kỹ thuật EKA Tech:

1. **Bảo vệ dữ liệu trước công cụ công cộng:** Nghiêm cấm dán mã nguồn mật, khóa truy cập hoặc PII vào dịch vụ AI công cộng chưa ký thỏa thuận Zero Data Retention (ZDR).
2. **Duyệt bảo mật trước Production:** Mọi mô hình LLM, embedding hoặc luồng RAG mới bắt buộc vượt qua đánh giá bảo mật trước khi đưa lên production.
3. **Truy vết phiên bản cố định:** Mọi bản phát hành AI bắt buộc ghi nhận cố định `model_revision` và mã băm prompt vào sổ đăng ký phát hành.

## 2. Quy định nghiêm cấm đối với công cụ AI công cộng (`AI-DLP-101`)

Các công cụ AI công cộng — bao gồm tài khoản miễn phí hoặc tài khoản cá nhân của ChatGPT, Claude, Gemini, DeepSeek, diễn đàn sandbox trực tuyến và tiện ích mở rộng IDE chưa nằm trong danh sách phê duyệt doanh nghiệp — thường lưu giữ lịch sử hội thoại và có thể sử dụng dữ liệu đầu vào để huấn luyện lại mô hình.

### 2.1 Dữ liệu bị nghiêm cấm dán vào công cụ AI công cộng

Kỹ sư **tuyệt đối không được dán (paste), đính kèm tệp hoặc gửi qua API** bốn nhóm dữ liệu sau vào công cụ AI công cộng (`AI-DLP-101`):

- **Mã nguồn mật (`Confidential Source Code`):** Toàn bộ mã nguồn thuộc `github.com/eka-tech-internal/*`, bao gồm logic ACL, thuật toán tìm kiếm lai, cấu hình Terraform production và thiết kế kiến trúc nội bộ.
- **Dữ liệu khách hàng và PII:** Họ tên, email thật, số điện thoại, số CCCD, dữ liệu lương thưởng, hợp đồng, nhật ký truy vấn thật và nội dung tài liệu doanh nghiệp.
- **Khóa bí mật và xác thực:** Khóa API, token JWT, mật khẩu DB, chứng chỉ TLS riêng tư (vi phạm đồng thời kích hoạt `SEC-LEAK-001` theo `ENG-SEC-001` với SLA thu hồi 1 giờ).
- **Lỗ hổng chưa vá:** Exploit payload, báo cáo pentest hoặc stack trace chứa đường dẫn hạ tầng production.

### 2.2 Cổng AI doanh nghiệp được phê duyệt

Kỹ sư chỉ sử dụng trợ lý AI qua **Cổng AI Doanh nghiệp Nội bộ (`ai-gateway.internal.eka.tech`)** đã ký phụ lục DPA và cam kết **Zero Data Retention (ZDR)**. Khi gỡ lỗi, vẫn phải dùng dữ liệu giả lập (synthetic fixtures), không dùng dữ liệu khách hàng thực. Hành vi dán mã nguồn mật hoặc PII ra công cụ công cộng bị DLP trình duyệt chặn (`AI-DLP-101`) và phải báo cáo AppSec trong vòng 15 phút.

## 3. Quy trình duyệt đánh giá bảo mật trước khi đưa mô hình lên Production (`AI-SEC-201`)

Không một mô hình nền tảng (LLM), mô hình embedding, mô hình reranker tự lưu trữ (self-hosted), hay tác nhân AI (AI agent) có quyền gọi công cụ nào được phép bật trên môi trường production nếu **chưa có văn bản phê duyệt Đánh giá Bảo mật AI (AI Security Review Approval)** hợp lệ (`AI-SEC-201`).

### 3.1 Hồ sơ yêu cầu trước khi xét duyệt

Tối thiểu **5 ngày làm việc** trước ngày dự kiến phát hành production, chủ sở hữu dịch vụ (Service Owner) phải mở phiếu `AI-REVIEW` trên Jira kèm đầy đủ tài liệu:

1. **Thẻ mô hình (Model Card) & Nguồn gốc trọng số:** Tên nhà cung cấp hoặc kho Hugging Face, giấy phép thương mại (kiểm tra loại trừ giấy phép hạn chế mục đích thương mại), chữ ký SHA-256 của tệp trọng số (ưu tiên định dạng `safetensors`, cấm tải tệp `pickle`/`.bin` không tin cậy để phòng thực thi mã tùy ý).
2. **Sơ đồ luồng dữ liệu & Biên giới ACL:** Chứng minh dữ liệu tài liệu mật của nhóm quyền này không bao giờ lọt vào ngữ cảnh prompt của người dùng thuộc nhóm quyền khác, không rò rỉ qua bộ nhớ đệm ngữ nghĩa (semantic cache) dùng chung và được lọc quyền trước bước tìm kiếm vector.
3. **Báo cáo kiểm thử phòng thủ Prompt Injection & Data Exfiltration:** Kết quả chạy bộ kiểm thử đỏ tự động (`eka-ai redteam --suite owasp-llm-2026`) trên môi trường staging đạt tỷ lệ chặn tối thiểu **98%** với các kịch bản tiêm lệnh gián tiếp từ tài liệu PDF/DOCX và **100%** với kịch bản vượt biên ACL.
4. **Đánh giá hiệu năng suy luận & Chi phí:** Độ trễ p95, giới hạn token đầu vào/đầu ra (`max_tokens`), cơ chế ngắt mạch (circuit breaker) và ngưỡng giới hạn chi phí theo ngày để tránh tấn công cạn kiệt ví API (Denial of Wallet).

### 3.2 Thẩm quyền phê duyệt và hiệu lực

Hồ sơ `AI-REVIEW` bắt buộc phải có chữ ký phê duyệt đồng thời của **02 bên**:

- **Đại diện AppSec (`@eka-tech/appsec-reviewers`):** Xác nhận an toàn biên giới dữ liệu, kiểm soát tiêm lệnh, ẩn danh log và điều khoản ZDR của nhà cung cấp.
- **Đại diện AI Governance / Principal ML Engineer:** Xác nhận chất lượng đánh giá thực nghiệm, độ trung thực trích dẫn (faithfulness) và kế hoạch dự phòng khi mô hình thoái hóa.

Giấy phép phê duyệt `AI-SEC-201` chỉ có hiệu lực cho đúng kiến trúc và phiên bản đã kiểm định. Việc thay đổi nhà cung cấp mô hình, nâng cấp sang họ mô hình mới hoặc bổ sung quyền gọi công cụ (tool calling) ghi dữ liệu đều bắt buộc phải tái thẩm định bảo mật trước khi phát hành.

## 4. Quy định ghi nhận cố định phiên bản mô hình (`model_revision`)

Các bí danh mô hình động (floating aliases) như `latest`, `gpt-4o`, hoặc `gemini-pro` có thể bị nhà cung cấp cập nhật âm thầm ở tầng hạ tầng, dẫn đến thay đổi hành vi sinh câu trả lời, phá vỡ định dạng JSON trích dẫn hoặc làm suy giảm đột ngột độ chính xác tìm kiếm mà không có bất kỳ thay đổi mã nguồn nào trong Git.

### 4.1 Bắt buộc ghim và ghi nhận `model_revision` (`AI-REV-301`)

Mọi cấu hình gọi mô hình ở cả môi trường staging và production **bắt buộc sử dụng định danh phiên bản bất biến (`model_revision`)** kèm mã băm cấu hình prompt (`prompt_sha256`):

- **Đối với API mô hình thương mại:** Bắt buộc chỉ định chính xác snapshot theo ngày hoặc mã phiên bản cố định (ví dụ `model_revision: "gemini-2.5-pro-2026-01-15"` hoặc `"claude-sonnet-4-20250514"`). Lệnh CI `eka-ai lint-config` tự động từ chối cấu hình chứa hậu tố `-latest` hoặc thiếu khóa `model_revision` (`AI-REV-301`).
- **Đối với mô hình tự triển khai (Self-Hosted Embedding / Reranker):** Bắt buộc ghim chính xác 40 ký tự commit hash của kho trọng số (`model_revision: "bge-m3@7c4e91a2..."`) cùng mã băm SHA-256 của tệp trọng số trong `model_registry.yaml`.
- **Ghi vết trong nhật ký phát hành và phản hồi hệ thống:** Mỗi lần triển khai production phải ghi nhận `model_revision`, `embedding_model_revision`, `reranker_revision` và `prompt_template_version` vào sổ đăng ký phát hành (`release_ledger.json`) và gắn vào siêu dữ liệu bản ghi kiểm toán của từng lượt truy vấn RAG (không chứa nội dung nhạy cảm) để phục vụ truy vết và tái lập sự cố.

```bash
eka-ai register-revision \
  --service rag-api \
  --model-revision "gemini-2.5-flash-2026-01-15" \
  --embedding-revision "bge-m3@7c4e91a2d8f0" \
  --security-ticket "AI-REVIEW-2026-014" \
  --prompt-manifest backend/prompts/manifest.lock
```

## 5. Kiểm duyệt mã do AI sinh ra

Mã nguồn do trợ lý AI gợi ý trên cổng nội bộ chịu chung tiêu chuẩn đánh giá `ENG-GIT-001`. Tác giả PR chịu trách nhiệm cuối cùng về mọi dòng mã:

- Xác minh không tồn tại gói thư viện ảo giác (package hallucination) ngoài kho nội bộ.
- Không sao chép mã mang giấy phép copyleft mạnh (GPL/AGPL) vào dịch vụ đóng.
- Đảm bảo độ phủ kiểm thử đơn vị đạt `80%` trên mô-đun lõi và giữ nguyên bộ lọc ACL.

## 6. Mã lỗi kiểm soát và Chế tài

- `AI-DLP-101`: Phát hiện dán mã nguồn mật, khóa bí mật hoặc PII vào công cụ AI công cộng; chặn tức thời và cảnh báo AppSec.
- `AI-SEC-201`: Thiếu phê duyệt đánh giá bảo mật `AI-REVIEW-*` trước khi đưa mô hình lên production; chặn triển khai trong `ENG-DEP-002`.
- `AI-REV-301`: Sử dụng bí danh động (`latest`) hoặc chưa ghi nhận `model_revision` vào sổ đăng ký phát hành; thất bại bước CI.
- `AI-EVAL-305`: Chất lượng đánh giá hồi quy giảm quá `2%` so với `model_revision` hiện hành; tự động chặn canary.

Cố ý lách DLP hoặc đưa mô hình chưa duyệt bảo mật lên production là vi phạm an toàn thông tin mức nghiêm trọng theo quy chế kỷ luật EKA Tech.
````

---

## 7. `ENG-API-001_v1`

- **Item ID:** `ENG-API-001_v1` ([ENG-API-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-API-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `c54ab4f64bdc96c119879be753881c1629e290ace92fd2b0639fe1c8f4c2bac8`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Đặc tả Rate Limit Matrix và API Gateway (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-API-001
title: "Internal REST API Design, Versioning and Rate Limiting Standard"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-API-001: Internal REST API Design, Versioning and Rate Limiting Standard

**Document Code:** ENG-API-001  
**Owner:** Core Backend Architecture Guild (EKA Tech)  
**Scope:** All internal and partner-facing HTTP/JSON REST APIs exposed through the EKA API Gateway (`api.internal.eka.tech` and `api.eka.tech`), including FastAPI backend services, ingestion control planes, and admin endpoints.  
**Related Policies:** ENG-GIT-001 (Git Branching, Code Review and CI Standards), ENG-OBS-001 (Monitoring, Logging and Alerting Standard), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook).

## 1. Purpose and Design Philosophy

This standard establishes uniform conventions for URL versioning, cursor-based pagination, idempotent write operations, endpoint deprecation lifecycles, structured error payloads, and rate limiting across all EKA Tech REST services. Consistent API contracts eliminate client-side parsing hacks, allow Envoy gateway policies to apply uniformly across microservices, and guarantee safe retries during transient network blips or canary rollouts (`ENG-DEP-002`).

Every service MUST publish an OpenAPI 3.1 schema validated in CI (`eka-api lint --spec openapi.yaml`). Pull requests that introduce breaking schema changes without a major version bump are rejected automatically by `oasdiff` (`API-VER-409`).

## 2. URL Path Versioning and Lifecycle Governance

### 2.1 URL Versioning Standard (`/api/v1`)

All EKA Tech HTTP REST endpoints MUST use explicit **URL path versioning** prefixed with `/api/v<major>`, starting at **`/api/v1`** (for example, `GET /api/v1/documents`, `POST /api/v1/queries`). Header-based versioning (`Accept: application/vnd.eka.v1+json`) and query-string versioning (`?version=1`) are prohibited because they complicate CDN/Envoy routing rules, access log aggregation, and browser debugging.

- **Additive Changes (Non-Breaking):** Adding optional request fields, new response attributes, or new enum values tolerated by clients may ship within `/api/v1` without bumping the major version.
- **Breaking Changes:** Removing or renaming fields, tightening validation bounds, changing field data types, or altering authorization semantics MUST be introduced under a new major prefix (`/api/v2`) while `/api/v1` continues serving existing consumers.

### 2.2 Deprecation Notice Window (`90 Days` Minimum)

Before any `/api/v1` endpoint, query parameter, or response field may be removed or sunsetted, the owning squad MUST provide a minimum **90-day deprecation notice** (`API-DEP-090`) through all three mandatory channels:

1. **HTTP Response Headers:** Emit RFC 8594 compliant headers on every response from the deprecated route:
   - `Deprecation: true`
   - `Sunset: <HTTP-date at least 90 days in the future>`
   - `Link: </api/v2/documents>; rel="successor-version"`
2. **Developer Changelog & Slack Broadcast:** Publish migration examples in `#eng-api-announcements` and the internal API portal at least 90 calendar days before sunset.
3. **Consumer Telemetry Tracking:** Monitor remaining callers via Prometheus label `deprecated_route="/api/v1/..."` and proactively file migration tickets for any internal service still invoking the route at day 60.

## 3. Resource Naming, Payloads, and Cursor Pagination

Endpoints use plural lowercase kebab-case nouns (`/api/v1/document-versions`, `/api/v1/access-groups`), UTF-8 JSON payloads with `snake_case` field names, and ISO-8601 UTC timestamps ending in `Z` (`2026-01-15T08:30:00Z`).

### 3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)

All collection endpoints (`GET /api/v1/<resources>`) MUST implement **opaque cursor-based pagination** rather than SQL `OFFSET/LIMIT` pagination. Offset pagination degrades linearly on large tables (`document_chunks`, `audit_events`) and causes duplicate or skipped rows when concurrent inserts occur.

Pagination query parameters and bounds:

- `limit`: Optional integer specifying page size. **Default is `20` items** when omitted; **maximum allowed is `100` items** per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` (never silently clamped, so clients discover bugs immediately).
- `cursor`: Optional opaque Base64URL-encoded token representing the deterministic sort tuple (e.g., `(created_at, id)`). Clients must treat cursors as opaque strings and never construct or parse them manually.

Standard paginated response envelope:

```json
{
  "data": [
    {"id": "01945a2c-7f31-7a10-9c44-8e21b9d4c102", "title": "Staging Runbook"}
  ],
  "pagination": {
    "limit": 20,
    "next_cursor": "eyJjcmVhdGVkX2F0IjoiMjAyNi0wMS0xNVQwODozMDowMFoiLCJpZCI6IjAxOTQ1YTJjIn0",
    "has_more": true
  }
}
```

## 4. Idempotency Keys for State-Mutating Requests

Network timeouts, Envoy retries, and mobile client reconnects frequently cause clients to re-transmit `POST` or `PATCH` requests. To prevent duplicate document uploads, double-queued ingestion jobs, or duplicate audit actions, every non-idempotent `POST` endpoint MUST support the **`Idempotency-Key`** HTTP header.

### 4.1 UUID Format and Server Enforcement

- **Key Format:** Clients MUST generate a **UUID** (specifically UUIDv4 or UUIDv7, e.g., `Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000`) per logical user operation. Non-UUID strings are rejected with `HTTP 400` (`API-400-IDEMPOTENCY`).
- **Payload Fingerprint Verification:** The server stores `(tenant_id, principal_id, idempotency_key, request_sha256, status_code, response_body)` in Redis/PostgreSQL for **24 hours**.
  - If the same `Idempotency-Key` arrives with an identical request body hash, the server replays the exact stored status code and response body with header `X-Idempotency-Replayed: true`.
  - If the same `Idempotency-Key` is reused with a *different* request payload, the server rejects the request with `HTTP 422 Unprocessable Entity` (`API-422-IDEMPOTENCY-MISMATCH`).
  - If the original request is still executing in flight, concurrent duplicates receive `HTTP 409 Conflict` (`API-409-IN-PROGRESS`) with `Retry-After: 2`.

## 5. Rate Limiting Tiers and Enforcement Headers

Rate limiting is enforced at the Envoy API Gateway backed by a Redis token-bucket cluster to protect database connections, embedding GPUs, and downstream LLM quotas from runaway scripts or abusive tenants.

### 5.1 Standard API Control and Rate Limit Matrix

| Route Tier | Example Endpoints | Default Rate Limit | Burst Allowance | Key Scope | Rejection Code |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Read / Search** | `GET /api/v1/documents`, `GET /api/v1/groups` | `300 req/min` | `60 req/5s` | Per authenticated principal | `API-429-READ` |
| **RAG Query (LLM)** | `POST /api/v1/queries`, `POST /api/v1/chat/turns` | `30 req/min` | `10 req/10s` | Per principal (`600 req/min` per tenant) | `API-429-QUERY` |
| **Ingestion Write** | `POST /api/v1/documents/upload`, `POST /api/v1/reindex` | `20 req/min` | `5 req/10s` | Per principal (`120 req/min` per tenant) | `API-429-INGEST` |
| **Auth / Token** | `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh` | `10 req/min` | `5 req/30s` | Per client IP + account hash | `API-429-AUTH` |
| **Internal Service-to-Service** | `POST /api/v1/internal/embeddings/batch` | `2,000 req/min` | `400 req/5s` | Per mTLS SPIFFE service identity | `API-429-INTERNAL` |

### 5.2 Rate Limit Response Headers and Retry Behavior

Every API response includes standardized rate-limit telemetry headers:

- `X-RateLimit-Limit`: Maximum requests allowed in the current rolling window.
- `X-RateLimit-Remaining`: Remaining tokens in the current window.
- `X-RateLimit-Reset`: Unix epoch timestamp (seconds) when the bucket refills.

When a caller exceeds its quota, the gateway returns `HTTP 429 Too Many Requests`, sets `Retry-After: <seconds>`, and returns the standard RFC 9457 error body. Internal SDKs (`eka-sdk-python`, `eka-sdk-ts`) automatically honor `Retry-After` with truncated exponential backoff plus jitter (`max_retries=3`).

## 6. Standardized Error Envelope and CLI Validation

All `4xx` and `5xx` responses MUST conform to RFC 9457 (`application/problem+json`) enriched with `error_code` and `trace_id` so support engineers can correlate failures instantaneously in Loki (`ENG-OBS-001`):

```json
{
  "type": "https://docs.internal.eka.tech/errors/API-400-LIMIT",
  "title": "Invalid Pagination Limit",
  "status": 400,
  "detail": "Parameter 'limit' must be between 1 and 100 (received 250).",
  "error_code": "API-400-LIMIT",
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"
}
```

### 6.1 Contract Verification in CI

Before opening a pull request that modifies any FastAPI router or Pydantic response model, engineers must run the local API linter:

```bash
eka-api lint \
  --spec backend/openapi.json \
  --baseline origin/main:backend/openapi.json \
  --check-pagination \
  --check-idempotency \
  --require-version-prefix /api/v1
```

Failure codes `API-VER-409` (breaking contract change), `API-DEP-090` (premature removal before 90-day sunset), `API-400-LIMIT`, and `API-400-IDEMPOTENCY` are enforced automatically in both CI and staging contract tests.
````

---

## 8. `ENG-DB-001_v1`

- **Item ID:** `ENG-DB-001_v1` ([ENG-DB-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DB-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `ba0404c94d8f2d2f92bad1e09c72faf69cb6f5ab8aef2d9347b0df81a670210d`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Quy chuẩn vận hành PostgreSQL và backup/pgBackRest (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-DB-001
title: "PostgreSQL Schema Migration, Locking and Backup Standard"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# ENG-DB-001: PostgreSQL Schema Migration, Locking and Backup Standard

**Document Code:** ENG-DB-001  
**Owner:** Data Infrastructure & Database Reliability Engineering (EKA Tech)  
**Scope:** All production and staging PostgreSQL 16 clusters (including `pgvector` and `pg_trgm` extensions) operated by EKA Tech, along with Alembic/SQL migration pipelines and automated backup/restore verification jobs.  
**Related Policies:** ENG-DEP-002 (Production Deployment and Release Runbook), ENG-DR-001 (Disaster Recovery, RPO/RTO Targets and Failover Drill Guide), ENG-OBS-001 (Monitoring, Logging and Alerting Standard).

## 1. Purpose and Zero-Downtime Mandate

Production PostgreSQL databases store authoritative document metadata, ACL group associations, immutable published chunk generations, vector embeddings, and audit trails for all EKA Tech enterprise tenants. Because production deployments execute via progressive canary rollouts (`ENG-DEP-002`), two consecutive versions of application code (`N` and `N+1`) run simultaneously against the same database schema.

Consequently, every production schema change MUST follow the **expand-contract zero-downtime migration** pattern. Blocking table rewrites, long-held `ACCESS EXCLUSIVE` locks, and destructive column drops coupled with application deploys are strictly prohibited and rejected by our automated migration linter (`squawk` + `eka-db lint`).

## 2. Expand-Contract Zero-Downtime Migration Pattern

Any structural modification that renames a column, changes a column data type, adds a `NOT NULL` constraint to an existing table, or alters a composite foreign key MUST be decomposed into three separate releases:

### 2.1 Phase 1 — Expand (Backward-Compatible Addition)

Add the new nullable column, new table, or concurrent index without breaking currently running `N` pods:

1. Add new columns as `NULL` (or with a constant non-volatile `DEFAULT`, which PostgreSQL 11+ executes as a metadata-only operation without rewriting the heap).
2. Create indexes exclusively with `CREATE INDEX CONCURRENTLY` outside an explicit transaction block (`alembic` `autocommit_block()`).
3. Add new constraints using `NOT VALID` first so PostgreSQL skips scanning existing rows under `ACCESS EXCLUSIVE`, then follow with `ALTER TABLE ... VALIDATE CONSTRAINT`, which requires only `SHARE UPDATE EXCLUSIVE` and permits concurrent reads and writes.

### 2.2 Phase 2 — Migrate & Dual-Write (Application Transition)

Deploy application version `N+1` which dual-writes to both old and new columns (or reads with fallback to the old column) and backfill historical rows in throttled batches of `5,000` rows per transaction with `100ms` sleep intervals (`pg_sleep(0.1)`) to avoid autovacuum starvation and WAL replication lag spikes.

### 2.3 Phase 3 — Contract (Cleanup After Stable Rollout)

Only after version `N+1` has run cleanly at `100%` production traffic for at least **48 hours** (confirming no canary rollback to `N` is possible) may a subsequent PR remove dual-write compatibility code and drop the deprecated column or index (`DROP INDEX CONCURRENTLY`).

## 3. Mandatory Session Timeouts and Lock Safety Guardrails

A seemingly fast `ALTER TABLE` statement can still cause a complete production outage if it queues behind a long-running analytics query: while waiting for `ACCESS EXCLUSIVE`, PostgreSQL blocks every subsequent `SELECT`, `INSERT`, and `UPDATE` behind the waiting DDL lock queue.

### 3.1 Enforced Migration Timeout Settings (`5s` Lock / `15s` Statement)

Every Alembic migration runner and ad-hoc DBA maintenance session executing against production or staging MUST enforce two hard session parameters at connection initialization (`DB-MIG-55P03` / `DB-MIG-57014`):

- **`lock_timeout = '5s'`** (`5000ms`): If a migration cannot acquire its required table lock within **5 seconds**, PostgreSQL immediately aborts the DDL statement with SQLSTATE `55P03` (`lock_not_available`) instead of piling up application traffic in the lock queue.
- **`statement_timeout = '15s'`** (`15000ms`): No single migration DDL statement (excluding explicit `CREATE INDEX CONCURRENTLY` or `VALIDATE CONSTRAINT` operations that have an approved `--allow-long-ddl` annotation) may execute for longer than **15 seconds**, aborting with SQLSTATE `57014` (`query_canceled`).

```sql
SET LOCAL lock_timeout = '5s';
SET LOCAL statement_timeout = '15s';
ALTER TABLE document_versions ADD COLUMN checksum_alg text DEFAULT 'sha256' NOT NULL;
```

### 3.2 Lock Safety and Operation Reference Matrix

| Schema Operation | PostgreSQL Lock Acquired | Allowed in Production? | Mandatory Safe Pattern | Error Code |
| :--- | :--- | :--- | :--- | :--- |
| `CREATE INDEX` (without `CONCURRENTLY`) | `SHARE` (blocks writes) | **Prohibited** | `CREATE INDEX CONCURRENTLY` outside transaction | `DB-LINT-001` |
| `ADD COLUMN ... DEFAULT <volatile>` | `ACCESS EXCLUSIVE` + rewrite | **Prohibited** | Add nullable column, batch backfill, `NOT VALID` check | `DB-LINT-002` |
| `ADD CONSTRAINT ... CHECK` (direct) | `ACCESS EXCLUSIVE` + full scan | **Prohibited** | `ADD CONSTRAINT ... NOT VALID` + `VALIDATE CONSTRAINT` | `DB-LINT-003` |
| `ALTER COLUMN ... TYPE` (incompatible) | `ACCESS EXCLUSIVE` + rewrite | **Prohibited** | Expand-contract new column + dual-write + swap | `DB-LINT-004` |
| Lock wait exceeding `5s` | Waiting on conflicting lock | Auto-aborted | Retry with exponential jitter (`max_retries=3`) | `DB-MIG-55P03` |
| Migration statement exceeding `15s` | Active execution timeout | Auto-aborted | Split backfill into throttled 5k-row batches | `DB-MIG-57014` |
| `DROP COLUMN` in same PR as app code | `ACCESS EXCLUSIVE` | **Prohibited** | Separate Contract PR after 48h soak at 100% | `DB-LINT-005` |

### 3.3 Retry Strategy on Lock Contention

When a migration aborts with `DB-MIG-55P03` (`lock_timeout = 5s`), the migration runner waits a randomized backoff of `10s–20s` and retries up to 3 times automatically. If all 3 attempts fail because of sustained table contention, the pre-deploy job exits non-zero (`DEP-PRD-204`), halting the canary rollout before any application pod changes. Engineers must inspect `pg_locks` and `pg_stat_activity` rather than increasing `lock_timeout` above 5 seconds.

## 4. Automated Backup, PITR Archiving, and 30-Day Retention

Data durability relies on continuous physical backups managed by `pgBackRest` writing AES-256 encrypted archives to cross-region object storage (`s3://eka-prod-pg-backups-ap-southeast-1` replicated asynchronously to `ap-northeast-1`).

### 4.1 Nightly PITR Backup Schedule and Retention (`30 Days`)

- **Nightly Base Backup:** Every night at **01:00 UTC** (`08:00 ICT`), an automated encrypted physical backup runs (`full` every Sunday at `01:00 UTC`; `differential` Monday through Saturday at `01:00 UTC`).
- **Continuous WAL Archiving (PITR):** PostgreSQL streams every completed 16 MB Write-Ahead Log (WAL) segment—and forces `archive_timeout = 60s` during low traffic—enabling **Point-in-Time Recovery (PITR)** to any exact second within the retention horizon.
- **Retention Policy:** Both nightly base backups and continuous WAL archives are retained for **30 days** (`retention-full=5`, `retention-diff=30`, S3 Object Lock Compliance Mode for 30 days) so accidental logical deletions or corrupted migrations can be rolled back accurately even if discovered weeks later.
- **Backup Integrity Alerts:** If a nightly backup fails, misses its 03:00 UTC completion window, or WAL archive lag exceeds `300 seconds` (`DB-BKP-301`), Alertmanager triggers a `SEV-2` page to Database Reliability on-call.

## 5. Monthly Automated Restore Verification Drill

An untested backup is assumed broken. On the **first Wednesday of every month at 04:00 UTC**, the `pg-monthly-restore-drill` pipeline executes an automated end-to-end **monthly restore drill** into an isolated ephemeral RDS/Kubernetes verification cluster (`pg-restore-verify-ephemeral`):

```bash
eka-db restore-drill \
  --source-cluster pg-prd-primary \
  --target-time "latest-minus-2h" \
  --verify-checksums \
  --verify-pgvector-index \
  --report-bucket s3://eka-prod-audit/db-drills/
```

### 5.1 Drill Pass Criteria

1. **PITR Replay Completion:** Base backup download plus WAL replay to `latest-minus-2h` completes within the Tier-1 RTO target (`<= 60 minutes` per `ENG-DR-001`, ideally under 35 minutes for DB recovery alone).
2. **Structural & Logical Integrity:** Runs `amcheck` (`bt_index_check`) on primary B-tree indexes, verifies row counts on `documents`, `document_versions`, and `document_chunks` match the Prometheus snapshot at target timestamp, and executes 25 synthetic `pgvector` HNSW/IVFFlat similarity queries against the restored instance.
3. **Signed Audit Report:** Publishes a signed JSON verification certificate to `s3://eka-prod-audit/db-drills/YYYY-MM.json` and posts summary timing metrics in `#eng-db-ops`.
4. **Immediate Teardown:** Destroys the ephemeral restore cluster and shreds local NVMe volumes immediately upon report completion so no production data persists outside the primary VPC.

If a monthly restore drill fails (`DB-DRILL-401`), Database Reliability Engineering opens a `SEV-2` ticket immediately and must remediate and re-pass the drill within 48 hours.

## 6. Local Migration Linting and Approval Rules

Every pull request adding files under `backend/migrations/versions/` is validated automatically in CI with `eka-db lint --strict` and requires review from a Database Reviewer (`@eka-tech/db-reviewers`) in addition to standard squad review (`ENG-GIT-001`). Migrations bypassing `lock_timeout = 5s` or `statement_timeout = 15s` are blocked unconditionally by the CI check.
````

---

## 9. `ENG-DEP-001_v1`

- **Item ID:** `ENG-DEP-001_v1` ([ENG-DEP-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DEP-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `664f5855c8db4da05df152e60e86b30ed60e9517ee351e01f6b259fa2fff04e1`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Quy trình triển khai chuẩn và cửa sổ hoãn release (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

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
| Auto-Rollback Trigger | Readiness probe failure > 3 min or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` |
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

The smoke suite validates authentication token issuance against the staging IdP mock, executes 10 golden retrieval queries against the synthetic corpus, verifies hybrid vector+BM25 response latency stays below `1200ms` p95 on staging hardware, and confirms zero unhandled `5xx` responses across the sample batch.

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

If a staging rollout fails smoke verification (`DEP-STG-105`) or leaves pods in `CrashLoopBackOff` for more than 3 minutes (`DEP-STG-106`), ArgoCD automatically reverts the `overlays/staging/<service>` manifest to the previous healthy Git SHA. To trigger a manual rollback when a subtle functional regression escapes the smoke suite, run:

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
| `DEP-STG-105` | Smoke suite returned HTTP 5xx or latency > 1200ms | Inspect Grafana staging dashboard and Loki logs filtered by `revision=<sha>` |
| `DEP-STG-107` | Alembic migration failed lock or syntax constraint | Check migration job logs; ensure migration follows `ENG-DB-001` expand-contract rules |
| `DEP-STG-108` | Daily `02:00 UTC` synthetic DB reset failed checksum | Page Platform on-call in Slack (non-paging severity); re-run `stg-db-seed-reset` manually |

## 6. Security Hygiene and Access Controls in Staging

Engineers belonging to the `engineering` group receive read-only log access and controlled CLI deployment permissions in staging via short-lived OIDC tokens (`eka-auth login --role stg-deployer`, TTL 4 hours). Direct SSH access to staging worker nodes is disabled. Ephemeral `kubectl exec` sessions into staging application pods require a justification flag (`--reason`) and are streamed to the immutable audit sink for 90 days.

Secrets used by staging services (such as synthetic Stripe test keys, sandbox LLM API tokens, and internal staging database passwords) are fetched at pod startup via External Secrets Operator from the `stg/` path in HashiCorp Vault. Hardcoding even staging-only credentials in `.env` files committed to Git violates `ENG-SEC-001` and triggers automated pre-receive hook rejection.

## 7. Compliance and Revision History

This runbook is reviewed semi-annually by Platform Engineering. All squads deploying services to the shared staging cluster must conform to `ENG-DEP-001` starting `2026-01-01`. Requests to modify the `02:00 UTC` database reset schedule or staging smoke criteria must be submitted via an RFC pull request to the `platform-policies` repository.
````

---

## 10. `ENG-GIT-001_v1`

- **Item ID:** `ENG-GIT-001_v1` ([ENG-GIT-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-GIT-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `4ed3e51afd9190cda47939bd6727455dd97b5c76a9d7600f92203793a3985c22`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Quy chuẩn Git workflow, branch protection và code review (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-GIT-001
title: "Git Branching, Code Review and CI Standards"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-GIT-001: Git Branching, Code Review and CI Standards

**Document Code:** ENG-GIT-001  
**Owner:** Engineering Productivity & Platform Architecture (EKA Tech)  
**Scope:** All application, infrastructure-as-code, ML pipeline, and shared library Git repositories owned by EKA Tech under the `github.com/eka-tech-internal` organization.  
**Related Policies:** ENG-DEP-001 (Staging Environment Deployment Runbook), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-SEC-001 (Engineering Security Incident Escalation and Vulnerability SLA Playbook).

## 1. Purpose and Engineering Principles

This standard establishes unified source control workflows, pull request size guidelines, code review expectations, merge strategies, and automated continuous integration (CI) quality gates across all EKA Tech engineering squads. High-velocity delivery depends on small, reviewable changes integrated continuously into a healthy trunk rather than long-lived diverging feature branches that accumulate painful merge conflicts and hidden regressions.

Every repository under `eka-tech-internal` is bootstrapped with a standardized `.github/workflows/ci-core.yml` and branch protection ruleset managed via Terraform so policy enforcement is consistent across Python, TypeScript, and Go codebases.

## 2. Trunk-Based Pull Request Workflow

EKA Tech uses a **trunk-based pull request (PR) flow** centered on short-lived branches that integrate rapidly into `main` (and sync through `develop` for staging integration under `ENG-DEP-001`).

### 2.1 Branch Naming and Lifetime Conventions

All changes—including bug fixes, refactors, documentation updates, and infrastructure definitions—must be developed on short-lived branches created from an up-to-date trunk and submitted via pull request. Direct commits to protected branches (`main`, `develop`, `release/*`) are strictly blocked (`GIT-PROT-001`).

Branch names must follow the pattern `<type>/<jira-key>-<short-kebab-slug>`:

- `feat/EKA-4120-hybrid-reranker-timeout` for new product capabilities.
- `fix/EKA-4188-acl-group-cache-invalidation` for defect corrections.
- `chore/EKA-4205-upgrade-psycopg-3-2` for dependency, build, or tooling maintenance.
- `hotfix/INC-20260214-01-pool-leak` for authorized production emergency fixes.

Feature branches should stay alive for **no longer than 3 business days**. Large multi-week initiatives must be decomposed into incremental, behind-feature-flag pull requests using dark launches (`eka-flag`) rather than accumulating thousands of lines on a long-lived epic branch.

### 2.2 Squash Merge Strategy and Commit History

All pull requests targeting `main` and `develop` MUST be integrated using **squash merge** (`GIT-MRG-002`). Standard merge commits and multi-commit rebase merges are disabled in repository settings so the trunk history remains linear, atomic, and cleanly revertible (`git revert <single-sha>`).

The final squashed commit title must adhere to Conventional Commits (`<type>(<scope>): <imperative summary> (#<pr-number>)`), for example:

```text
feat(retrieval): enforce per-tenant RRF fusion weight bounds (#842)
```

### 2.3 Signed Commits Policy

Cryptographic commit signing via GPG or SSH keys (`git commit -S`) is **optional** for routine day-to-day feature commits and pull request branches so contributor onboarding friction remains low. However, automated release tags (`vMAJOR.MINOR.PATCH`) produced by the CI release bot are cryptographically signed with our hardware-backed release key, and engineers working on security-critical authentication or key-management packages (`auth-gateway`, `kms-signer`) are encouraged—though not hard-blocked—to enable local SSH commit signing (`gpg.format = ssh`).

## 3. Pull Request Sizing and Code Review Standards

Code review is our primary mechanism for catching subtle architectural flaws, authorization leaks, and maintainability issues before code reaches staging.

### 3.1 Recommended Maximum PR Size (`400 Lines`)

To preserve reviewer attention and defect detection accuracy, the **recommended maximum PR size is 400 lines of net changed code** (additions plus deletions, excluding auto-generated lockfiles such as `package-lock.json`, `uv.lock`, compiled OpenAPI snapshots, and synthetic test fixtures).

- **<= 200 lines (Ideal):** Typically reviewed within 2 business hours with high feedback fidelity.
- **201–400 lines (Acceptable):** Standard ceiling for self-contained features with unit tests.
- **> 400 lines (`GIT-SIZE-WARN`):** The PR bot automatically attaches the `size/XL` label and posts a warning requesting the author to split the change into stacked PRs (e.g., schema migration PR -> backend service PR -> frontend wiring PR) or justify why the diff is atomic (such as a mechanical lint/formatter sweep).

### 3.2 Reviewer Responsibilities and Turnaround SLA

- **Initial Review Turnaround:** Reviewers should provide their first substantive pass within **4 business hours** during `09:00–18:00 ICT` so authors are not context-switching across stale branches.
- **Blocking vs. Non-Blocking Comments:** Reviewers must prefix comments cleanly using Conventional Comments (`blocker:`, `suggestion:`, `nit:`, `question:`). Authors are only required to resolve `blocker:` threads before merge; `nit:` items should never stall a release-critical PR.
- **Mandatory Security & ACL Verification:** On any PR touching database queries, FastAPI dependencies, or document retrieval endpoints, reviewers must explicitly verify that tenant and ACL group filters are enforced at the query layer rather than post-filtered in UI code.

### 3.3 Pull Request Description Template

Every PR description must complete four concise sections:

1. **Context & Ticket Link:** Why the change exists and link to the Jira issue or RFC.
2. **Implementation Summary:** Key architectural choices, new config flags, or schema adjustments.
3. **Verification Evidence:** Exact test commands executed locally (`pytest`, `vitest`, `eka-ci verify`) and sample outputs or UI screenshots where applicable.
4. **Rollback Impact:** Explicit confirmation of whether reverting the squashed commit is safe without manual data cleanup.

## 4. Continuous Integration (CI) Quality Gates

Every push to a pull request branch executes the mandatory CI workflow. No pull request may be squash-merged until all required status checks pass with exit code `0`.

### 4.1 Core CI Pipeline Stages

1. **Static Analysis & Formatting (`lint` / `typecheck`):** Runs `ruff check`, `ruff format --check`, and `mypy --strict` for Python services; `eslint` and `tsc --noEmit` for TypeScript frontends. Zero warnings are permitted on modified files.
2. **Secret and Dependency Scanning (`sec-scan`):** Executes `gitleaks detect --redact` across the PR commit range (`GIT-SEC-004`) and scans dependency manifests for `CRITICAL` CVEs per `ENG-SEC-001`.
3. **Unit & Contract Tests (`unit-test`):** Runs fast, deterministic in-memory and Testcontainers unit suites with network egress disabled. Flaky tests quarantined under `@pytest.mark.flaky` do not satisfy coverage requirements and must be fixed within 5 business days.
4. **Coverage Enforcement (`coverage-gate`):** Computes line and branch coverage on modified and core modules.

### 4.2 Unit Test Coverage Gate (`80%` on Core Modules)

All core backend and domain modules—defined in `.coveragerc` as `backend/app/retrieval/**`, `backend/app/auth/**`, `backend/app/ingestion/**`, `backend/app/policies/**`, and `packages/core-sdk/src/**`—must maintain a strict **minimum 80% unit test coverage gate** (`GIT-COV-005`).

```bash
eka-ci test \
  --scope core \
  --coverage-min 80 \
  --fail-under-diff 80 \
  --junit-out reports/junit.xml
```

If a pull request causes overall core module coverage to drop below `80%`, or introduces newly added core code with less than `80%` diff coverage, CI fails automatically with exit code `1` (`GIT-COV-005`). Non-core boilerplate directories (such as database migration scripts under `migrations/versions/` and CLI display formatters) are excluded from the 80% hard gate but still subject to integration testing.

## 5. CI Performance Budgets and Local Pre-Commit Tooling

Slow CI pipelines encourage engineers to batch changes into oversized PRs. Platform Productivity enforces a **p90 CI wall-clock budget of 8 minutes** per pull request using remote Docker layer caching, split parallel pytest shards (`pytest -n auto --dist loadscope`), and incremental TypeScript build caches.

Engineers are expected to install the repository pre-commit hooks during local workspace setup:

```bash
pre-commit install --hook-type pre-commit --hook-type commit-msg
eka-ci preflight --changed-only
```

Running `eka-ci preflight --changed-only` executes `ruff`, `mypy`, `gitleaks`, and targeted unit tests locally in under 30 seconds, catching 85% of avoidable CI failures before pushing to origin.

## 6. Error Codes and Policy Exception Process

When automated checks block a pull request, the GitHub Check Run reports a structured code:

- `GIT-PROT-001`: Direct push attempted to protected branch (`main` or `develop`). Re-submit via feature branch PR.
- `GIT-MRG-002`: Disallowed merge strategy (merge commit or rebase merge). Use Squash and Merge only.
- `GIT-SIZE-WARN`: Net diff exceeds recommended `400 lines`. Split PR or add written justification in description.
- `GIT-SEC-004`: Potential secret pattern detected by `gitleaks`. Rotate credential immediately under `ENG-SEC-001` and purge from branch history.
- `GIT-COV-005`: Core module unit test coverage fell below the `80%` gate. Add deterministic unit tests covering uncovered branches.

Temporary waivers of `GIT-COV-005` are granted exclusively during active `SEV-1` emergency hotfixes via the `ci-emergency-waiver` label applied by an Incident Commander; a follow-up test backfill ticket is automatically created with a 72-hour due date.
````

---

## 11. `ENG-OBS-001_v1`

- **Item ID:** `ENG-OBS-001_v1` ([ENG-OBS-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-OBS-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `9d1021490384f757cce5fb631849b535d434ae7a0403491702d3849d6c0315f1`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Chuẩn observability, retention log/metrics và error budget (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-OBS-001
title: "Chuẩn giám sát hệ thống, Logging và Alerting nội bộ"
language: vi
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-OBS-001: Chuẩn giám sát hệ thống, Logging và Alerting nội bộ

**Mã tài liệu:** ENG-OBS-001  
**Đơn vị sở hữu:** Site Reliability Engineering & Observability Platform (EKA Tech)  
**Phạm vi áp dụng:** Toàn bộ microservice backend, worker xử lý tài liệu, cổng API Envoy, cụm PostgreSQL/Redis và các dịch vụ suy luận AI chạy trên môi trường `staging` và `production` của EKA Tech.  
**Tài liệu liên quan:** ENG-INC-004 (Quy trình ứng cứu sự cố và trực On-Call), ENG-DEP-002 (Quy trình triển khai Production), ENG-SEC-001 (Quy trình xử lý lỗ hổng và sự cố bảo mật kỹ thuật).

## 1. Mục tiêu và kiến trúc Observability

Tài liệu này quy định chuẩn mực bắt buộc về ghi nhật ký có cấu trúc (structured JSON logging), che giấu dữ liệu nhạy cảm (redaction), quy tắc gắn nhãn Prometheus, thời hạn lưu trữ và chiến lược cảnh báo theo ngân sách lỗi SLO (SLO error budget). Mọi dịch vụ mới chỉ được triển khai lên production khi vượt qua kiểm tra `eka-obs verify --strict` trong CI.

Hệ thống giám sát nội bộ EKA Tech vận hành theo ba trụ cột liên kết bằng mã `trace_id` chuẩn W3C Trace Context:

- **Logs:** Thu thập từ `stdout`/`stderr` container qua Fluent Bit và lưu tập trung trên Grafana Loki.
- **Metrics:** Thu thập từ endpoint `/metrics` (OpenMetrics) vào cụm Prometheus/Mimir.
- **Traces:** Thu thập qua OpenTelemetry Collector về Grafana Tempo (lấy mẫu 100% lỗi `5xx`, 10% yêu cầu thành công).

## 2. Chuẩn Structured JSON Logging và Redaction bắt buộc

Toàn bộ dịch vụ backend (Python/FastAPI, Go, Node.js) **bắt buộc xuất log ra `stdout` dưới định dạng JSON một dòng (NDJSON)**, mã hóa UTF-8. Nghiêm cấm ghi log dạng chuỗi văn bản tự do (plaintext `print()`) hoặc ghi trực tiếp ra tệp cục bộ trên đĩa container.

### 2.1 Các trường bắt buộc trong bản ghi JSON Log

Mỗi bản ghi log phát sinh trong hệ thống phải chứa đầy đủ các trường chuẩn sau:

- `timestamp`: Mốc thời gian ISO-8601 theo múi giờ UTC chính xác đến mili giây (ví dụ `2026-01-20T09:14:22.418Z`).
- `level`: Mức độ log chuẩn hóa (`DEBUG`, `INFO`, `WARN`, `ERROR`, `CRITICAL`). Môi trường production chạy mặc định ở mức `INFO`; bật `DEBUG` tạm thời chỉ được phép trong tối đa 30 phút qua cờ động.
- `service` và `env`: Tên dịch vụ định danh theo `catalog-info.yaml` và môi trường (`staging` hoặc `production`).
- `trace_id` và `span_id`: Mã truy vết phân tán để liên kết tức thì giữa log, metric exemplar và trace.
- `event`: Tên sự kiện dạng `snake_case` bất biến (ví dụ `retrieval_rerank_completed`, `acl_filter_denied`).
- `error_code`: Mã lỗi nghiệp vụ hoặc hạ tầng khi `level` từ `WARN` trở lên.

### 2.2 Quy tắc Redaction dữ liệu nhạy cảm và PII (`OBS-LOG-401`)

Trước khi dòng log rời khỏi tiến trình ứng dụng, middleware `eka_logging.RedactingFilter` **bắt buộc ẩn danh hoặc thay thế bằng `[REDACTED]`** toàn bộ dữ liệu mật và thông tin định danh cá nhân (PII):

1. **Thông tin xác thực và khóa mật:** Mọi giá trị trong header `Authorization`, `Cookie`, `X-API-Key`, chuỗi `Bearer ...`, khóa bí mật JWT, mật khẩu kết nối cơ sở dữ liệu và khóa API của nhà cung cấp LLM.
2. **Dữ liệu định danh cá nhân (PII):** Địa chỉ email người dùng (chỉ cho phép ghi mã băm SHA-256 rút gọn 12 ký tự `email_hash`), số điện thoại, số căn cước công dân (CCCD/CMND), số tài khoản ngân hàng và nội dung văn bản đầy đủ của tài liệu mật (`confidential` ACL).
3. **Kiểm tra tự động:** Fluent Bit chạy bộ lọc phòng vệ tầng hai; bất kỳ dịch vụ nào phát sinh mẫu khóa mật hoặc email chưa che giấu trong staging sẽ làm thất bại bài kiểm tra smoke với mã lỗi `OBS-LOG-401` và bị chặn phát hành. Nếu phát hiện rò rỉ khóa mật vào log production, đội ngũ phải kích hoạt quy trình thu hồi trong 1 giờ theo `ENG-SEC-001`.

## 3. Quy tắc Prometheus và Kiểm soát Cardinality nhãn (`Low-Cardinality Labels`)

Prometheus và Mimir lưu trữ mỗi tổ hợp giá trị nhãn (label set) thành một chuỗi thời gian (time series) độc lập trong bộ nhớ RAM. Việc đưa các trường có độ phân tán cao (high-cardinality) vào nhãn metric có thể gây bùng nổ bộ nhớ (`OOMKilled`) và làm tê liệt hệ thống cảnh báo toàn công ty.

### 3.1 Quy định bắt buộc về nhãn Prometheus (`OBS-MET-302`)

- **Nhãn được phép dùng:** Chỉ sử dụng tập giá trị hữu hạn, đã biết trước và nhỏ hơn `50` giá trị trên mỗi chiều, bao gồm `service`, `env`, `method`, `route_template` (ví dụ `/api/v1/documents/{id}`), `status_class` (`2xx`, `4xx`, `5xx`), `error_code` và `acl_group`.
- **Nhãn bị nghiêm cấm tuyệt đối:** Cấm đưa `user_id`, `principal_id`, `request_id`, `trace_id`, `document_id`, `email`, địa chỉ IP khách hàng, đường dẫn URL thô chứa UUID hoặc câu hỏi người dùng vào bất kỳ nhãn Prometheus nào (`OBS-MET-302`).
- **Giới hạn kỹ thuật:** Mỗi microservice không được phát sinh quá `15.000` active time series trên mỗi cụm production. Công cụ `eka-obs lint-metrics` kiểm tra tự động danh sách nhãn tại bước CI; vi phạm vượt ngưỡng bị chặn tự động bởi `relabel_configs` của Prometheus với nhãn cảnh báo `series_dropped_total`.

```bash
eka-obs verify \
  --service rag-api \
  --check-json-schema \
  --check-redaction \
  --max-cardinality 15000
```

## 4. Chính sách lưu trữ dữ liệu giám sát (Retention Policy)

Nhằm cân bằng giữa chi phí hạ tầng lưu trữ đối tượng và yêu cầu điều tra sự cố hậu kiểm (postmortem, kiểm toán SOC 2), EKA Tech áp dụng thời hạn lưu trữ phân tầng rõ ràng trên môi trường production:

| Loại dữ liệu giám sát | Hệ thống lưu trữ | Thời hạn lưu trữ Production | Thời hạn Staging | Quy tắc nén / Xóa tự động | Mã kiểm soát |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Application & Access Logs** | Grafana Loki (S3 chunks) | **30 ngày** | 7 ngày | Compactor tự động xóa sau ngày thứ 30 | `OBS-RET-030` |
| **Prometheus Metrics** | Prometheus + Grafana Mimir | **90 ngày** (raw 15s: 14 ngày; downsample 5m: 90 ngày) | 14 ngày | Retention block compactor sau ngày thứ 90 | `OBS-RET-090` |
| **Distributed Traces** | Grafana Tempo | **14 ngày** | 3 ngày | Tự động cắt block sau 14 ngày | `OBS-RET-014` |
| **Security & Deploy Audit Logs** | S3 Immutable Audit Bucket | **365 ngày** (Object Lock) | 90 ngày | Khóa bất biến, tách biệt hoàn toàn khỏi Loki | `OBS-RET-365` |

Lưu ý: Thời hạn **30 ngày cho logs** và **90 ngày cho metrics** là mốc mặc định trên toàn bộ dịch vụ production. Các yêu cầu xuất dữ liệu log dài hơn phục vụ điều tra sự cố `SEV-1` phải sao lưu có chủ đích sang kho lưu trữ sự cố trước khi mốc 30 ngày kết thúc.

## 5. Chiến lược cảnh báo theo SLO và Ngân sách lỗi (Error Budget Alerting)

EKA Tech áp dụng phương pháp cảnh báo theo triệu chứng người dùng (symptom-based alerting) gắn trực tiếp với **SLO (Service Level Objective)** và tốc độ tiêu hao **ngân sách lỗi (error budget burn rate)** thay vì cấu hình các ngưỡng CPU/RAM tĩnh gây nhiễu giấc ngủ kỹ sư trực on-call.

### 5.1 Định nghĩa SLO chuẩn cho dịch vụ lõi

- **Availability SLO (`rag-api`, `auth-gateway`):** Tỷ lệ yêu cầu hợp lệ không gặp lỗi `5xx` đạt tối thiểu **99,9%** trong cửa sổ trượt **30 ngày** (tương đương tổng ngân sách lỗi `0,1%`, hay khoảng `43,2 phút` gián đoạn toàn phần mỗi tháng).
- **Latency SLO (`POST /api/v1/queries`):** Tối thiểu **95%** yêu cầu truy vấn hoàn thành dưới **800ms** (không tính thời gian stream token LLM bên ngoài) và **99%** yêu cầu đọc metadata dưới **250ms**.
- **Ingestion Freshness SLO:** **99%** tài liệu hợp lệ được phân tích, tạo vector và xuất bản hoàn tất trong vòng **5 phút** kể từ khi tải lên.

### 5.2 Quy tắc cảnh báo Multi-Window Error Budget Burn Rate

| Mức độ cảnh báo | Tốc độ đốt Error Budget (Burn Rate) | Cửa sổ đánh giá (Short / Long) | Tỷ lệ tiêu hao ngân sách 30 ngày | Kênh điều phối | Mã cảnh báo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Page khẩn cấp (`SEV-1`)** | **14,4x** | `5 phút` và `1 giờ` | Tiêu hao **2%** ngân sách trong 1 giờ | PagerDuty trực tiếp (SLA 5 phút) | `OBS-SLO-501` |
| **Page mức cao (`SEV-2`)** | **6,0x** | `30 phút` và `6 giờ` | Tiêu hao **5%** ngân sách trong 6 giờ | PagerDuty trực tiếp (SLA 15 phút) | `OBS-SLO-502` |
| **Cảnh báo Ticket (`SEV-3`)** | **3,0x** | `2 giờ` và `24 giờ` | Tiêu hao **10%** ngân sách trong 1 ngày | Tự động tạo Jira + Slack đội sở hữu | `OBS-SLO-503` |
| **Cảnh báo chậm (`Info`)** | **1,0x** | `6 giờ` và `72 giờ` | Có nguy cơ cạn ngân sách cuối chu kỳ 30 ngày | Báo cáo tổng hợp Slack hàng ngày | `OBS-SLO-504` |

### 5.3 Đóng băng tính năng khi cạn Error Budget

Khi dịch vụ Tier-1 tiêu hao vượt **100% ngân sách lỗi 30 ngày** (khả dụng dưới `99,9%`), đội sở hữu phải chuyển ưu tiên sprint sang hạng mục ổn định hệ thống (sửa lỗi gốc postmortem, tối ưu truy vấn, bổ sung kiểm thử) và tạm dừng triển khai tính năng rủi ro cao cho đến khi tốc độ đốt lỗi dưới `1,0x` trong 7 ngày liên tiếp.

## 6. Yêu cầu Runbook và Vệ sinh cảnh báo

Mọi quy tắc PrometheusRule phát cảnh báo PagerDuty (`OBS-SLO-501`, `OBS-SLO-502`) bắt buộc khai báo `annotations.runbook_url` trỏ tới tài liệu xử lý trong `runbooks/`. Cảnh báo thiếu runbook hoặc phát sinh trên 2 cảnh báo giả (false positive) trong một ca trực 7 ngày sẽ bị đánh dấu vi phạm (`INC-NOISE-210`) và phải hiệu chỉnh trong phiên Reliability Review hàng tuần.
````

---

## 12. `ENG-SEC-001_v1`

- **Item ID:** `ENG-SEC-001_v1` ([ENG-SEC-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-SEC-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `23c26c0c8d46cdd7cb0a8ee00e1b42b90b2668ba9e75015cacb628db0b8b75f8`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Quy chuẩn bảo mật ứng dụng và phản ứng sự cố bảo mật (engineering).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: ENG-SEC-001
title: "Engineering Security Incident Escalation and Vulnerability SLA Playbook"
language: en
group_slugs: ["engineering"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# ENG-SEC-001: Engineering Security Incident Escalation and Vulnerability SLA Playbook

**Document Code:** ENG-SEC-001  
**Owner:** Application Security (AppSec) & Infrastructure Security Engineering (EKA Tech)  
**Scope:** All production and staging software repositories, container base images, Kubernetes clusters, cloud IAM identities, CI/CD runners, and third-party open-source dependencies maintained by EKA Tech Engineering.  
**Related Policies:** GEN-IT-001 (General Corporate IT Acceptable Use and Endpoint Security Policy), ENG-INC-004 (Incident Response and On-Call Playbook), ENG-DEP-002 (Production Deployment and Release Runbook), ENG-AI-001 (AI Model Usage and Data Protection Policy).

## 1. Purpose and Distinction from Corporate IT Policy

This playbook defines the technical vulnerability remediation Service Level Agreements (SLAs), secret leak containment windows, CVE triage tooling, and security incident escalation workflows specifically for **EKA Tech engineering infrastructure and software supply chains**.

Whereas `GEN-IT-001` covers corporate employee laptops, phishing reporting, Wi-Fi usage, and physical badge security for all staff, `ENG-SEC-001` governs server-side codebases, cloud secrets, container vulnerabilities, API authentication flaws, and multi-tenant ACL boundary breaches. Any security event touching production workloads, source code repositories, or customer knowledge corpora MUST follow `ENG-SEC-001` rather than generic IT helpdesk tickets.

## 2. Vulnerability Remediation SLAs (CVSS v3.1)

Vulnerabilities discovered via automated SCA/container scanners (Trivy, Dependabot, Snyk), SAST pipelines (Semgrep), external penetration tests, or responsible disclosure reports are scored using **CVSS v3.1 Base Score** adjusted by AppSec exploitability context (e.g., internet-facing ingress vs. isolated batch worker).

### 2.1 Mandatory Patching SLA Matrix

| Severity Tier | CVSS v3.1 Score Range | Remediation SLA (Production) | CI / Merge Gate Action | Escalation Code |
| :--- | :--- | :--- | :--- | :--- |
| **Critical** | **CVSS >= 9.0** (or active zero-day KEV) | Patch & deploy within **24 hours** | Immediate merge block + emergency hotfix | `SEC-VULN-901` |
| **High** | **CVSS 7.0 – 8.9** | Patch & deploy within **7 days** | Block new feature merges after day 5 | `SEC-VULN-701` |
| **Medium** | **CVSS 4.0 – 6.9** | Patch & deploy within **30 days** | Jira ticket auto-assigned to service owner | `SEC-VULN-401` |
| **Low** | **CVSS 0.1 – 3.9** | Patch within **90 days** (best effort) | Batched in quarterly dependency hygiene | `SEC-VULN-101` |
| **Secret Leak** | Any exposed API key, DB password, or private key | Revoke & rotate within **1 hour** | Auto-block commit + immediate PagerDuty | `SEC-LEAK-001` |

### 2.2 SLA Clock Start and Compensating Controls

The remediation clock begins the moment a confirmed finding is recorded in the EKA Vulnerability Registry (`vuln.internal.eka.tech`), not when a sprint planning meeting occurs.

If an upstream vendor has not released an official patch for a **Critical (`CVSS >= 9.0`)** vulnerability within the **24-hour** window, the owning squad and AppSec must deploy a verified compensating control within 24 hours—such as an Envoy WAF virtual patch rule, disabling the vulnerable endpoint or parser codec, or isolating network egress—and record a time-bound waiver signed by the Head of Security (maximum 7 days before mandatory re-review).

## 3. Secret Leak Response and 1-Hour Rotation Mandate

Exposed credentials represent an immediate breach risk because automated scraping bots harvest leaked keys from public registries, logs, and CI artifacts within minutes.

### 3.1 What Constitutes a Secret Leak (`SEC-LEAK-001`)

A secret leak occurs whenever any sensitive authentication material appears outside HashiCorp Vault or an authorized encrypted secret manager, including:

- Hardcoded AWS IAM keys, PostgreSQL connection strings with passwords, JWT signing keys, LLM provider API keys, or OAuth client secrets committed to any Git branch (even private repositories or staging branches).
- Unredacted Bearer tokens, session cookies, or API keys printed to stdout/Loki logs (`ENG-OBS-001`) or pasted into Jira comments, Slack threads, or public AI assistants (`ENG-AI-001`).
- Container images baking `.env` files or TLS private keys into immutable OCI layers.

### 3.2 Mandatory 1-Hour Containment and Rotation Procedure

Upon detection by `gitleaks`, GitHub Secret Scanning, or manual report, the owning squad and Security On-Call MUST complete full revocation and credential rotation within **1 hour** (`SEC-LEAK-001`):

1. **Immediate Revocation (T+0 to T+15 min):** Revoke or disable the exposed credential at the issuing authority (AWS IAM, PostgreSQL `ALTER ROLE`, Vault dynamic lease revoke, or external API console) BEFORE attempting to clean Git history. Deleting a commit never invalidates a leaked secret.
2. **Generate and Deploy Replacement Secret (T+15 to T+40 min):** Issue a fresh high-entropy credential directly into HashiCorp Vault (`vault kv put secret/prod/<service>/<key>`) and trigger External Secrets sync + rolling pod restart:
   ```bash
   eka-sec rotate \
     --env production \
     --secret-path "prod/rag-api/openai-key" \
     --incident-id "$SEC_INC_ID" \
     --verify-pods
   ```
3. **Audit Access Logs for Abuse (T+40 to T+60 min):** Query CloudTrail, PostgreSQL audit logs, or third-party billing/API access logs from leak timestamp to revocation timestamp to determine whether unauthorized usage occurred.
4. **History Purge and Post-Incident Check:** If committed to a Git branch, rewrite or prune the branch after revocation (`git filter-repo`) and verify `gitleaks` passes cleanly across the repository.

## 4. Engineering Security Incident Escalation Workflow

Security incidents require tighter confidentiality and forensic preservation than ordinary availability outages under `ENG-INC-004`.

### 4.1 Classification of Security Incidents

| Security Tier | Examples | Primary Channel | Notification Window |
| :--- | :--- | :--- | :--- |
| **SEC-1 (Critical)** | Active production intrusion, cross-tenant ACL bypass exposing confidential docs, RCE exploit, production KMS compromise | Private `#sec-inc-YYYYMMDD-<id>` (restricted ACL) | Immediate (<5 min) to AppSec On-Call, CISO/Head of Security, VP Eng |
| **SEC-2 (High)** | Production secret leak (`SEC-LEAK-001`), unexploited Critical CVE (`CVSS >= 9.0`) on internet-facing ingress, CI runner compromise | Private `#sec-inc-YYYYMMDD-<id>` | Within 15 min to AppSec On-Call + Service Owner |
| **SEC-3 (Moderate)** | Staging-only credential leak, blocked brute-force attempt, non-exploitable High CVE | `#eng-appsec-triage` | Within 4 business hours |

### 4.2 Escalation and Forensic Preservation Rules

When an engineer suspects a `SEC-1` or `SEC-2` event:

1. **Do NOT post exploit payloads, leaked tokens, or victim tenant filenames in public Slack channels** (`#general`, `#eng-prod-releases`, or open `#inc-*` rooms). Use the CLI to create a restricted security room:
   ```bash
   eka-sec escalate \
     --tier SEC-1 \
     --service auth-gateway \
     --summary "Suspected JWT claim bypass on group_slugs filter"
   ```
2. **Preserve Volatile Evidence First:** Before terminating compromised pods or rotating infected worker nodes, cordon the node (`kubectl cordon`) and capture memory/filesystem snapshots to the immutable forensics S3 bucket (`eka-sec-forensics-locked`) so root-cause timeline reconstruction remains intact.
3. **Contain Blast Radius:** Revoke compromised OAuth refresh families, apply emergency Envoy IP/JWT deny policies, or take the affected tenant API offline under joint authorization of the Security Incident Commander and VP of Engineering.

## 5. Automated Supply Chain Scanning and Triage CLI

All container images and Python/Node lockfiles are scanned continuously at three checkpoints: pull request CI (`ENG-GIT-001`), nightly registry re-scans against freshly published NVD/GHSA advisories, and runtime Kubernetes cluster admission.

Engineers can inspect open vulnerabilities and SLA countdowns for their squad's services using:

```bash
eka-sec vuln list \
  --owner-squad retrieval-core \
  --min-severity MEDIUM \
  --sort sla-remaining
```

If a scanner flags a false positive (for example, a vulnerable function inside a transitive library that is never imported or reachable at runtime), the service owner must submit a signed VEX (Vulnerability Exploitability eXchange) justification PR in `.security/vex.json`. VEX suppressions expire automatically after 60 days and require explicit AppSec engineer approval (`SEC-VEX-202`).

## 6. Compliance, Metrics, and Exception Governance

AppSec tracks SLA compliance weekly across all squads. Any squad carrying an overdue **Critical (24h)** or **High (7-day)** vulnerability or an unrotated secret past **1 hour** enters automatic feature-deployment freeze in `ENG-DEP-002` until remediation deploys to production. Quarterly compliance summaries are supplied to external SOC 2 and ISO 27001 auditors.
````

---

## 13. `FIN-INV-001_v1`

- **Item ID:** `FIN-INV-001_v1` ([FIN-INV-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-INV-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `af739ac1f28b0b111d6c1c1e542b032a6099d64c2b57a074f94f40fe700c2b17`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Quy trình kiểm tra hóa đơn, đối soát 3 bên và thanh toán nhà cung cấp (finance).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-INV-001
title: "Quy trình xuất hóa đơn điện tử và đối soát công nợ khách hàng"
language: vi
group_slugs: ["finance"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Quy trình xuất hóa đơn điện tử và đối soát công nợ khách hàng

**Mã tài liệu:** FIN-INV-001  
**Phiên bản:** 1.0  
**Ngày hiệu lực:** 01/01/2026  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán (Bộ phận Công nợ Phải thu – AR), EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

## 1. Mục đích, phạm vi và cơ sở áp dụng

### 1.1 Mục đích ban hành
Quy trình này chuẩn hóa nghiệp vụ lập và phát hành hóa đơn giá trị gia tăng (GTGT) điện tử, quản lý điều khoản thanh toán chuẩn Net-30, nhắc nợ tự động, tính phạt chậm thanh toán và đối soát công nợ khách hàng tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Mục tiêu nhằm ghi nhận doanh thu đúng kỳ kế toán, rút ngắn chu kỳ thu hồi tiền (DSO) và ngăn ngừa rủi ro nợ xấu phát sinh.

### 1.2 Phạm vi áp dụng
Quy định áp dụng bắt buộc cho Bộ phận Kế toán Công nợ Phải thu (AR), Kế toán thuế, Đội ngũ Kinh doanh (AE/AM), Bộ phận Triển khai và Pháp chế trong toàn bộ giao dịch cung cấp bản quyền phần mềm, dịch vụ đám mây, tư vấn kỹ thuật và bảo trì cho khách hàng trong nước và quốc tế. Hoạt động phát hành hóa đơn tuân thủ quy định về hóa đơn điện tử có mã cơ quan thuế và Chuẩn mực Kế toán Việt Nam (VAS 14).

## 2. Quy trình lập và phát hành hóa đơn điện tử

### 2.1 Điều kiện kích hoạt xuất hóa đơn
Kế toán AR chỉ khởi tạo hóa đơn điện tử khi nhận đủ bộ hồ sơ hợp lệ đồng bộ từ hệ thống CRM sang ERP, bao gồm: Hợp đồng khung (MSA) hoặc Đơn đặt hàng (PO) đã ký hợp lệ; Biên bản nghiệm thu bàn giao (UAT Sign-off) đối với dự án theo mốc hoặc Báo cáo sử dụng định kỳ đối với hợp đồng SaaS; và thông tin pháp nhân xuất hóa đơn đã xác thực (tên công ty, mã số thuế đang hoạt động, địa chỉ đăng ký thuế và email nhận hóa đơn).

### 2.2 Kiểm tra, ký số và xử lý sai sót hóa đơn
Trong vòng 02 ngày làm việc từ khi nhận đủ hồ sơ, Kế toán AR lập hóa đơn nháp kiểm tra đơn giá và thuế suất GTGT (0% cho xuất khẩu đủ điều kiện, không chịu thuế cho phần mềm ưu đãi hoặc 8%–10% cho dịch vụ vận hành, tư vấn). Kế toán thuế rà soát, ký số doanh nghiệp (HSM) và gửi cổng cơ quan thuế cấp mã xác thực trong ngày, sau đó tự động gửi tệp PDF và XML tới khách hàng đồng thời ghi nhận công nợ trên tài khoản 131.

Nếu phát hiện sai sót sau khi phát hành: trường hợp chỉ sai tên hoặc địa chỉ nhưng đúng mã số thuế và số tiền, lập thông báo sai sót (Mẫu 04/SS-HĐĐT) gửi cơ quan thuế; trường hợp sai mã số thuế, số tiền hoặc thuế suất, hai bên lập Biên bản thỏa thuận và EKA Tech phát hành hóa đơn điều chỉnh hoặc thay thế trong vòng 03 ngày làm việc.

## 3. Kỳ thanh toán chuẩn Net-30 và quy trình nhắc nợ tự động

### 3.1 Điều khoản thanh toán chuẩn Net-30
Toàn bộ hóa đơn thương mại do EKA Tech phát hành áp dụng **kỳ thanh toán chuẩn Net-30**, yêu cầu khách hàng thanh toán đủ 100% giá trị hóa đơn trong vòng **30 ngày lịch** kể từ ngày phát hành hóa đơn điện tử hợp lệ. Ngày đến hạn được ghi rõ trên tiêu đề hóa đơn và theo dõi tự động trên hệ thống ERP. Đối với hợp đồng trên 2.000.000.000 VND hoặc khách hàng mới thành lập dưới 12 tháng, Phòng Tài chính có quyền yêu cầu đặt cọc 30%–50%. Mọi đề nghị kéo dài kỳ thanh toán sang Net-45 hoặc Net-60 phải được Giám đốc Tài chính (CFO) phê duyệt trước bằng văn bản.

### 3.2 Lộ trình nhắc nợ tự động ngày +7, +15, +30 và bảng leo thang
Hệ thống ERP gửi email nhắc lịch thân thiện trước 05 ngày đến hạn, sau đó tự động kích hoạt quy trình **nhắc nợ tự động vào các mốc ngày +7, +15 và +30** sau ngày đến hạn nếu chưa ghi nhận khoản thanh toán khớp số hóa đơn:

| Mốc so với ngày đến hạn | Hành động hệ thống & Phụ trách | Kênh thông báo & Người nhận | Biện pháp kiểm soát thương mại |
|---|---|---|---|
| Ngày -5 (Trước hạn 5 ngày) | Nhắc lịch tự động trên ERP | Email tới Kế toán khách hàng | Gửi lại PDF/XML hóa đơn và số tài khoản |
| Ngày +7 (Quá hạn 7 ngày) | Nhắc nợ tự động đợt 1 (AR) | Email tự động tới Kế toán khách hàng | Đề nghị xác nhận lịch chuyển khoản |
| Ngày +15 (Quá hạn 15 ngày) | Nhắc nợ tự động đợt 2 (AR + AM) | Email tự động CC Account Manager & Trưởng phòng Kinh doanh | AM liên hệ điện thoại trực tiếp làm rõ vướng mắc |
| Ngày +30 (Quá hạn 30 ngày) | Nhắc nợ tự động đợt 3 & Thư cảnh báo | Công văn điện tử tới CFO khách hàng | Tạm dừng cấp thêm tài khoản/mở rộng dịch vụ |
| Sau ngày +45 (Quá hạn > 45 ngày) | Kích hoạt phạt chậm trả & Chuyển Pháp chế | Bảng tính lãi phạt và thư yêu cầu thanh toán | Tính phạt 0,05%/ngày; xem xét tạm ngừng dịch vụ |

### 3.3 Chính sách phạt chậm thanh toán 0,05%/ngày sau 45 ngày
Nhằm bảo đảm kỷ luật dòng tiền, EKA Tech áp dụng phạt chậm thanh toán 0,05%/ngày (tương đương 18,25%/năm) tính trên số dư quá hạn chưa thanh toán đối với các hóa đơn quá hạn sau 45 ngày kể từ ngày đến hạn (tính từ ngày quá hạn thứ 46 đến ngày tiền thực tế ghi có tại tài khoản EKA Tech). Kế toán trưởng phát hành bảng kê tiền phạt vào cuối mỗi tháng. Việc miễn hoặc giảm tiền phạt chậm thanh toán vì lý do khách quan chỉ có hiệu lực khi có văn bản phê duyệt của CFO.

## 4. Gạch nợ, đối soát công nợ và trích lập dự phòng

### 4.1 Hạch toán thu tiền và đối soát cuối tháng
Vào 10 giờ và 16 giờ mỗi ngày làm việc, Kế toán AR tải sao kê ngân hàng VND và USD để gạch nợ theo đúng số hóa đơn. Khoản tiền thiếu nội dung tham chiếu được tạm treo trên tài khoản Tiền chưa định danh (Unapplied Cash) và xác minh trong vòng 02 ngày làm việc.

Chậm nhất ngày làm việc thứ 03 của tháng kế tiếp, Kế toán AR gửi Thư xác nhận đối soát công nợ (Statement of Account) cho toàn bộ khách hàng còn số dư và lập Báo cáo Tuổi nợ (AR Aging Report) phân theo nhóm Trong hạn, Quá hạn 1–30 ngày, 31–60 ngày, 61–90 ngày và trên 90 ngày trình CFO và Giám đốc Kinh doanh.

### 4.2 Trích lập dự phòng nợ xấu và lưu trữ chứng từ
Cuối mỗi quý, Phòng Tài chính trích lập dự phòng nợ phải thu khó đòi theo quy định: 30% cho nợ quá hạn từ 06 tháng đến dưới 01 năm, 50% từ 01 đến dưới 02 năm, 70% từ 02 đến dưới 03 năm và 100% cho nợ quá hạn từ 03 năm trở lên. Mọi biện pháp tạm ngừng dịch vụ với khách hàng quá hạn trên 45 ngày phải được Phòng Pháp chế rà soát điều khoản báo trước trong hợp đồng. Toàn bộ hóa đơn XML/PDF, nhật ký nhắc nợ ngày +7/+15/+30 và biên bản đối soát được lưu trữ tối thiểu 10 năm theo chính sách kế toán EKA Tech.
````

---

## 14. `GEN-OFC-001_v1`

- **Item ID:** `GEN-OFC-001_v1` ([GEN-OFC-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-OFC-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: txt`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `51bcaa441ba9cdc89a56a5980d03260bd19f2938b95e85dc3f636c6cfc0c70ff`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Nội quy văn phòng, an toàn lao động và tiếp đón khách (all).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-OFC-001
title: "Nội quy văn phòng, đặt phòng họp và thẻ ra vào"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2026-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Nội quy văn phòng, đặt phòng họp và thẻ ra vào

Mã tài liệu: `GEN-OFC-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2026` | Đơn vị ban hành: Phòng Hành chính & Cơ sở Vật chất (Workplace Ops) | Phạm vi: Toàn thể nhân sự, cộng tác viên và khách tại trụ sở TP.HCM và chi nhánh Hà Nội.

## 1. Giờ hoạt động văn phòng và khu vực hạn chế

### 1.1 Giờ vận hành chuẩn và đăng ký ngoài giờ

Văn phòng EKA Tech mở cửa từ 07:30 đến 20:00 (Thứ Hai – Thứ Sáu). Nhân sự cần làm việc sau 20:00 hoặc cuối tuần phải gửi biểu mẫu `OFC-AFTERHOURS` trên `EKA-Office` trước ít nhất 04 giờ để kích hoạt quyền cửa và điều hòa cục bộ. Phòng máy chủ (`Server Room — B01`), tủ mạng tầng và kho hồ sơ nhân sự là khu vực hạn chế, chỉ mở quyền thẻ cho nhân sự được Trưởng bộ phận IT hoặc HR phê duyệt.

## 2. Quy định sử dụng thẻ ra vào (Thẻ từ RFID)

### 2.1 Nghĩa vụ đeo thẻ và nguyên tắc an ninh cửa

Mỗi nhân sự được cấp 01 thẻ từ RFID in ảnh, họ tên và mã nhân viên (`NV-EKA-XXXX`) vào ngày nhận việc.

- Nhân sự bắt buộc đeo thẻ ở vị trí dễ nhìn thấy suốt thời gian làm việc tại văn phòng.
- Tự quẹt thẻ cá nhân mỗi lần qua cửa kiểm soát; nghiêm cấm đi nối đuôi (Tailgating), mượn thẻ, cho mượn thẻ hoặc chấm công hộ. Gian lận thẻ là vi phạm kỷ luật nghiêm trọng theo `GEN-HBK-001`.

### 2.2 Quên thẻ, hỏng thẻ và phí cấp lại thẻ mất

1. **Quên thẻ**: Xuất trình CCCD hoặc định danh `EKA-HR` tại Lễ tân để mượn thẻ tạm (`TEMP-ACCESS`) và trả trong cùng ngày (không trả trong 24 giờ sẽ bị khóa thẻ và ghi nhận nhắc nhở).
2. **Hỏng thẻ kỹ thuật**: Phòng Hành chính kiểm tra và đổi miễn phí trong 01 ngày làm việc.
3. **Mất thẻ**: Báo ngay Lễ tân hoặc gửi phiếu trên `EKA-Office` trong vòng **02 giờ** để vô hiệu hóa thẻ cũ. Lần mất đầu tiên được cấp lại miễn phí; từ **lần mất thứ 02 trở đi**, nhân sự đóng phí cấp lại là **150.000 VND/lần** (khấu trừ vào kỳ lương gần nhất).

## 3. Quy trình đón tiếp khách đến thăm

### 3.1 Đăng ký trước 24 giờ và bảo lãnh khách

- Nhân viên mời khách (Host) đăng ký thông tin khách trên cổng `EKA-Visitor` **trước tối thiểu 24 giờ** (họ tên, đơn vị, mục đích, khung giờ, phòng họp). Ứng viên phỏng vấn do Bộ phận Tuyển dụng đăng ký tập trung.
- Khi đến Lễ tân, khách xuất trình CCCD/Hộ chiếu, ký thỏa thuận bảo mật điện tử (`Visitor NDA`) và đeo thẻ `VISITOR` suốt thời gian lưu lại.
- Nhân viên mời khách trực tiếp đón khách tại Lễ tân, đi kèm trong toàn bộ quá trình di chuyển tại văn phòng và tiễn khách trả thẻ khi kết thúc. Khách chỉ kết nối Wi-Fi cô lập `EKA-Guest`, tuyệt đối không tự di chuyển vào khu làm việc khối Kỹ thuật khi không có người bảo lãnh.

## 4. Quy định đặt và sử dụng phòng họp

### 4.1 Quy tắc đặt phòng và tự động hủy sau 15 phút

Toàn bộ phòng họp (14 phòng tại TP.HCM, sức chứa 04–30 người; 08 phòng tại Hà Nội, sức chứa 04–20 người) được quản lý qua `Google Calendar` đồng bộ màn hình cảm ứng `EKA-Room` trước cửa phòng.

- Chọn đúng quy mô phòng theo số người thực tế (phòng nhỏ 02–04 người, phòng vừa 06–10 người, phòng lớn 12–30 người).
- **Quy tắc Check-in và tự động giải phóng phòng**: Người đặt phòng hoặc thành viên tham dự bắt buộc bấm **Check-in** trên màn hình `EKA-Room` trong vòng **15 phút** kể từ giờ bắt đầu cuộc họp. Sau **15 phút** không check-in, hệ thống tự động hủy lịch và giải phóng phòng họp cho nhóm khác sử dụng ngay lập tức.
- **Giới hạn đặt phòng lớn**: Phòng họp trên 12 người (`Saigon Hall`, `Hanoi Summit`) chỉ được đặt tối đa **03 giờ liên tục** mỗi phiên; hội thảo nửa ngày hoặc cả ngày cần duyệt trước 03 ngày làm việc qua `EKA-Office`. Không đặt lịch lặp (Recurring) quá 60 ngày dương lịch.
- Trước khi rời phòng, thu dọn ly nước, xếp ghế gọn, xóa bảng trắng (trừ khi ghi `DO NOT ERASE` tối đa 24 giờ), không mang đồ ăn nặng mùi và không rút cáp thiết bị hội nghị cố định.

## 5. Quy định giữ xe, vệ sinh chung và Pantry

### 5.1 Gửi xe tầng hầm và trợ cấp phí gửi xe

Nhân sự gửi xe tại tầng hầm B1–B2 theo thẻ xe đăng ký biển số trên `EKA-Office`, tuân thủ tốc độ tối đa 10 km/h và không để laptop công ty trong cốp xe.

- Công ty chi trả **trợ cấp phí gửi xe máy cố định 200.000 VND/tháng** cho toàn thể nhân sự toàn thời gian (gộp vào kỳ lương hằng tháng, áp dụng cho cả nhân sự đi xe máy lẫn phương tiện công cộng).
- Cấp Giám đốc khối (VP) trở lên gửi ô tô được hỗ trợ 50% phí tháng theo hóa đơn tòa nhà, tối đa 1.200.000 VND/tháng; các cấp khác tự thanh toán phí ô tô.

### 5.2 Quy tắc Clean Desk và khu vực Pantry

Cuối ngày làm việc, cất tài liệu mật vào tủ khóa, không dán mật khẩu lên màn hình và phân loại rác đúng quy định. Ăn trưa tại khu Pantry chung, không mang đồ ăn nặng mùi vào khu bàn làm việc. Đồ ăn cất tủ lạnh bắt buộc dán nhãn tên và ngày; Phòng Hành chính tổng vệ sinh tủ lạnh và loại bỏ đồ không nhãn hoặc quá hạn vào 17:30 mỗi Thứ Sáu.

## 6. An toàn Phòng cháy Chữa cháy (PCCC) và sơ tán khẩn cấp

### 6.1 Các quy định phòng ngừa cháy nổ bắt buộc

- **Cấm hút thuốc tuyệt đối**: Cấm hút thuốc lá truyền thống và thuốc lá điện tử (vape/pod) trong toàn bộ văn phòng, hành lang, nhà vệ sinh và cầu thang bộ; chỉ hút tại khu quy định ngoài trời tầng trệt.
- **Cấm thiết bị gia nhiệt cá nhân**: Không dùng ấm siêu tốc cá nhân, bếp điện mini, lò nướng, đèn sưởi tại bàn làm việc; nghiêm cấm câu nối ổ điện quá tải (Daisy-chaining) hoặc sạc pin xe điện trong văn phòng.
- **Thông thoáng lối thoát hiểm**: Không đặt thùng hàng, vali hay ghế chắn cửa thoát hiểm, hộp vòi chữa cháy và bình cứu hỏa.

### 6.2 Diễn tập PCCC và quy trình thoát nạn

Công ty tổ chức **diễn tập PCCC và thoát nạn định kỳ 02 lần/năm** (quý II và quý IV); toàn thể nhân sự tại văn phòng bắt buộc tham gia theo điều phối của Floor Warden (áo phản quang cam). Khi có báo cháy: giữ bình tĩnh, dừng công việc ngay, di chuyển theo biển `EXIT` xuống cầu thang bộ gần nhất (**tuyệt đối không dùng thang máy**), tập trung tại `Assembly Point A` sân trước tòa nhà để điểm danh theo `EKA-Time` và chỉ quay lại khi có lệnh an toàn chính thức.
````

---

## 15. `MGT-KPI-001_v1`

- **Item ID:** `MGT-KPI-001_v1` ([MGT-KPI-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-KPI-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `f2b912d83049c3036fc5f48c2072d4eff4b7e93bbbcb58d8b9927f64f2bea2eb`
- **Tóm tắt thay đổi nghiệp vụ / Diff ngắn:** Khung quản trị OKR/KPI cấp quản lý (management).
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-KPI-001
title: "Hệ thống chỉ số điều hành cấp công ty và báo cáo Hội đồng quản trị"
language: vi
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Hệ thống chỉ số điều hành cấp công ty và báo cáo Hội đồng quản trị

**Mã tài liệu:** `MGT-KPI-001` | **Phiên bản:** 1.0 | **Ngày hiệu lực:** 01/01/2026 | **Đơn vị ban hành:** Giám đốc Tài chính (CFO) & Văn phòng Chiến lược | **Nhóm quyền:** `management`

## 1. Mục đích và nguyên tắc thống nhất dữ liệu điều hành

Tài liệu này ban hành bộ định nghĩa chuẩn hóa cho Hệ thống chỉ số điều hành cấp công ty (Corporate Executive KPIs), các mục tiêu tài chính năm 2026 và quy trình phát hành bộ tài liệu họp Hội đồng quản trị (Board Pack) tại Công ty Công nghệ EKA Tech. Mục tiêu là duy trì một nguồn dữ liệu sự thật duy nhất (Single Source of Truth) giữa Ban Điều hành và Hội đồng quản trị, tránh sai lệch công thức giữa các khối chức năng.

Mọi số liệu trình bày trong báo cáo Hội đồng quản trị, báo cáo nhà đầu tư và chấm điểm OKR quý đều phải tuân thủ định nghĩa tại tài liệu này. Mọi thay đổi phương pháp ghi nhận doanh thu định kỳ (ARR), giá vốn dịch vụ (COGS) hoặc tỷ lệ giữ chân khách hàng bắt buộc có phê duyệt bằng văn bản của CFO và Ủy ban Kiểm toán.

### 1.1 Nguyên tắc kiểm soát chất lượng số liệu

1. **Đối soát từ hệ thống lõi:** Toàn bộ chỉ số ARR, Net Revenue Retention (NRR), Gross Margin và dòng tiền được kết xuất trực tiếp từ hệ thống kế toán ERP và CRM đã khóa sổ kỳ.
2. **Tính nhất quán chuỗi thời gian:** Nếu điều chỉnh phân bổ chi phí hạ tầng AI vào giá vốn, phòng Tài chính phải trình bày song song số cũ và số mới trong tối thiểu hai quý để bảo đảm khả năng so sánh.
3. **Tách bạch số thực hiện và dự báo:** Báo cáo phải phân biệt rõ số đã khóa sổ (Actual), dự báo quý hiện tại (Forecast) và kế hoạch năm (Budget).
4. **Giải trình độ lệch trên 5%:** Mọi chỉ số cấp công ty lệch vượt quá 5% so với kế hoạch quý đều phải kèm phân tích nguyên nhân gốc rễ và kế hoạch khắc phục gắn tên người phụ trách.

## 2. Danh mục chỉ số điều hành cấp công ty năm 2026

EKA Tech quản trị điều hành thông qua bảy chỉ số cốt lõi bao quát bốn khía cạnh: tăng trưởng doanh thu, hiệu quả biên lợi nhuận, khả năng giữ chân và mở rộng khách hàng, cùng an toàn dòng tiền và vận hành.

### 2.1 Bảng chuẩn hóa công thức và ngưỡng mục tiêu

| Mã KPI | Chỉ số điều hành | Công thức tính chuẩn | Mục tiêu 2026 | Cảnh báo (Amber / Red) | Chủ sở hữu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| KPI-01 | Tăng trưởng ARR (YoY) | (ARR cuối kỳ − ARR cùng kỳ năm trước) / ARR cùng kỳ năm trước | >= 45% YoY | Amber < 42% / Red < 38% | CRO & CFO |
| KPI-02 | Tỷ lệ giữ chân doanh thu ròng (NRR) | (ARR đầu kỳ + Expansion − Contraction − Churn) / ARR đầu kỳ | >= 115% | Amber < 112% / Red < 108% | VP CS & CFO |
| KPI-03 | Tỷ lệ giữ chân doanh thu gộp (GRR) | (ARR đầu kỳ − Contraction − Churn) / ARR đầu kỳ (tối đa 100%) | >= 92% | Amber < 90% / Red < 88% | VP CS |
| KPI-04 | Biên lợi nhuận gộp (Gross Margin) | (Doanh thu thuần − Giá vốn Cloud, AI API & Vận hành) / Doanh thu thuần | 72% | Amber < 69% / Red < 66% | CFO & CTO |
| KPI-05 | Thời gian hoàn vốn CAC Payback | Chi phí Sales & Marketing quý trước / (Net New MRR × Gross Margin) | <= 16 tháng | Amber > 18 / Red > 22 tháng | CFO & CRO |
| KPI-06 | Thời gian duy trì tiền mặt (Runway) | Tiền & tương đương tiền / Mức tiêu tiền ròng bình quân 3 tháng | >= 24 tháng | Amber < 18 / Red < 12 tháng | CFO |
| KPI-07 | Độ khả dụng & An toàn ACL | Tỷ lệ uptime cụm Production & số sự cố rò rỉ phân quyền ACL | >= 99.95%; 0 lỗi ACL | Amber < 99.9% / Red >= 1 lỗi ACL | CTO & CISO |

### 2.2 Hướng dẫn chuyên sâu đối với NRR và Gross Margin

Chỉ số **Net Revenue Retention (NRR)** với mục tiêu đạt **>= 115%** phản ánh sức khỏe mở rộng doanh thu trên tập khách hàng hiện hữu trong chu kỳ 12 tháng. Doanh thu mở rộng hợp lệ gồm tăng số lượng tài khoản sử dụng, bán thêm mô-đun Nền tảng AI và mở rộng sang đơn vị thành viên. Doanh thu dịch vụ triển khai một lần không được tính vào ARR hay NRR.

Chỉ số **Biên lợi nhuận gộp (Gross Margin)** đặt **mục tiêu 72%** cho năm tài chính 2026. Giá vốn dịch vụ (COGS) hạch toán đầy đủ chi phí hạ tầng đám mây và lưu trữ vector, chi phí gọi API mô hình ngôn ngữ và embedding, bản quyền giám sát hệ thống sản xuất, chi phí nhân sự SRE và hỗ trợ kỹ thuật trực tiếp, cùng khấu hao phần mềm thương mại hóa. Khi Gross Margin giảm xuống dưới 69% trong một tháng bất kỳ, CTO và CFO kích hoạt ngay kế hoạch tối ưu bộ nhớ đệm ngữ nghĩa và phân tầng định tuyến mô hình AI.

## 3. Quy trình lập và phát hành tài liệu Hội đồng quản trị (Board Pack)

Hội đồng quản trị EKA Tech họp định kỳ bốn lần mỗi năm (tháng 1, 4, 7 và 10) và một phiên phê duyệt ngân sách vào tháng 12. Kỷ luật gửi tài liệu sớm giúp các thành viên HĐQT nghiên cứu trước số liệu và tập trung thảo luận chiến lược tại phiên họp.

### 3.1 Thời hạn gửi Board Pack trước tối thiểu 5 ngày làm việc

Toàn bộ bộ tài liệu họp Hội đồng quản trị (Board Pack) hoàn chỉnh bắt buộc phải được tải lên Cổng quản trị mã hóa (Encrypted Board Portal) và gửi thông báo tới tất cả thành viên HĐQT **trước tối thiểu 5 ngày làm việc** so với ngày họp chính thức. Mọi cập nhật phát sinh sau thời điểm này chỉ được phát hành dưới dạng phụ lục đính chính không quá 2 trang có chữ ký duyệt của Tổng Giám đốc.

| Mốc tiến độ | Thời điểm (trước ngày họp — T) | Đơn vị phụ trách | Đầu ra bắt buộc |
| :--- | :--- | :--- | :--- |
| Khóa sổ kế toán và chốt số KPI | T − 12 ngày làm việc | Kế toán & FP&A | Bảng số liệu ARR, NRR (>= 115%), Gross Margin (72%) đã kiểm duyệt |
| Tổng hợp báo cáo khối chức năng | T − 10 ngày làm việc | CRO, CPO, CTO, CISO | Dự thảo tình hình kinh doanh, APAC, sản phẩm AI và rủi ro |
| Rà soát nội bộ Ban Điều hành | T − 7 ngày làm việc | CEO, CFO & Chiến lược | Đối chiếu chéo số liệu, thống nhất thông điệp và câu hỏi Q&A |
| Phê duyệt bản cuối & gắn nhãn mật | T − 6 ngày làm việc | CEO & Pháp chế | Bản PDF hoàn chỉnh gắn nhãn `Restricted` kèm watermark định danh |
| Phát hành chính thức Board Pack | Trước tối thiểu 5 ngày làm việc (T − 5) | Thư ký HĐQT & Chiến lược | Đăng tải lên Board Portal và gửi thông báo toàn bộ thành viên HĐQT |

### 3.2 Cấu trúc chuẩn của bộ tài liệu Board Pack

Mỗi bộ Board Pack tối đa 35 trang chính (chưa tính phụ lục tài chính chi tiết), gồm năm phần cố định: (1) Thư điều hành của CEO tóm tắt thành tựu, thách thức và nội dung xin biểu quyết; (2) Bảng tổng hợp KPI điều hành, báo cáo P&L, dòng tiền, đối chiếu NRR (>= 115%) và Gross Margin (72%); (3) Tiến độ thương mại, tỷ lệ gắn kèm Nền tảng AI và mở rộng APAC; (4) Kết quả OKR sản phẩm và kiểm định chất lượng hệ thống AI; (5) Báo cáo Ủy ban Rủi ro hàng tháng, tiến độ chứng nhận ISO 27001 / SOC 2 Type II và các tờ trình phê duyệt của HĐQT.

## 4. Bảo mật tài liệu và trách nhiệm tuân thủ

Toàn bộ Board Pack và bảng tính dữ liệu KPI gốc mang mức phân loại bảo mật `Restricted` theo `MGT-IP-001`. Nghiêm cấm chuyển tiếp Board Pack qua email cá nhân, ứng dụng chat không mã hóa hoặc tải lên công cụ AI công cộng. CFO chịu trách nhiệm về tính chính xác của số liệu KPI; Văn phòng Chiến lược bảo đảm tuân thủ tuyệt đối chu kỳ gửi Board Pack trước tối thiểu 5 ngày làm việc. Chính sách này được rà soát thường niên vào quý IV hàng năm.
````
