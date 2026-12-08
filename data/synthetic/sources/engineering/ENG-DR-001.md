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

Every production microservice and data store must register an explicit DR tier in `catalog-info.yaml`. `MGT-BCP-001` governs corporate crisis declaration, coordination, and business recovery, and its Crisis Tiers are assigned independently of the technical Service DR Tiers below (Crisis Tier-1 is not automatically equivalent to Service DR Tier-1). Because the two plans have separate scopes and start events (for DR: `T_disaster` at primary region failure for realized RPO and formal `DR-ACTIVATE` / `T_declare` for RTO; for BCP: formal crisis declaration), compute each plan's absolute deadline from its own start event rather than blindly taking `min(RTO_BCP, RTO_DR)`. Where both plans measure the same service or dataset and the same recovery outcome, satisfy all commitments simultaneously by meeting the earliest applicable deadline; BCP RTO targets never relax technical DR requirements. Recovery budgets are enforced strictly by tier:

| DR Service Tier | Representative EKA Tech Services | RPO Target (Max Data Loss) | RTO Target (Max Downtime) | Replication Topology | DR Verification Cadence |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier-1 (Mission Critical)** | `auth-gateway`, `rag-api`, primary PostgreSQL (`documents`, ACLs, published chunks), Envoy global ingress | **15 minutes** | **1 hour** (`60 minutes`) | Warm standby in `ap-northeast-1` + continuous async WAL shipping (<60s lag) + S3 CRR | **Quarterly game-day drill** (full failover) |
| **Tier-2 (Business Important)** | `doc-parser`, `embed-worker`, `admin-console`, asynchronous ingestion queues, usage billing aggregator | **4 hours** | **8 hours** | Pilot-light cluster + 4-hour snapshot replication + rebuildable stateless workers | **Quarterly game-day drill** (staged recovery) |
| **Tier-3 (Internal / Analytical)** | Internal BI warehouse sync, offline evaluation dashboards, staging synthetic generators | **24 hours** | **48 hours** | Cold backup restore from daily S3 encrypted archive | Semi-annual tabletop & restore check |

### 2.1 Interpreting RPO and RTO Measurements

For Tier-1 PostgreSQL, under 60 seconds is the normal WAL-shipping lag target. Lag above 3 minutes triggers the early warning `DR-LAG-101` for WAL or S3 CRR. The 15-minute RPO is the realized RPO acceptance boundary (aligned with drill pass criteria) measured at failure (`T_disaster`); any stricter operational goal below 15 minutes is an operational target rather than the acceptance boundary.

- **Recovery Point Objective (RPO):** Measured as the elapsed time between the last durable committed transaction replicated safely into `ap-northeast-1` and the exact timestamp of the primary region failure (`T_disaster`). Never use the `DR-ACTIVATE` (`T_declare`) timestamp to recalculate or relax RPO. For **Tier-1 services**, asynchronous WAL shipping plus cross-region S3 replication must keep realized RPO strictly within **15 minutes** (operational alert fires early at 3 minutes lag, code `DR-LAG-101`). For **Tier-2 services**, state checkpointing guarantees maximum loss of **4 hours**.
- **Recovery Time Objective (RTO):** Measured from the formal `DR-ACTIVATE` (`T_declare`) declaration timestamp until the promoted `ap-northeast-1` region passes synthetic multi-tenant health verification and serves live production traffic (`5xx < 0.5%`, `p95 < 800ms`). Total incident downtime from `T_disaster` is tracked separately from the formal RTO measured from `T_DR_activate`. **Tier-1 RTO is 1 hour (60 minutes)**; **Tier-2 RTO is 8 hours** (Tier-1 RTO deadline = `T_DR_activate + 60 minutes`; Tier-2 RTO deadline = `T_DR_activate + 8 hours`).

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
