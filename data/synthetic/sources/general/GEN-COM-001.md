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
