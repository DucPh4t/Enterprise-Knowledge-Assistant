# Human Review Corpus — Batch 15-04 (15 tài liệu cuối)

**Ngày xuất:** 2026-12-08 · **Trạng thái review_log:** 37 accepted / 242 pending (tổng 279 items). Toàn bộ 15 tài liệu corpus còn lại dưới đây đang ở trạng thái `pending`.

## Bảng Inventory Batch 15-04

| # | Item ID | Version | Effective Date | ACL | `content_sha256` | Trạng thái | Ghi chú |
|---:|---|---:|---|---|---|---|---|
| 1 | `FIN-BUD-001_v1` | 1 | `2026-01-01` | `finance` | `131eee69e0968dc3b2b7b516b1aa713a93853abaa097a440647fd9d7272435f5` | `pending` | REVISE mới sửa |
| 2 | `ENG-DB-001_v1` | 1 | `2026-01-01` | `engineering` | `49f8d78de58f74ff0010c57579d522b94b8c79f1d4e3ae74cede5eaa4e38e671` | `pending` | REVISE mới sửa |
| 3 | `ENG-DEP-001_v1` | 1 | `2026-01-01` | `engineering` | `d5bcf317afe711ea6647418488dd0029b0c9baba16685a46d6868097cc89c46b` | `pending` | REVISE mới sửa |
| 4 | `MGT-KPI-001_v1` | 1 | `2026-01-01` | `management` | `029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a` | `pending` | REVISE mới sửa |
| 5 | `ENG-DEP-002_v1` | 1 | `2025-01-01` | `engineering` | `8334662933f0f97a188660843e317a8572c2223692af16ffae58e248cd026bea` | `pending` | Lịch sử v1 |
| 6 | `ENG-INC-004_v1` | 1 | `2025-01-01` | `engineering` | `4017d81e0cd56292f352c75de29b6d9b517bbd62017da90a584520daf5ca3ae5` | `pending` | Lịch sử v1 |
| 7 | `FIN-EXP-003_v1` | 1 | `2025-01-01` | `finance` | `0410291b33fead43b58cad01add4b4a9974b1c0314e8e4167bc6c516962d7bbc` | `pending` | Lịch sử v1 |
| 8 | `FIN-SAL-001_v1` | 1 | `2025-01-01` | `finance` | `113199ee93443b37262d865a21314eb807d81d2e57e45de455e0e9ded9f2634f` | `pending` | Lịch sử v1 |
| 9 | `GEN-HBK-001_v1` | 1 | `2025-01-01` | `all` | `80725d1076f76b00dac1b1a1fc0e7f6926dd4d5511f0b661610f21e11efb5a00` | `pending` | Lịch sử v1 |
| 10 | `GEN-IT-001_v1` | 1 | `2025-01-01` | `all` | `db55aaed16fa65d42232844dd41c402f50b81d154320696e9c2f4879cbb320c0` | `pending` | Lịch sử v1 |
| 11 | `HR-LEAVE-007_v1` | 1 | `2025-01-01` | `all` | `137215f08ab12f369efac3e4404d3ed4a6fc0fcfc55aca72f6b6076739fb4411` | `pending` | Lịch sử v1 |
| 12 | `HR-ONB-001_v1` | 1 | `2025-01-01` | `hr` | `31c294ee9da0ecdadfa0f40bfe0258ff748a4e6ba7746d5dec84d4ed7e9683d8` | `pending` | Lịch sử v1 |
| 13 | `MGT-GOV-001_v1` | 1 | `2025-01-01` | `management` | `3459e21f77868f9167a81f7256a922766d3bf826baeed3feaab5832e499c3691` | `pending` | Lịch sử v1 |
| 14 | `MGT-STR-001_v1` | 1 | `2025-01-01` | `management` | `7200c7e2944503ccecec163590acfba4fcadf6ca4a117f91e8ca246299ca2be1` | `pending` | Lịch sử v1 |
| 15 | `MGT-VEN-001_v1` | 1 | `2026-01-01` | `management` | `4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a` | `pending` | Chưa duyệt |

---

## 1. `FIN-BUD-001_v1`

- **Item ID:** `FIN-BUD-001_v1` ([FIN-BUD-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-BUD-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `131eee69e0968dc3b2b7b516b1aa713a93853abaa097a440647fd9d7272435f5`
- **Tóm tắt / Diff ngắn:** §4.1: Bổ sung quy tắc zero-budget denominator (`N/A`, không gán `0%`, áp dụng ngưỡng tuyệt đối & YTD hợp lệ theo thứ tự Tier 4 → Tier 1, `<= $2,500` thuộc Tier 1 nếu không kích hoạt tier cao hơn, không cấp quyền chi ngoài ngân sách).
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

Specifically, any departmental line-item or total cost center unfavorable variance exceeding 10% or $5,000 (triggered whenever either the percentage or absolute dollar threshold is breached) requires a formal written CFO narrative explanation submitted by the Budget Owner within 5 business days of scorecard publication. Unfavorable variances are classified into a single tier in strict descending precedence (Tier 4 → Tier 3 → Tier 2 → Tier 1; Tier 3 applies when not already Tier 4). When a budget denominator is zero, do not compute or assign 0% percentage variance: mark percentage variance as `N/A`, apply the determinable absolute dollar thresholds (and cumulative YTD percentage condition when YTD percentage is validly defined) in the same Tier 4 → Tier 1 precedence, and classify absolute unfavorable variance `<= $2,500` as Tier 1 if no higher tier is triggered. Variance tier classification never grants spending authority outside approved budgets; supplemental funding rules apply independently. The escalation framework for unfavorable variances is detailed below:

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

## 2. `ENG-DB-001_v1`

- **Item ID:** `ENG-DB-001_v1` ([ENG-DB-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DB-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `49f8d78de58f74ff0010c57579d522b94b8c79f1d4e3ae74cede5eaa4e38e671`
- **Tóm tắt / Diff ngắn:** §3.2 & §3.3: Đồng bộ thành `max_attempts=3` (tối đa 2 retries sau initial attempt), backoff `10s–20s`, sau attempt thứ 3 thất bại thoát non-zero (`DEP-PRD-204`).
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
| Lock wait exceeding `5s` | Waiting on conflicting lock | Auto-aborted | Retry with randomized backoff (`max_attempts=3`; up to 2 retries) | `DB-MIG-55P03` |
| Migration statement exceeding `15s` | Active execution timeout | Auto-aborted | Split backfill into throttled 5k-row batches | `DB-MIG-57014` |
| `DROP COLUMN` in same PR as app code | `ACCESS EXCLUSIVE` | **Prohibited** | Separate Contract PR after 48h soak at 100% | `DB-LINT-005` |

### 3.3 Retry Strategy on Lock Contention

When a migration aborts with `DB-MIG-55P03` (`lock_timeout = 5s`), the migration runner waits a randomized backoff of `10s–20s` and retries up to 2 times automatically (3 attempts total, including the initial attempt). If all 3 attempts fail because of sustained table contention, the pre-deploy job exits non-zero (`DEP-PRD-204`), halting the canary rollout before any application pod changes. Engineers must inspect `pg_locks` and `pg_stat_activity` rather than increasing `lock_timeout` above 5 seconds.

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

## 3. `ENG-DEP-001_v1`

- **Item ID:** `ENG-DEP-001_v1` ([ENG-DEP-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DEP-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `d5bcf317afe711ea6647418488dd0029b0c9baba16685a46d6868097cc89c46b`
- **Tóm tắt / Diff ngắn:** §2.2, §3.4, §5.1: Tách bạch readiness failure > 3 min và CrashLoopBackOff > 3 min là hai điều kiện độc lập (`DEP-STG-106`), đồng bộ p95 < 1.200 ms đạt / >= 1.200 ms không đạt (`DEP-STG-105`).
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

## 4. `MGT-KPI-001_v1`

- **Item ID:** `MGT-KPI-001_v1` ([MGT-KPI-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-KPI-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `029be677040915929f735739021ca5869239a0f2584ac3a5d1f625cfee57047a`
- **Tóm tắt / Diff ngắn:** §3.1 & §3.2: Phân biệt rõ Actual KPI đã kiểm duyệt với Target/Forecast trong timeline và Board Pack (không sửa Actual thành Target, không trì hoãn Board Pack, trình bày variance & remediation theo §1.1).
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
| Khóa sổ kế toán và chốt số KPI | T − 12 ngày làm việc | Kế toán & FP&A | Bảng số liệu Actual KPI đã kiểm duyệt (ARR, NRR đối chiếu mục tiêu >= 115%, Gross Margin đối chiếu mục tiêu 72%, cùng Forecast/variance) |
| Tổng hợp báo cáo khối chức năng | T − 10 ngày làm việc | CRO, CPO, CTO, CISO | Dự thảo tình hình kinh doanh, APAC, sản phẩm AI và rủi ro |
| Rà soát nội bộ Ban Điều hành | T − 7 ngày làm việc | CEO, CFO & Chiến lược | Đối chiếu chéo số liệu, thống nhất thông điệp và câu hỏi Q&A |
| Phê duyệt bản cuối & gắn nhãn mật | T − 6 ngày làm việc | CEO & Pháp chế | Bản PDF hoàn chỉnh gắn nhãn `Restricted` kèm watermark định danh |
| Phát hành chính thức Board Pack | Trước tối thiểu 5 ngày làm việc (T − 5) | Thư ký HĐQT & Chiến lược | Đăng tải lên Board Portal và gửi thông báo toàn bộ thành viên HĐQT |

### 3.2 Cấu trúc chuẩn của bộ tài liệu Board Pack

Mỗi bộ Board Pack tối đa 35 trang chính (chưa tính phụ lục tài chính chi tiết), gồm năm phần cố định: (1) Thư điều hành của CEO tóm tắt thành tựu, thách thức và nội dung xin biểu quyết; (2) Bảng tổng hợp KPI điều hành báo cáo trung thực Actual KPI đối chiếu với Target/Budget và Forecast tương ứng (bao gồm NRR mục tiêu >= 115% và Gross Margin mục tiêu 72%; nếu chưa đạt KPI, trình bày variance, cảnh báo và remediation plan theo §1.1 mà không trì hoãn phát hành Board Pack), báo cáo P&L, dòng tiền; (3) Tiến độ thương mại, tỷ lệ gắn kèm Nền tảng AI và mở rộng APAC; (4) Kết quả OKR sản phẩm và kiểm định chất lượng hệ thống AI; (5) Báo cáo Ủy ban Rủi ro hàng tháng, tiến độ chứng nhận ISO 27001 / SOC 2 Type II và các tờ trình phê duyệt của HĐQT.

## 4. Bảo mật tài liệu và trách nhiệm tuân thủ

Toàn bộ Board Pack và bảng tính dữ liệu KPI gốc mang mức phân loại bảo mật `Restricted` theo `MGT-IP-001`. Nghiêm cấm chuyển tiếp Board Pack qua email cá nhân, ứng dụng chat không mã hóa hoặc tải lên công cụ AI công cộng. CFO chịu trách nhiệm về tính chính xác của số liệu KPI; Văn phòng Chiến lược bảo đảm tuân thủ tuyệt đối chu kỳ gửi Board Pack trước tối thiểu 5 ngày làm việc. Chính sách này được rà soát thường niên vào quý IV hàng năm.
````

---

## 5. `ENG-DEP-002_v1`

- **Item ID:** `ENG-DEP-002_v1` ([ENG-DEP-002_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-DEP-002_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `8334662933f0f97a188660843e317a8572c2223692af16ffae58e248cd026bea`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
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
````

---

## 6. `ENG-INC-004_v1`

- **Item ID:** `ENG-INC-004_v1` ([ENG-INC-004_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/engineering/ENG-INC-004_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["engineering"]`
- **Content SHA-256:** `4017d81e0cd56292f352c75de29b6d9b517bbd62017da90a584520daf5ca3ae5`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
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
````

---

## 7. `FIN-EXP-003_v1`

- **Item ID:** `FIN-EXP-003_v1` ([FIN-EXP-003_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-EXP-003_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `0410291b33fead43b58cad01add4b4a9974b1c0314e8e4167bc6c516962d7bbc`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-EXP-003
title: "Quy định thanh toán công tác phí và chi phí tiếp khách"
language: vi
group_slugs: ["finance"]
version: 1
effective_from: "2025-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Quy định thanh toán công tác phí và chi phí tiếp khách (Phiên bản 1.0)

**Mã tài liệu:** FIN-EXP-003  
**Phiên bản:** 1.0  
**Ngày hiệu lực:** 01/01/2025  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán, Công ty Cổ phần Công nghệ EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích ban hành
Quy định này thiết lập hạn mức chi tiêu, tiêu chuẩn chứng từ hợp lệ và quy trình phê duyệt đối với công tác phí và chi phí tiếp khách tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Mục tiêu là bảo đảm mọi khoản chi phục vụ kinh doanh đều minh bạch, tuân thủ pháp luật thuế giá trị gia tăng (GTGT) và thuế thu nhập doanh nghiệp, đồng thời kiểm soát ngân sách theo từng trung tâm chi phí.

### 1.2 Đối tượng áp dụng và định nghĩa
Chính sách áp dụng cho toàn bộ nhân viên chính thức, nhân viên thử việc có quyết định cử đi công tác, cấp quản lý và ban điều hành EKA Tech. Cộng tác viên độc lập chỉ được thanh toán công tác phí nếu điều khoản hoàn trả được ghi rõ trong hợp đồng dịch vụ.
- **Công tác phí:** Chi phí hợp lý phát sinh khi thực hiện nhiệm vụ kinh doanh, triển khai kỹ thuật hoặc đào tạo ngoài bán kính 40 km từ trụ sở làm việc chính.
- **Chi phí tiếp khách:** Khoản chi ăn uống, đón tiếp đối tác, khách hàng hiện hữu hoặc tiềm năng phục vụ trực tiếp mục tiêu thương mại của EKA Tech.

## 2. Nguyên tắc chứng từ, hóa đơn VAT và thời hạn nộp

### 2.1 Phê duyệt kế hoạch công tác
Chuyến công tác từ 01 ngày trở lên hoặc có dự toán trên 3.000.000 VND phải có Đề nghị công tác được Trưởng bộ phận duyệt trước tối thiểu 03 ngày làm việc. Trường hợp xử lý sự cố khách hàng khẩn cấp, Trưởng bộ phận xác nhận qua email trước giờ khởi hành và hoàn tất biểu mẫu trong 24 giờ.

### 2.2 Yêu cầu bắt buộc hóa đơn VAT từ 200.000 VND trở lên
Nhằm bảo đảm khấu trừ thuế đầu vào hợp pháp, EKA Tech yêu cầu hóa đơn VAT điện tử hợp lệ cho mọi khoản chi từ 200.000 VND trở lên (áp dụng cho lưu trú, tiếp khách, thuê xe và dịch vụ hội nghị). Hóa đơn bắt buộc hiển thị đúng tên pháp nhân, mã số thuế và địa chỉ đăng ký kinh doanh của EKA Tech, đồng thời tra cứu hợp lệ trên cổng Tổng cục Thuế. Hóa đơn sai mã số thuế sẽ bị từ chối cho tới khi nhà cung cấp xuất hóa đơn điều chỉnh hoặc thay thế.

Đối với khoản chi nhỏ dưới 200.000 VND như phí cầu đường, gửi xe hoặc taxi chặng ngắn, nhân viên nộp biên lai thu tiền hoặc phiếu ứng dụng gọi xe. Tổng mức chi không kèm hóa đơn VAT trong mỗi bộ hồ sơ hoàn ứng không vượt quá 1.000.000 VND.

### 2.3 Thời hạn nộp chứng từ thanh toán (10 ngày làm việc)
Để phục vụ khóa sổ kế toán đúng kỳ, nhân viên phải hoàn tất đề nghị thanh toán và nộp đủ chứng từ gốc về Phòng Tài chính – Kế toán trong vòng 10 ngày làm việc kể từ ngày kết thúc chuyến công tác hoặc ngày phát sinh chi phí tiếp khách. Hồ sơ nộp trễ từ 11 đến 20 ngày làm việc cần giải trình của Giám đốc Khối và được đẩy sang kỳ thanh toán tháng sau. Chứng từ quá hạn 30 ngày làm việc hoặc sau ngày khóa sổ năm tài chính (ngày 10/01 năm kế tiếp) sẽ bị từ chối hoàn ứng.

## 3. Hạn mức công tác phí và chi phí tiếp khách năm 2025

### 3.1 Bảng hạn mức chi tiêu theo cấp bậc
Đơn vị tính: VND (đã bao gồm thuế GTGT và phí phục vụ). Công ty thanh toán theo chi phí thực tế trên chứng từ nhưng không vượt quá định mức trần dưới đây:

| Hạng mục chi phí | Nhân viên (L1–L3) | Quản lý (L4–L5) | Giám đốc khối (L6+) | Chứng từ bắt buộc |
|---|---|---|---|---|
| Vé máy bay nội địa | Phổ thông tiêu chuẩn | Phổ thông linh hoạt | Phổ thông đặc biệt | Vé điện tử, thẻ lên bay, hóa đơn VAT |
| Khách sạn (Hà Nội, TP.HCM, Đà Nẵng) | Tối đa 1.200.000/đêm | Tối đa 1.800.000/đêm | Tối đa 2.800.000/đêm | Hóa đơn VAT, bảng kê phòng |
| Khách sạn (các tỉnh thành khác) | Tối đa 900.000/đêm | Tối đa 1.300.000/đêm | Tối đa 2.000.000/đêm | Hóa đơn VAT, bảng kê phòng |
| Phụ cấp ăn uống công tác | 350.000/ngày | 450.000/ngày | 600.000/ngày | Lịch công tác được duyệt |
| Di chuyển tại điểm công tác | Tối đa 400.000/ngày | Tối đa 600.000/ngày | Theo thực tế hợp lý | Hóa đơn VAT / biên lai điện tử |
| Chi phí tiếp khách đối tác | Tối đa 500.000/người | Tối đa 500.000/người | Tối đa 500.000/người | Hóa đơn VAT, phiếu món ăn, danh sách khách |

### 3.2 Quy định kiểm soát chi phí tiếp khách
Trong phiên bản 1.0 (hiệu lực năm 2025), hạn mức chi phí tiếp khách áp dụng thống nhất toàn công ty ở mức tối đa 500.000 VND/người cho mỗi buổi đón tiếp, đã bao gồm VAT và phí phục vụ. Hồ sơ thanh toán bắt buộc kèm hóa đơn VAT điện tử (với khoản từ 200.000 VND trở lên), phiếu tính tiền chi tiết từng món và danh sách người tham dự ghi rõ họ tên, chức danh, đơn vị đối tác và mục đích buổi gặp. Đồ uống có cồn vượt quá 25% tổng giá trị hóa đơn sẽ bị loại trừ nếu không có phê duyệt trước của Giám đốc Tài chính (CFO).

### 3.3 Công tác nước ngoài
Vé máy bay quốc tế hạng phổ thông cần đặt trước tối thiểu 14 ngày. Hạn mức phòng khách sạn tối đa 180 USD/đêm tại Đông Nam Á và 260 USD/đêm tại châu Âu, Bắc Mỹ, Nhật Bản và Úc. Tỷ giá quy đổi xác định theo tỷ giá bán ra của ngân hàng thanh toán chính của EKA Tech tại ngày thanh toán thẻ hoặc ngày lập bảng kê hoàn ứng.

## 4. Tạm ứng, phê duyệt hai cấp và lịch hoàn ứng

### 4.1 Quy định tạm ứng
Nhân viên công tác từ 03 ngày trở lên được đề nghị tạm ứng tối đa 80% dự toán trước ngày đi tối thiểu 03 ngày làm việc. Mỗi cá nhân giữ đồng thời tối đa 02 khoản tạm ứng chưa quyết toán và phải hoàn trả phần dư trong thời hạn 10 ngày làm việc sau chuyến đi.

### 4.2 Luồng phê duyệt thủ công hai cấp và lịch chuyển khoản
Trong phiên bản 2025, mọi hồ sơ thanh toán công tác phí và tiếp khách đều trải qua phê duyệt thủ công hai cấp: Cấp 1 là Trưởng bộ phận trực tiếp xác nhận tính xác thực và ngân sách; Cấp 2 là Kế toán thanh toán và Kế toán trưởng kiểm tra hóa đơn VAT và ký duyệt chi.

Phòng Tài chính tổng hợp toàn bộ hồ sơ duyệt xong trước 17 giờ ngày 22 hàng tháng để chuyển khoản hoàn ứng một đợt duy nhất vào ngày 28 hàng tháng vào tài khoản lương của nhân viên (nếu trùng ngày nghỉ sẽ chuyển vào ngày làm việc liền sau).

## 5. Chi phí loại trừ và xử lý vi phạm

### 5.1 Khoản chi không được hoàn trả
EKA Tech loại trừ các chi phí cá nhân gồm: minibar khách sạn, phim trả tiền, chi phí người thân đi kèm, tiền phạt giao thông, phí nâng hạng ghế không được duyệt và chi phí giải trí không phù hợp chuẩn mực doanh nghiệp.

### 5.2 Ngoại lệ và chế tài
Chi phí vượt hạn mức do thiên tai, mùa cao điểm hội nghị hoặc tiếp đón khách hàng chiến lược cần Giám đốc Khối đề xuất và CFO phê duyệt trước khi chi. Hành vi cố tình tách nhỏ hóa đơn nhằm né yêu cầu hóa đơn VAT từ 200.000 VND trở lên hoặc khai khống khách mời bị xử lý kỷ luật nghiêm khắc theo Nội quy lao động EKA Tech.
````

---

## 8. `FIN-SAL-001_v1`

- **Item ID:** `FIN-SAL-001_v1` ([FIN-SAL-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/finance/FIN-SAL-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["finance"]`
- **Content SHA-256:** `113199ee93443b37262d865a21314eb807d81d2e57e45de455e0e9ded9f2634f`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: FIN-SAL-001
title: "Khung bậc lương giả lập và chu kỳ xét thưởng EKA Tech"
language: vi
group_slugs: ["finance"]
version: 1
effective_from: "2025-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Khung bậc lương giả lập và chu kỳ xét thưởng EKA Tech (Phiên bản 1.0)

**Mã tài liệu:** FIN-SAL-001  
**Phiên bản:** 1.0  
**Ngày hiệu lực:** 01/01/2025  
**Đơn vị ban hành:** Phòng Tài chính – Kế toán phối hợp Phòng Nhân sự, EKA Tech  
**Phạm vi truy cập:** Nội bộ nhóm Tài chính (`finance`)

> **Lưu ý dữ liệu mẫu giả lập:** Toàn bộ dải bậc lương và chỉ tiêu chi trả trong tài liệu này là **khung bậc lương mẫu giả lập** (synthetic corporate policy bands) dùng để lập kế hoạch quỹ lương tại EKA Tech, hoàn toàn không phản ánh thu nhập thực tế của bất kỳ cá nhân có thật nào.

## 1. Mục đích, phạm vi và nguyên tắc quản trị

### 1.1 Mục đích và phạm vi áp dụng
Chính sách thiết lập khung bậc lương mẫu giả lập, quy định chi trả lương tháng 13 cố định và chu kỳ xét tăng lương hàng năm tại Công ty Cổ phần Công nghệ EKA Tech (**EKA Tech**). Tài liệu áp dụng cho toàn bộ nhân viên chính thức ký hợp đồng lao động với EKA Tech trên các khối Kỹ thuật, Sản phẩm, Kinh doanh và Vận hành – Tài chính. Thực tập sinh và cộng tác viên thời vụ không thuộc diện xét tăng lương định kỳ.

### 1.2 Nguyên tắc quản trị quỹ lương
Hệ thống đãi ngộ tuân thủ bốn nguyên tắc cốt lõi: định giá công việc theo khung năng lực và phạm vi trách nhiệm; bảo đảm tổng chi phí không vượt trần ngân sách nhân sự được Hội đồng Quản trị phê duyệt; minh bạch khung bậc nhưng bảo mật tuyệt đối mức thu nhập cá nhân; và tuân thủ đầy đủ nghĩa vụ bảo hiểm bắt buộc cùng thuế thu nhập cá nhân.

## 2. Cơ cấu thu nhập và khung bậc lương mẫu giả lập 2025

### 2.1 Thành phần thu nhập tiền mặt năm 2025
Trong phiên bản 1.0, thu nhập tiền mặt hàng năm của nhân viên chính thức gồm hai thành phần chính:
- **Lương gộp hàng tháng (12 kỳ/năm):** Chi trả vào ngày làm việc cuối tháng, bao gồm lương cơ bản theo hợp đồng và phụ cấp cố định (ăn trưa 730.000 VND/tháng, điện thoại, đi lại theo chức danh).
- **Lương tháng 13 cố định:** Khoản thu nhập cố định cuối năm dành cho nhân viên chính thức đáp ứng điều kiện làm việc tại Mục 3.

### 2.2 Bảng khung bậc lương mẫu giả lập năm 2025
Bảng dưới đây mô tả dải lương gộp hàng tháng giả lập (đơn vị: triệu VND/tháng, dữ liệu chính sách giả lập nội bộ) áp dụng trong năm tài chính 2025:

| Cấp bậc giả lập | Nhóm chức danh tham chiếu | Mức tối thiểu (Triệu VND) | Mức trung vị (Triệu VND) | Mức tối đa (Triệu VND) | Phạm vi trách nhiệm mẫu |
|---|---|---|---|---|---|
| Bậc L1 | Junior Specialist / Associate | 12,0 | 15,0 | 18,0 | 0–2 năm kinh nghiệm, thực thi theo hướng dẫn |
| Bậc L2 | Specialist / Software Engineer | 18,0 | 24,0 | 30,0 | Thực thi độc lập đầu việc chuyên môn |
| Bậc L3 | Senior Specialist / Senior Engineer | 30,0 | 40,0 | 50,0 | Dẫn dắt kỹ thuật, tối ưu quy trình dự án |
| Bậc L4 | Staff / Team Manager | 48,0 | 60,0 | 72,0 | Quản lý nhóm 5–12 nhân sự hoặc kiến trúc lõi |
| Bậc L5 | Senior Manager / Head of Function | 70,0 | 88,0 | 105,0 | Quản trị bộ phận, chịu trách nhiệm ngân sách |
| Bậc L6 | Director / Giám đốc khối | 100,0 | 125,0 | 150,0 | Hoạch định chiến lược toàn khối |

Nhân viên đã chạm trần tối đa của bậc hiện hành (Compa-ratio đạt 120%) chỉ được điều chỉnh tăng lương tiếp thông qua xét thăng bậc lên cấp bậc cao hơn hoặc khoản hỗ trợ một lần không cộng dồn vào lương cơ bản.

## 3. Chính sách lương tháng 13 cố định

### 3.1 Mức hưởng và quy tắc tính tỷ lệ (Pro-rata)
Theo phiên bản 1.0, EKA Tech chi trả **lương tháng 13 cố định** bằng 100% mức lương gộp tháng 12 ghi trên hợp đồng lao động đối với nhân viên chính thức làm việc đủ 12 tháng trong năm dương lịch và đang làm việc tại thời điểm chi trả. Khoản lương tháng 13 cố định này không phụ thuộc vào hệ số đánh giá KPI cá nhân.

Nhân viên ký hợp đồng chính thức trong năm được hưởng theo tỷ lệ ngày làm việc chính thức thực tế chia cho 365 ngày. Thời gian nghỉ thai sản hoặc nghỉ ốm hưởng chế độ bảo hiểm xã hội kéo dài trên 30 ngày liên tục không tính vào ngày làm việc thực tế cho công thức tỷ lệ, trừ khi Ban giám đốc có phê duyệt hỗ trợ riêng.

### 3.2 Thời điểm chi trả và khấu trừ thuế
Nhân viên đã nộp đơn xin thôi việc trước ngày chi trả hoặc đang bị kỷ luật sa thải không đủ điều kiện hưởng lương tháng 13. Khoản tiền được chuyển khoản một lần chậm nhất trước kỳ nghỉ Tết Nguyên Đán 07 ngày làm việc và khấu trừ thuế TNCN theo biểu thuế lũy tiến hiện hành.

## 4. Chu kỳ xét tăng lương định kỳ hàng năm

### 4.1 Tần suất xét tăng lương 1 lần/năm vào tháng 4
Trong phiên bản chính sách năm 2025, EKA Tech áp dụng duy nhất một chu kỳ xét tăng lương định kỳ 1 lần/năm vào tháng 4 hàng năm. Mức lương sau điều chỉnh có hiệu lực từ ngày 01 tháng 04 và được thanh toán ngay trong kỳ lương tháng 4. Công ty không triển khai kỳ xét tăng lương đại trà giữa năm nhằm đồng bộ việc phân bổ quỹ lương với báo cáo tài chính kiểm toán năm trước.

### 4.2 Điều kiện và lịch trình thực hiện kỳ tháng 4
Nhân viên tham gia kỳ xét tăng lương tháng 4 phải ký hợp đồng chính thức trước ngày 01 tháng 10 năm liền trước (đủ tối thiểu 06 tháng thâm niên chính thức), không bị kỷ luật từ mức cảnh cáo trở lên trong 12 tháng gần nhất và hoàn thành đánh giá hiệu suất cuối năm. Tiến độ gồm bốn bước:
1. **Đầu tháng 2:** Phòng Tài chính và Nhân sự phân bổ hạn mức quỹ tăng lương cho từng Giám đốc Khối.
2. **Cuối tháng 2:** Quản lý trực tiếp đề xuất tỷ lệ điều chỉnh dựa trên kết quả công việc và vị trí trong khung bậc giả lập.
3. **Tháng 3:** Hội đồng Lương thưởng (CEO, CFO, Giám đốc Nhân sự) hiệu chuẩn chéo toàn công ty để bảo đảm công bằng và tuân thủ ngân sách.
4. **Đầu tháng 4:** Ký Phụ lục hợp đồng điều chỉnh lương và cập nhật hệ thống bảng lương.

## 5. Bảo mật thông tin lương và xử lý ngoại lệ

### 5.1 Bảo mật và phân tách trách nhiệm
Dữ liệu bảng lương và phụ lục thu nhập thuộc nhóm mật cao nhất (`finance`). Nhân viên nghiêm cấm tiết lộ hoặc so sánh mức lương cá nhân nội bộ. Quy trình bảng lương bắt buộc tách biệt giữa Phòng Nhân sự (lập dữ liệu công và đề xuất) và Phòng Tài chính – Kế toán (kiểm toán số liệu, tính thuế TNCN và duyệt lệnh chi).

### 5.2 Điều chỉnh ngoài chu kỳ
Mọi đề xuất điều chỉnh lương ngoài kỳ tháng 4 chỉ áp dụng cho trường hợp đặc biệt (bổ nhiệm khẩn cấp hoặc giữ chân nhân sự cốt lõi có rủi ro nghỉ việc cao) và bắt buộc có đánh giá tác động ngân sách của Phòng Tài chính cùng chữ ký đồng duyệt của CFO và CEO.
````

---

## 9. `GEN-HBK-001_v1`

- **Item ID:** `GEN-HBK-001_v1` ([GEN-HBK-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-HBK-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `80725d1076f76b00dac1b1a1fc0e7f6926dd4d5511f0b661610f21e11efb5a00`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-HBK-001
title: "Sổ tay nhân viên EKA Tech (Phiên bản 1.0)"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2025-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# Sổ tay nhân viên EKA Tech — Phiên bản 1.0

Mã tài liệu: `GEN-HBK-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2025` | Đơn vị ban hành: Phòng Nhân sự (HR) | Phạm vi: Toàn thể nhân sự EKA Tech.

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích ban hành

Sổ tay nhân viên EKA Tech quy định chuẩn mực về thời giờ làm việc, chế độ làm việc tại nhà, trợ cấp ăn trưa, trang phục, bảo mật và kỷ luật lao động tại Công ty Cổ phần Công nghệ EKA Tech. Tài liệu bảo đảm vận hành thống nhất giữa trụ sở TP.HCM và chi nhánh Hà Nội.

### 1.2 Phạm vi và nguyên tắc hiệu lực

Sổ tay áp dụng cho toàn thể nhân viên chính thức, nhân viên thử việc và cộng tác viên toàn thời gian. Nếu hợp đồng lao động cá nhân có điều khoản có lợi hơn, áp dụng hợp đồng lao động; khi phát sinh khác biệt với pháp luật Việt Nam, quy định pháp luật được ưu tiên thi hành.

## 2. Thời giờ làm việc và chấm công

### 2.1 Khung giờ làm việc tiêu chuẩn

Thời giờ làm việc chuẩn tại EKA Tech được áp dụng cố định từ Thứ Hai đến Thứ Sáu hằng tuần:

- Giờ làm việc chính thức trong ngày là từ 08:30 đến 17:30, nghỉ trưa cố định từ 12:00 đến 13:00 (đủ 8 giờ/ngày và 40 giờ/tuần).
- Nhân sự tại văn phòng chấm công bằng khuôn mặt hoặc thẻ từ cá nhân trên hệ thống `EKA-Time` khi đến và trước khi ra về.
- Chu kỳ tính công hằng tháng chạy từ ngày 26 tháng trước đến hết ngày 25 tháng hiện tại.

### 2.2 Quy định đi muộn, về sớm và quên chấm công

- Mỗi nhân viên được miễn trừ tối đa 03 lần đi muộn hoặc về sớm trong một kỳ tính công, mỗi lần không quá 15 phút và không ảnh hưởng lịch họp đã định.
- Từ lần thứ 04 trở đi trong kỳ, hoặc bất kỳ lần đi muộn quá 15 phút không có đơn phép duyệt trên `EKA-HR`, hệ thống trừ 0,25 ngày công/lần vi phạm.
- Khi quên chấm công, nhân viên gửi phiếu giải trình bổ sung trên `EKA-HR` trong vòng 03 ngày làm việc kèm xác nhận của Quản lý trực tiếp (tối đa 03 phiếu hợp lệ/kỳ công).

### 2.3 Ví dụ tính công

Trong kỳ công có 22 ngày làm việc chuẩn, nhân viên có 02 lần đến lúc 08:40 và 01 lần đến lúc 08:44 (đều dưới 15 phút). Cả 03 lần nằm trong ngưỡng miễn trừ nên vẫn đạt đủ 22,0 ngày công. Nếu phát sinh thêm lần thứ 04 đến lúc 08:42 không có đơn nghỉ phép, hệ thống trừ 0,25 ngày công còn 21,75 ngày.

## 3. Chế độ làm việc tại nhà (WFH)

### 3.1 Hạn mức và điều kiện WFH

- Nhân viên chính thức đã hoàn thành thời gian thử việc được đăng ký tối đa 01 ngày làm việc tại nhà (WFH) mỗi tuần.
- Nhân viên thử việc (60 ngày) và thực tập sinh làm việc 100% tại văn phòng để đảm bảo hội nhập và đào tạo trực tiếp.
- Ngày WFH không sử dụng trong tuần không được cộng dồn sang tuần kế tiếp.

### 3.2 Quy trình đăng ký và yêu cầu vận hành

1. Nhân viên đăng ký ngày WFH trên `EKA-HR` trước 17:00 ngày làm việc liền trước.
2. Quản lý trực tiếp xét duyệt bảo đảm tỷ lệ hiện diện tối thiểu 60% quân số nhóm tại văn phòng.
3. Trong ngày WFH, nhân viên duy trì trực tuyến trên Slack suốt khung 08:30–17:30, bật camera khi họp nhóm và bảo đảm đường truyền Internet tối thiểu 20 Mbps. Nếu mất điện hoặc mạng quá 60 phút, nhân viên báo Quản lý trực tiếp để di chuyển lên văn phòng hoặc xin nghỉ phép nửa ngày.

## 4. Chính sách trợ cấp ăn trưa

### 4.1 Mức trợ cấp và quy tắc chi trả

- Mức trợ cấp ăn trưa hiện hành là 45.000 VND/ngày công làm việc thực tế (áp dụng cho cả ngày làm việc tại văn phòng và ngày WFH hợp lệ).
- Ngày nghỉ phép năm, nghỉ ốm hưởng BHXH, nghỉ không lương và ngày nghỉ lễ có lương không được chi trả trợ cấp ăn trưa.
- Làm việc 0,5 ngày công hưởng 50% trợ cấp (22.500 VND). Khoản trợ cấp được thanh toán gộp vào kỳ lương ngày làm việc cuối tháng.

### 4.2 Bảng tổng hợp chế độ chuẩn Phiên bản 1.0

| Hạng mục chế độ | Quy định Phiên bản 1.0 (2025) | Đối tượng áp dụng | Ghi chú vận hành |
| :--- | :--- | :--- | :--- |
| Khung giờ làm việc | 08:30 – 17:30 (nghỉ trưa 12:00 – 13:00) | Toàn thể nhân sự | Giờ cố định, không áp dụng giờ linh hoạt |
| Hạn mức WFH | Tối đa 01 ngày/tuần | Nhân viên chính thức sau thử việc | Không cộng dồn sang tuần sau |
| Trợ cấp ăn trưa | 45.000 VND/ngày công thực tế | Nhân sự toàn thời gian | Chi trả cùng kỳ lương cuối tháng |
| Thử việc tiêu chuẩn | 60 ngày dương lịch | Nhân sự mới tuyển dụng | Hưởng 85% lương gộp hợp đồng |
| Quy chuẩn trang phục | Công sở (T2–T5); Tự do lịch sự (T6) | Nhân sự tại văn phòng | Bắt buộc lịch sự khi gặp khách hàng |
| Miễn trừ đi muộn | 03 lần/kỳ công, mỗi lần <= 15 phút | Toàn thể nhân sự | Vượt ngưỡng trừ 0,25 ngày công/lần |

## 5. Thử việc, đánh giá hiệu suất và trang phục

### 5.1 Hội nhập và đánh giá năng lực

Nhân sự mới được phân công Buddy hỗ trợ 30 ngày đầu và hoàn tất các khóa học hội nhập bắt buộc (`SEC-101`, `ETH-101`, `PRD-101`) trong 14 ngày làm việc. Vào ngày thứ 50 thử việc, nhân viên tự đánh giá trên `EKA-Grow` và nhận thông báo kết quả chậm nhất 03 ngày làm việc trước hạn kết thúc thử việc.

Công ty đánh giá hiệu suất 02 lần/năm vào tháng 06 (phản hồi phát triển) và tháng 12 (xếp loại 1–5, xét tăng lương và thưởng năm cho nhân viên chính thức làm việc từ 06 tháng trở lên tính đến 31/12).

### 5.2 Quy chuẩn trang phục và tài sản công ty

Từ Thứ Hai đến Thứ Năm, nhân sự mặc trang phục công sở thanh lịch (áo sơ mi, áo polo có cổ, quần tây, chân váy qua gối). Thứ Sáu áp dụng Casual Friday (áo thun trơn, quần jeans tối màu không rách, giày thể thao). Nghiêm cấm quần short, áo sát nách, dép lê.

Toàn bộ laptop, màn hình, thẻ từ và tài sản trí tuệ thuộc sở hữu của EKA Tech. Nhân viên không cài phần mềm lậu, không chia sẻ dữ liệu nhãn `CONFIDENTIAL` ra ngoài hạ tầng duyệt và phải bàn giao đầy đủ tài sản chậm nhất 16:00 ngày làm việc cuối cùng khi nghỉ việc.

## 6. Kỷ luật lao động và quy trình thôi việc

### 6.1 Xử lý kỷ luật

EKA Tech áp dụng 04 hình thức kỷ luật theo Bộ luật Lao động: Khiển trách bằng văn bản; Kéo dài thời hạn nâng lương tối đa 06 tháng hoặc Cách chức; và Sa thải đối với vi phạm nghiêm trọng như tiết lộ bí mật công nghệ, gian lận tài chính hoặc tự ý bỏ việc 05 ngày cộng dồn trong 30 ngày.

### 6.2 Thời hạn báo trước thôi việc

Nhân viên gửi đơn thôi việc trên `EKA-HR` tuân thủ báo trước tối thiểu: 03 ngày làm việc trong thử việc, 30 ngày dương lịch với hợp đồng xác định thời hạn và 45 ngày dương lịch với hợp đồng không xác định thời hạn, kèm hoàn tất `Handover Checklist`, tất toán tạm ứng và tham dự `Exit Interview`.
````

---

## 10. `GEN-IT-001_v1`

- **Item ID:** `GEN-IT-001_v1` ([GEN-IT-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/general/GEN-IT-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: txt`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `db55aaed16fa65d42232844dd41c402f50b81d154320696e9c2f4879cbb320c0`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: GEN-IT-001
title: "Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop (Phiên bản 1.0)"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2025-01-01"
target_format: txt
fixture_kind: standard
length_exception_reason: null
---

# Hướng dẫn hỗ trợ IT nội bộ và cấp phát laptop — Phiên bản 1.0

Mã tài liệu: `GEN-IT-001` | Phiên bản: `1.0` | Hiệu lực: `01/01/2025` | Đơn vị ban hành: Phòng IT Nội bộ (IT Helpdesk) | Phạm vi: Toàn thể nhân sự EKA Tech.

## 1. Mục đích và kênh tiếp nhận hỗ trợ IT

### 1.1 Mục đích và kênh gửi ticket

Tài liệu quy định chuẩn cấp phát và chu kỳ đổi mới laptop, cam kết mức dịch vụ hỗ trợ kỹ thuật (SLA), tiêu chuẩn mật khẩu và bảo quản thiết bị IT tại EKA Tech trong năm 2025.

Mọi yêu cầu kỹ thuật phải tạo ticket trên Cổng Dịch vụ IT (`helpdesk.ekatech.example.com`) để cấp mã `IT-2025-XXXXX`. Trường hợp khẩn cấp không vào được mạng, liên hệ nội bộ `ext. 4100`, email `it-support@ekatech.example.com` hoặc quầy IT Helpdesk (Tầng 5 TP.HCM / Tầng 8 Hà Nội) trong giờ hành chính 08:30–17:30 (Thứ Hai – Thứ Sáu).

## 2. Cấp phát và chu kỳ đổi mới laptop 04 năm

### 2.1 Cấu hình laptop tiêu chuẩn

Mỗi nhân sự toàn thời gian nhận 01 laptop, sạc chính hãng và chuột không dây vào ngày nhận việc:

- **Nhóm Văn phòng & Kinh doanh**: Laptop Windows 14 inch Intel Core i5 / RAM 16 GB / SSD 512 GB hoặc MacBook Air RAM 16 GB / SSD 512 GB.
- **Nhóm Kỹ thuật, Dữ liệu & Thiết kế**: MacBook Pro 14 inch (chip M Pro, RAM 16–32 GB, SSD 512 GB–1 TB) hoặc máy trạm Linux/Windows RAM 32 GB / SSD 1 TB, kèm 01 màn hình rời 27 inch QHD tại văn phòng.

### 2.2 Chu kỳ đổi mới thiết bị — 04 năm (48 tháng)

Theo phiên bản 1.0, chu kỳ đổi mới máy tính xách tay tiêu chuẩn tại EKA Tech là **04 năm (48 tháng)** tính từ ngày mua mới trên hệ thống `EKA-Asset`.

- Khi thiết bị đủ 48 tháng sử dụng, Phòng IT lập lịch đổi máy mới trong vòng 30 ngày. Thay thế sớm dưới 48 tháng chỉ xét khi hỏng phần cứng nghiêm trọng có chi phí sửa trên 50% giá trị còn lại kèm thẩm định của Trưởng nhóm IT Helpdesk.
- Đến hạn 04 năm, nhân viên có thể mua lại máy cũ với giá thanh lý 15% nguyên giá ban đầu sau khi Phòng IT xóa sạch dữ liệu và gỡ MDM.
- Khi máy chính đi bảo hành, nhân viên được mượn máy dự phòng (Loaner Laptop) tối đa **14 ngày dương lịch** và hoàn trả trong 01 ngày làm việc sau khi nhận lại máy chính.

## 3. Phân loại sự cố và cam kết mức dịch vụ (SLA)

### 3.1 Mức độ ưu tiên và SLA phiên bản 1.0

Thời gian SLA tính trong giờ hành chính 08:30–17:30 từ Thứ Hai đến Thứ Sáu (sự cố P1 diện rộng được hỗ trợ mở rộng đến 21:00):

- **P1 — Nghiêm trọng (Critical)**: Ngừng mạng văn phòng, gián đoạn email/SSO toàn công ty, sự cố bảo mật khẩn cấp (nghi nhiễm mã độc, mất máy chứa dữ liệu mật) hoặc lỗi làm nhóm trên 10 người ngừng việc.
  - Thời gian phản hồi cam kết (Response SLA): Trong vòng **02 giờ** (120 phút).
  - Thời gian xử lý mục tiêu: Trong vòng **08 giờ làm việc**.
- **P2 — Cao (High)**: Laptop không khởi động được, lỗi VPN không truy cập được hệ thống, hỏng thiết bị phòng họp khách hàng.
  - Thời gian phản hồi: **04 giờ làm việc**; xử lý mục tiêu: **16 giờ làm việc** (02 ngày làm việc).
- **P3 — Trung bình (Medium)**: Cài phần mềm chuẩn, cấp quyền kho tài liệu, lỗi máy in cục bộ.
  - Thời gian phản hồi: **01 ngày làm việc**; xử lý mục tiêu: **03 ngày làm việc**.
- **P4 — Thấp (Low)**: Tư vấn thiết bị, đặt phụ kiện dự phòng, cập nhật nhóm email.
  - Thời gian phản hồi: **03 ngày làm việc**; xử lý mục tiêu: **05 ngày làm việc**.

### 3.2 Ví dụ áp dụng SLA

Lúc 09:00 Thứ Tư, Wi-Fi tầng 5 TP.HCM ngừng hoạt động làm 45 nhân sự mất kết nối. Ticket được xếp mức P1. Theo phiên bản 1.0, kỹ sư IT phải phản hồi tiếp nhận và bắt đầu xử lý chậm nhất 11:00 cùng ngày (trong vòng 02 giờ) và đặt mục tiêu khôi phục hoàn toàn trong 08 giờ làm việc.

## 4. Tiêu chuẩn mật khẩu và bảo mật thiết bị

### 4.1 Quy định mật khẩu tài khoản `EKA-SSO`

- Độ dài mật khẩu tối thiểu là **10 ký tự**, bắt buộc kết hợp đủ 04 nhóm: chữ hoa (`A-Z`), chữ thường (`a-z`), chữ số (`0-9`) và ký tự đặc biệt (`!@#$%^&*`).
- Không sử dụng tên đăng nhập, ngày sinh hoặc chuỗi phổ biến.
- **Đổi mật khẩu định kỳ**: Bắt buộc thay đổi mật khẩu `EKA-SSO` mỗi **90 ngày** một lần; không tái sử dụng 05 mật khẩu gần nhất.
- **Xác thực đa yếu tố (MFA)**: Bắt buộc cho tài khoản quản trị hạ tầng (IT Admin, DevOps, DBA) và tài chính; khuyến nghị mạnh mẽ nhưng chưa bắt buộc đại trà cho toàn bộ nhân viên văn phòng ở phiên bản 1.0.

### 4.2 Cấu hình bảo mật đầu cuối và xử lý mất thiết bị

1. Bắt buộc bật mã hóa ổ cứng toàn phần (FileVault trên macOS hoặc BitLocker trên Windows), tác nhân quản lý thiết bị MDM và phần mềm chống mã độc EDR; tự động khóa màn hình (Screen Lock) sau tối đa **10 phút** không tương tác. Nghiêm cấm tự ý gỡ bỏ phần mềm bảo mật, tắt tường lửa hoặc cài đặt phần mềm không có bản quyền.
2. Khi mất cắp hoặc thất lạc laptop, nhân viên phải báo ngay cho Phòng IT và `security@ekatech.example.com` trong vòng **02 giờ** để kỹ sư khóa máy và xóa dữ liệu từ xa (Remote Wipe) qua MDM, đồng thời trình báo cơ quan công an địa phương và nộp biên bản trong vòng 24 giờ.
3. Hư hỏng nặng do lỗi chủ quan nghiêm trọng lặp lại hoặc mất máy không có biên bản trình báo hợp lệ phải bồi thường tối đa 30% giá trị còn lại (khấu hao tuyến tính 48 tháng). Khi nghỉ việc, bàn giao nguyên vẹn laptop, sạc, phụ kiện và thoát tài khoản iCloud/Find My trước 16:00 ngày làm việc cuối cùng.

## 5. Quản lý bản quyền phần mềm và sử dụng thiết bị cá nhân (BYOD)

### 5.1 Quy trình phê duyệt và cài đặt phần mềm mới

Nhân sự chỉ được phép cài đặt các phần mềm nằm trong danh mục đã kiểm định an toàn (`EKA-Approved Software Catalog`) có sẵn trên kho ứng dụng nội bộ `Self-Service`. Nếu công việc phát sinh nhu cầu sử dụng phần mềm trả phí mới hoặc công cụ nguồn mở chưa nằm trong danh mục chuẩn, nhân sự tạo ticket mức P3 trên Cổng Dịch vụ IT nêu rõ mục đích sử dụng, chi phí bản quyền dự kiến và xác nhận của Quản lý trực tiếp. Phòng IT và Bộ phận An ninh thông tin đánh giá rủi ro bảo mật và phản hồi phê duyệt trong vòng 05 ngày làm việc. Mọi giấy phép phần mềm (như JetBrains, Figma, Adobe Creative Cloud) sẽ tự động thu hồi nếu không có hoạt động đăng nhập trong 60 ngày liên tiếp nhằm tối ưu chi phí bản quyền.

### 5.2 Quy định truy cập từ thiết bị cá nhân (BYOD)

Trong phiên bản 1.0, EKA Tech cho phép nhân viên cài đặt ứng dụng email công ty và Slack trên điện thoại thông minh cá nhân với điều kiện thiết bị bật mật khẩu mở khóa màn hình (tối thiểu 6 chữ số hoặc sinh trắc học), hệ điều hành còn trong thời hạn hỗ trợ vá lỗi bảo mật và không bẻ khóa hệ thống (Root/Jailbreak). Tuyệt đối không sử dụng máy tính cá nhân không do công ty cấp phát để sao chép mã nguồn, truy cập cơ sở dữ liệu sản xuất hoặc tải về tài liệu nội bộ mang nhãn `CONFIDENTIAL`.
````

---

## 11. `HR-LEAVE-007_v1`

- **Item ID:** `HR-LEAVE-007_v1` ([HR-LEAVE-007_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-LEAVE-007_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["all"]`
- **Content SHA-256:** `137215f08ab12f369efac3e4404d3ed4a6fc0fcfc55aca72f6b6076739fb4411`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: HR-LEAVE-007
title: "Chính sách nghỉ phép năm và nghỉ ốm"
language: vi
group_slugs: ["all"]
version: 1
effective_from: "2025-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# CHÍNH SÁCH NGHỈ PHÉP NĂM VÀ NGHỈ ỐM

**Mã tài liệu:** HR-LEAVE-007  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2025  
**Đối tượng áp dụng:** Toàn thể nhân viên EKA Tech  

---

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích

Chính sách **HR-LEAVE-007** (Phiên bản 1.0) quy định thống nhất chế độ nghỉ phép năm hưởng nguyên lương và nghỉ ốm đối với người lao động tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Văn bản bảo đảm tuân thủ Bộ luật Lao động Việt Nam, hỗ trợ tái tạo sức lao động và giúp trưởng bộ phận chủ động điều phối nhân sự dự án.

### 1.2 Phạm vi áp dụng

Chính sách áp dụng cho toàn bộ nhân viên ký hợp đồng lao động xác định thời hạn và không xác định thời hạn tại các văn phòng của EKA Tech. Nhân viên thử việc được tích lũy phép năm từ ngày đầu làm việc nhưng chỉ được đăng ký nghỉ sau khi có quyết định tiếp nhận chính thức.

Các loại nghỉ không lương, nghỉ hiếu hỉ, tang chế và thai sản được điều chỉnh bởi chính sách riêng. Cộng tác viên dịch vụ và thực tập sinh không thuộc diện hưởng phép năm theo chính sách HR-LEAVE-007.

---

## 2. Chế độ nghỉ phép năm

### 2.1 Tiêu chuẩn ngày phép cơ bản

Nhân viên chính thức làm việc trong điều kiện bình thường tại EKA Tech được hưởng **12 ngày phép năm** hưởng nguyên lương cho mỗi năm dương lịch (từ ngày 01/01 đến 31/12). Nhân viên làm việc chưa đủ 12 tháng trong năm được tính phép theo tỷ lệ thực tế, tương ứng 1,0 ngày phép cho mỗi tháng làm việc đủ công chuẩn.

Nhân viên nhận việc từ ngày 01 đến ngày 15 của tháng được tính 1,0 ngày phép cho tháng đầu; nếu nhận việc từ ngày 16 đến cuối tháng sẽ được tính 0,5 ngày phép. Hệ thống EKA HRM tự động cộng dồn hạn mức phép năm vào ngày mùng 1 hàng tháng.

### 2.2 Phép cộng thêm theo thâm niên

Nhằm ghi nhận sự gắn bó dài hạn, EKA Tech áp dụng chính sách cộng thêm 1 ngày phép năm sau mỗi 5 năm làm việc liên tục tại công ty. Quyền lợi này có hiệu lực từ ngày kỷ niệm đủ mốc 5 năm, 10 năm, 15 năm và duy trì trong các năm tiếp theo.

Thời gian làm việc liên tục bao gồm giai đoạn thử việc liền kề trước hợp đồng chính thức, thời gian nghỉ thai sản theo chế độ bảo hiểm xã hội và nghỉ ốm hợp lệ. Các đợt nghỉ không lương kéo dài trên 30 ngày liên tục trong năm sẽ không được tính vào thời gian tích lũy thâm niên.

### 2.3 Quy định chuyển phép năm sang năm kế tiếp

EKA Tech khuyến khích nhân viên sử dụng hết phép năm trong cùng năm dương lịch. Trường hợp yêu cầu công việc cấp bách khiến nhân viên chưa nghỉ hết trước ngày 31/12, nhân viên được phép chuyển tối đa 3 ngày phép năm chưa sử dụng sang Quý 1 năm kế tiếp.

Số ngày phép chuyển tiếp phải được sử dụng chậm nhất vào ngày 31/03 của năm sau. Sau mốc 31/03, toàn bộ số ngày phép chuyển tiếp chưa dùng sẽ hết hiệu lực trên EKA HRM và không quy đổi thành tiền mặt. Số phép tồn vượt quá 3 ngày vào thời điểm chốt sổ cuối năm 31/12 sẽ tự động bị hủy bỏ, trừ trường hợp có phê duyệt bằng văn bản của Tổng Giám đốc.

---

## 3. Chế độ nghỉ ốm

### 3.1 Nghỉ ốm hưởng nguyên lương không cần giấy bác sĩ

Khi gặp vấn đề sức khỏe ngắn hạn, nhân viên chính thức được nghỉ ốm hưởng 100% lương công ty chi trả tối đa 3 ngày/năm mà không cần giấy xác nhận của bác sĩ. Nhân viên phải thông báo cho Quản lý trực tiếp trước 09:00 sáng ngày nghỉ qua kênh liên lạc nội bộ và gửi đơn trên EKA HRM chậm nhất trong ngày làm việc tiếp theo khi đi làm lại. Quỹ 3 ngày nghỉ ốm tự khai này không được cộng dồn sang năm sau và không thanh toán bằng tiền khi nghỉ việc.

### 3.2 Nghỉ ốm dài ngày hưởng bảo hiểm xã hội

Khi đã sử dụng hết 3 ngày nghỉ ốm không cần giấy bác sĩ trong năm hoặc cần điều trị y tế dài ngày, nhân viên bắt buộc nộp Giấy chứng nhận nghỉ việc hưởng bảo hiểm xã hội (mẫu C65-HD) hoặc Giấy ra viện hợp lệ. Trong những ngày có chứng từ hợp lệ, nhân viên hưởng trợ cấp ốm đau từ Quỹ Bảo hiểm xã hội ở mức 75% mức lương đóng bảo hiểm của tháng liền kề, theo định mức tối đa 30 đến 60 ngày làm việc/năm tùy thời gian đóng bảo hiểm.

Bộ phận C&B hỗ trợ hoàn thiện hồ sơ trong vòng 5 ngày làm việc kể từ ngày nhân viên đi làm lại. Nếu không nộp chứng từ hợp lệ đúng hạn, các ngày nghỉ vượt quá hạn mức 3 ngày miễn giấy bác sĩ sẽ bị trừ vào quỹ phép năm hoặc tính nghỉ không lương.

---

## 4. Bảng tổng hợp tiêu chuẩn chế độ nghỉ phép (Phiên bản 1.0)

| Loại hình nghỉ | Đối tượng | Hạn mức tiêu chuẩn (v1.0) | Mức hưởng lương | Chứng từ yêu cầu |
|---|---|---|---|---|
| Nghỉ phép năm cơ bản | Nhân viên chính thức | 12 ngày/năm dương lịch | 100% lương hợp đồng | Đơn duyệt EKA HRM |
| Phép thâm niên | Nhân viên chính thức | +1 ngày sau mỗi 5 năm liên tục | 100% lương hợp đồng | Tự động cấp HRM |
| Chuyển phép (Carry-over) | Nhân viên chính thức | Tối đa 3 ngày sang Q1 (hạn 31/03) | 100% lương hợp đồng | Kết chuyển tự động |
| Nghỉ ốm không giấy bác sĩ | Nhân viên chính thức | Tối đa 3 ngày/năm | 100% lương công ty | Báo quản lý trước 09:00 |
| Nghỉ ốm hưởng BHXH | Người tham gia BHXH | 30–60 ngày làm việc/năm | 75% lương đóng BHXH | Mẫu C65-HD / Giấy ra viện |

---

## 5. Quy trình đăng ký, phê duyệt và thanh toán phép tồn

### 5.1 Thời hạn gửi đơn đăng ký trước

Nhân viên cần gửi đơn nghỉ phép năm trên cổng EKA HRM đúng thời hạn tối thiểu sau:

1. **Nghỉ từ 0,5 đến 1 ngày:** Đăng ký trước tối thiểu 1 ngày làm việc.
2. **Nghỉ từ 2 đến 3 ngày liên tiếp:** Đăng ký trước tối thiểu 3 ngày làm việc.
3. **Nghỉ từ 4 ngày liên tiếp trở lên:** Đăng ký trước tối thiểu 5 ngày làm việc kèm kế hoạch bàn giao đầu việc cho người phụ trách thay thế.

### 5.2 Thẩm quyền phê duyệt và thanh toán phép tồn

Quản lý trực tiếp phản hồi đơn nghỉ phép trên EKA HRM trong vòng 24 giờ làm việc. Đơn nghỉ trên 5 ngày liên tiếp cần thêm phê duyệt của Giám đốc Bộ phận. Trường hợp từ chối do tiến độ dự án trọng yếu, Quản lý phải ghi rõ lý do và thống nhất lịch nghỉ thay thế trong vòng 30 ngày.

Khi chấm dứt hợp đồng lao động hợp pháp, số ngày phép năm của năm hiện hành chưa sử dụng sẽ được quy đổi thanh toán tiền mặt theo mức lương hợp đồng chia cho số ngày công chuẩn trong tháng. Phép chuyển tiếp quá hạn không thuộc diện thanh toán.

---

## 6. Trách nhiệm tuân thủ và hiệu lực thi hành

Hành vi tự ý nghỉ làm không phép, khai báo gian dối tình trạng sức khỏe hoặc nộp giấy tờ y tế giả mạo sẽ bị xử lý theo Nội quy lao động của EKA Tech. Bộ phận C&B đối chiếu chấm công và chốt số dư phép vào ngày 25 hàng tháng. Chính sách **HR-LEAVE-007 Phiên bản 1.0** có hiệu lực từ ngày **01/01/2025** đến khi có văn bản thay thế mới.
````

---

## 12. `HR-ONB-001_v1`

- **Item ID:** `HR-ONB-001_v1` ([HR-ONB-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/hr/HR-ONB-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["hr"]`
- **Content SHA-256:** `31c294ee9da0ecdadfa0f40bfe0258ff748a4e6ba7746d5dec84d4ed7e9683d8`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: HR-ONB-001
title: "Quy trình hội nhập nhân viên chính thức"
language: vi
group_slugs: ["hr"]
version: 1
effective_from: "2025-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# QUY TRÌNH HỘI NHẬP NHÂN VIÊN CHÍNH THỨC

**Mã tài liệu:** HR-ONB-001  
**Phiên bản:** 1.0  
**Đơn vị ban hành:** Phòng Nhân sự — Công ty Cổ phần Công nghệ EKA (EKA Tech)  
**Ngày hiệu lực:** 01/01/2025  
**Phân quyền lưu hành:** Nội bộ Phòng Nhân sự (`hr`)  

---

## 1. Mục đích và phạm vi áp dụng

### 1.1 Mục đích

Quy trình **HR-ONB-001** (Phiên bản 1.0) chuẩn hóa toàn bộ chuỗi hoạt động chuẩn bị tiếp nhận (pre-boarding), định hướng ngày đầu tiên, theo dõi giai đoạn thử việc và đánh giá tiếp nhận chính thức đối với nhân viên toàn thời gian tại Công ty Cổ phần Công nghệ EKA (**EKA Tech**). Mục tiêu của quy trình là giúp nhân viên mới nhanh chóng nắm bắt văn hóa, hệ thống công cụ, quy chuẩn bảo mật và đạt hiệu suất công việc ổn định trong vòng 60 ngày đầu tiên.

### 1.2 Đối tượng áp dụng

Quy trình áp dụng cho tất cả ứng viên trúng tuyển vào vị trí nhân viên chính thức ký Hợp đồng thử việc trước khi ký Hợp đồng lao động xác định thời hạn tại EKA Tech. Quy trình này không áp dụng cho cộng tác viên dịch vụ hoặc thực tập sinh (được quy định riêng tại tài liệu `HR-ONB-002`). Các đơn vị phối hợp thực thi gồm Bộ phận Tuyển dụng (TA), Đối tác Nhân sự (HRBP), Bộ phận C&B, Phòng IT và Quản lý tuyển dụng trực tiếp.

---

## 2. Chế độ thử việc và chính sách lương (Phiên bản 1.0)

### 2.1 Thời gian thử việc tiêu chuẩn

Đối với các vị trí chuyên môn yêu cầu trình độ từ cao đẳng, đại học trở lên tại EKA Tech, thời gian thử việc tiêu chuẩn là **60 ngày lịch** kể từ ngày nhận việc ghi trên Hợp đồng thử việc. Các vị trí hành chính vận hành bậc trung cấp áp dụng thời gian thử việc tối đa 30 ngày lịch theo đúng giới hạn của Bộ luật Lao động. Không áp dụng gia hạn thử việc hoặc thử việc lại đối với cùng một vị trí công việc.

### 2.2 Mức lương trong giai đoạn thử việc

Theo Phiên bản 1.0 áp dụng trong năm 2025, nhân viên chính thức trong thời gian thử việc 60 ngày được hưởng 85% mức lương chính thức ghi trong Thư mời nhận việc (Offer Letter), áp dụng thống nhất cho tất cả các khối và phòng ban trong toàn công ty (bao gồm cả khối Kỹ thuật, Kinh doanh, Vận hành và Hỗ trợ). Các khoản phụ cấp ăn trưa và gửi xe được chi trả theo ngày làm việc thực tế ngay trong thời gian thử việc.

Trong giai đoạn thử việc, EKA Tech chưa trích đóng bảo hiểm xã hội bắt buộc theo hợp đồng lao động chính thức; nghĩa vụ khấu trừ thuế thu nhập cá nhân 10% (hoặc theo cam kết thu nhập hợp lệ) được thực hiện theo quy định thuế hiện hành.

---

## 3. Các giai đoạn triển khai hội nhập

### 3.1 Giai đoạn chuẩn bị trước ngày nhận việc (Pre-boarding: D-5 đến D-1)

Ngay khi ứng viên xác nhận nhận việc và hoàn tất quy trình tuyển dụng `HR-REC-001`, HRBP kích hoạt phiếu yêu cầu hội nhập trên hệ thống EKA Service Desk chậm nhất trước ngày nhận việc 5 ngày làm việc (D-5):

1. **Phòng IT:** Tạo tài khoản email doanh nghiệp `@ekatech.vn`, kích hoạt định danh SSO, cấu hình máy tính xách tay tiêu chuẩn và phân quyền truy cập cơ bản theo nhóm phòng ban.
2. **Phòng Hành chính:** Chuẩn bị chỗ ngồi, thẻ từ ra vào văn phòng và bộ quà chào mừng (Welcome Kit).
3. **Bộ phận C&B:** Gửi email hướng dẫn danh mục hồ sơ nhân sự cần chuẩn bị gồm bản sao CCCD, bằng cấp, giấy khám sức khỏe (còn hiệu lực trong 6 tháng), mã số thuế cá nhân, sổ bảo hiểm xã hội (nếu có) và thông tin tài khoản ngân hàng nhận lương.
4. **Quản lý trực tiếp:** Soạn thảo kế hoạch mục tiêu công việc 30–60 ngày (Probation KPIs) và thông báo lịch trình tuần đầu cho nhân viên mới.

### 3.2 Ngày đầu nhận việc và Tuần định hướng (D1 đến D14)

Vào sáng Ngày 1 (09:00), HRBP đón tiếp nhân viên mới tại quầy lễ tân, thu nhận hồ sơ bản cứng, hướng dẫn ký Hợp đồng thử việc, Thỏa thuận bảo mật thông tin (NDA) và bàn giao thiết bị từ Phòng IT. Buổi chiều Ngày 1 (13:30–17:30), nhân viên tham dự phiên định hướng tập trung (Orientation 4 giờ) do Phòng Nhân sự tổ chức về lịch sử EKA Tech, giá trị cốt lõi, Nội quy lao động, chính sách nghỉ phép `HR-LEAVE-007` và quy trình hỗ trợ nội bộ.

Trong vòng 14 ngày đầu tiên (D1–D14), nhân viên mới hoàn tất khóa đào tạo trực tuyến về An toàn thông tin cơ bản và tham gia phiên trao đổi mục tiêu thử việc với Quản lý trực tiếp để ký xác nhận biểu mẫu KPI 60 ngày. Ở Phiên bản 1.0, EKA Tech khuyến khích Quản lý tự sắp xếp một đồng nghiệp hướng dẫn không chính thức trong nhóm, chưa áp dụng chương trình Mentor Buddy bắt buộc ở quy mô toàn công ty.

### 3.3 Đánh giá giữa kỳ ngày 30 và đánh giá cuối kỳ thử việc

Để kịp thời điều chỉnh kỳ vọng và tháo gỡ vướng mắc, Quản lý trực tiếp và HRBP bắt buộc tổ chức phiên **đánh giá giữa kỳ vào ngày thứ 30** của giai đoạn thử việc (Mid-Probation Check-in). Phiên đánh giá tập trung rà soát ba nội dung: mức độ hoàn thành đầu việc tháng đầu, mức độ hòa nhập văn hóa đội nhóm và các hỗ trợ đào tạo bổ sung cần thiết cho 30 ngày còn lại. Biên bản đánh giá ngày 30 được lưu trên cổng EKA HRM với xác nhận của cả Quản lý và nhân viên.

Từ ngày thứ 50 đến ngày thứ 55 (D50–D55), nhân viên tự đánh giá kết quả thử việc trên EKA HRM và Quản lý trực tiếp hoàn tất chấm điểm theo 4 nhóm tiêu chí (Năng lực chuyên môn 40%, Kết quả mục tiêu KPI 30%, Phối hợp nhóm 15%, Tuân thủ quy trình & bảo mật 15%). Mức điểm tối thiểu để đạt thử việc là 70/100 điểm và không có tiêu chí nào dưới 50%.

---

## 4. Bảng tiến độ mốc hội nhập và phân công trách nhiệm (Phiên bản 1.0)

| Mốc thời gian | Hoạt động trọng tâm | Đơn vị chủ trì | Đơn vị phối hợp | Kết quả bàn giao (Deliverable) |
|---|---|---|---|---|
| D-5 đến D-1 | Cấp email, laptop, thẻ từ, gửi danh mục hồ sơ | HRBP | IT, Hành chính, C&B | Ticket IT hoàn tất, hồ sơ sẵn sàng |
| Ngày 1 (D1) | Ký HĐ thử việc, NDA, nhận máy, Orientation 4h | HRBP | IT, Quản lý trực tiếp | HĐ thử việc & NDA đã ký |
| Ngày 7 (D7) | Thống nhất mục tiêu KPI 30–60 ngày | Quản lý trực tiếp | Nhân viên mới | Biểu mẫu Probation KPI trên HRM |
| Ngày 14 (D14) | Hoàn tất khóa học An toàn thông tin cơ bản | Nhân viên mới | IT Security, HRBP | Chứng chỉ nội bộ LMS |
| Ngày 30 (D30) | Đánh giá thử việc giữa kỳ (Mid-Probation) | Quản lý trực tiếp | HRBP, Nhân viên | Biên bản đánh giá ngày 30 |
| Ngày 55 (D55) | Hội đồng chốt kết quả thử việc và đề xuất HĐ | Quản lý trực tiếp | HRBP, Giám đốc Bộ phận | Phiếu kết quả thử việc duyệt cuối |
| Ngày 60 (D60) | Ký Hợp đồng lao động chính thức 12 tháng | Bộ phận C&B | HRBP, Nhân viên | Hợp đồng lao động & đăng ký BHXH |

---

## 5. Xử lý kết quả thử việc và lưu trữ hồ sơ

Khi kết quả đánh giá thử việc được phê duyệt đạt yêu cầu, Bộ phận C&B chuẩn bị Hợp đồng lao động xác định thời hạn 12 tháng để nhân viên ký kết chậm nhất vào ngày làm việc cuối cùng của kỳ thử việc, đồng thời thực hiện báo tăng bảo hiểm xã hội ngay trong tháng chuyển chính thức và mở quyền sử dụng quỹ phép năm tích lũy.

Trường hợp nhân viên không đạt yêu cầu thử việc, Quản lý trực tiếp phải trao đổi minh bạch với HRBP chậm nhất vào ngày 53 kèm bằng chứng cụ thể từ biên bản ngày 30 và nhật ký công việc. Thông báo chấm dứt Hợp đồng thử việc bằng văn bản được gửi tới nhân viên trước ngày kết thúc tối thiểu 3 ngày làm việc, và thủ tục bàn giao tài sản, thu hồi quyền truy cập được kích hoạt ngay theo quy trình `HR-OFF-001`.
````

---

## 13. `MGT-GOV-001_v1`

- **Item ID:** `MGT-GOV-001_v1` ([MGT-GOV-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-GOV-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: vi` · `format: docx`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `3459e21f77868f9167a81f7256a922766d3bf826baeed3feaab5832e499c3691`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-GOV-001
title: "Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành"
language: vi
group_slugs: ["management"]
version: 1
effective_from: "2025-01-01"
target_format: docx
fixture_kind: standard
length_exception_reason: null
---

# Ma trận phân quyền phê duyệt và quản trị rủi ro điều hành

**Mã tài liệu:** `MGT-GOV-001` | **Phiên bản:** 1.0 | **Ngày hiệu lực:** 01/01/2025 | **Đơn vị ban hành:** Ban Điều hành | **Nhóm quyền:** `management`

## 1. Mục đích, phạm vi và nguyên tắc phân quyền

Chính sách này quy định ma trận phân quyền phê duyệt (Delegation of Authority — DoA) và khung quản trị rủi ro điều hành tại Công ty Công nghệ EKA Tech từ ngày 01/01/2025. Mục tiêu trọng tâm là xác lập ranh giới trách nhiệm giữa Hội đồng quản trị, Tổng Giám đốc (CEO), Phó Tổng Giám đốc khối (VP) và trưởng bộ phận nhằm bảo đảm tốc độ vận hành đi đôi với kỷ luật kiểm soát nội bộ.

Chính sách áp dụng cho mọi cam kết chi tiêu, tuyển dụng nhân sự, ký kết hợp đồng thương mại, thuê nhà cung cấp, đầu tư công nghệ và quản trị rủi ro trọng yếu trong toàn doanh nghiệp. Mọi giao dịch vượt thẩm quyền đều phải trình cấp có thẩm quyền phê duyệt bằng văn bản trên hệ thống quản trị trước khi ký kết.

### 1.1 Nguyên tắc kiểm soát bắt buộc

1. **Kiểm tra chéo (Four-Eyes):** Người lập tờ trình không được đồng thời là người phê duyệt cuối cùng. Các quyết định về định biên nhân sự hoặc hợp đồng giá trị lớn phải qua tối thiểu hai cấp thẩm định độc lập.
2. **Cấm chia nhỏ giao dịch:** Nghiêm cấm tách một hợp đồng hoặc gói mua sắm thành nhiều đơn hàng nhỏ để né tránh hạn mức phê duyệt. Bộ phận Tài chính cộng dồn giá trị theo cùng nhà cung cấp trong 12 tháng liên tiếp.
3. **Ủy quyền có thời hạn:** Khi lãnh đạo vắng mặt trên 3 ngày làm việc, việc ủy quyền phải lập thành văn bản, nêu rõ hạn mức và thời hạn, không cho phép ủy quyền lại cho bên thứ ba.
4. **Lưu trữ hồ sơ kiểm toán:** Toàn bộ tờ trình, báo giá so sánh và quyết định phê duyệt được lưu trữ tập trung tối thiểu 5 năm phục vụ kiểm toán.

## 2. Ma trận phân quyền phê duyệt điều hành (Phiên bản 2025)

Ngưỡng giá trị dưới đây tính theo tổng giá trị hợp đồng trước thuế GTGT (đơn vị: VND). Hợp đồng ngoại tệ quy đổi theo tỷ giá bán ra của ngân hàng giao dịch chính tại ngày trình duyệt.

| Nhóm quyết định | Phạm vi / Ngưỡng giá trị | Cấp đề xuất | Cấp thẩm định | Cấp phê duyệt cuối |
| :--- | :--- | :--- | :--- | :--- |
| Tuyển dụng mới (tăng định biên hoặc thay thế) | Nhân viên đến Quản lý cấp trung | Trưởng bộ phận | Phòng Nhân sự (HR) & Tài chính | VP phụ trách khối + Giám đốc Nhân sự (VP + HR) |
| Tuyển dụng cấp lãnh đạo | Từ cấp Giám đốc (Director) trở lên | VP phụ trách khối | HR & CFO | Tổng Giám đốc (CEO) |
| Hợp đồng đối tác / nhà cung cấp nhỏ | Đến 100 triệu VND | Trưởng bộ phận | Mua sắm | VP phụ trách khối |
| Hợp đồng đối tác / nhà cung cấp trung bình | Trên 100 triệu đến 300 triệu VND | Trưởng bộ phận | CFO & Pháp chế | VP phụ trách khối + CFO |
| Hợp đồng đối tác / nhà cung cấp lớn | Trên 300 triệu VND | VP phụ trách khối | CFO & Pháp chế | Tổng Giám đốc (CEO) |
| Hợp đồng bán hàng chuẩn | Chiết khấu <= 15% bảng giá | Quản lý Kinh doanh | Tài chính doanh thu | VP Kinh doanh (CRO) |
| Hợp đồng bán hàng ngoại lệ | Chiết khấu > 15% hoặc sửa trách nhiệm | VP Kinh doanh | Pháp chế & CFO | Tổng Giám đốc (CEO) |
| Chi đầu tư (CapEx) ngoài ngân sách | Trên 200 triệu VND | VP phụ trách khối | CFO | CEO (trên 2 tỷ VND trình HĐQT) |

### 2.1 Quy định về phê duyệt tuyển dụng nhân sự mới

Trong năm 2025, mọi yêu cầu phê duyệt tuyển dụng mới (bao gồm vị trí tăng định biên và tuyển thay thế) bắt buộc phải có đồng phê duyệt của VP phụ trách khối và Giám đốc Nhân sự (VP + HR). Tờ trình tuyển dụng phải nêu rõ bản mô tả công việc, bậc lương dự kiến và xác nhận thuộc kế hoạch định biên năm. Với vị trí ngoài định biên năm, hồ sơ cần bổ sung xác nhận nguồn ngân sách từ Giám đốc Tài chính (CFO) trước khi phát hành thư mời nhận việc.

### 2.2 Quy định về phê duyệt hợp đồng đối tác

Mọi hợp đồng đối tác thương mại, hợp đồng mua sắm phần mềm, dịch vụ tư vấn hoặc phân phối có tổng giá trị trên 300 triệu VND bắt buộc trình Tổng Giám đốc (CEO) phê duyệt trước khi ký. Hồ sơ trình ký phải kèm báo cáo so sánh tối thiểu hai nhà cung cấp (trừ trường hợp độc quyền có xác nhận của CFO), đánh giá năng lực triển khai và ý kiến rà soát sơ bộ điều khoản thương mại. Hợp đồng có điều khoản tự động gia hạn được cộng dồn toàn bộ kỳ hạn gốc và ít nhất một kỳ gia hạn kế tiếp khi tính ngưỡng 300 triệu VND.

## 3. Khung quản trị rủi ro điều hành

EKA Tech áp dụng mô hình ba tuyến bảo vệ nhằm nhận diện, định lượng và giảm thiểu bốn nhóm rủi ro cốt lõi: chiến lược — thị trường, vận hành — công nghệ, tài chính — dòng tiền và pháp lý — tuân thủ.

### 3.1 Phân loại mức độ rủi ro và thời hạn báo cáo

Điểm rủi ro trong Sổ đăng ký Rủi ro Công ty được xác định bằng tích giữa xác suất xảy ra (1–5) và mức độ tác động (1–5).

| Mức độ rủi ro | Điểm | Tác động tài chính ước tính | Chủ sở hữu | Yêu cầu báo cáo & xử lý |
| :--- | :--- | :--- | :--- | :--- |
| Thấp (Low) | 1–4 | Dưới 100 triệu VND | Trưởng bộ phận | Tổng hợp tại báo cáo vận hành quý |
| Trung bình (Medium) | 5–9 | 100 – 500 triệu VND | VP phụ trách khối | Lập phương án giảm thiểu trong 15 ngày làm việc |
| Cao (High) | 10–15 | Trên 500 triệu – 2 tỷ VND | VP khối + CFO / Pháp chế | Báo cáo CEO trong 48 giờ; cập nhật mỗi 2 tuần |
| Nghiêm trọng (Critical) | 16–25 | Trên 2 tỷ VND hoặc gián đoạn diện rộng | Tổng Giám đốc (CEO) | Báo cáo dưới 4 giờ; thông báo Chủ tịch HĐQT trong 24 giờ |

### 3.2 Nhịp rà soát rủi ro định kỳ (Chu kỳ 2025)

Theo Phiên bản 1.0 năm 2025, Ban Điều hành rà soát toàn diện Sổ đăng ký Rủi ro định kỳ hàng quý vào tuần cuối trước kỳ họp Hội đồng quản trị. Phòng Tài chính và Pháp chế tổng hợp danh mục 10 rủi ro hàng đầu, tiến độ khắc phục điểm kiểm soát và báo cáo các trường hợp ngoại lệ phân quyền phát sinh trong quý.

## 4. Xử lý ngoại lệ, kỷ luật và hiệu lực

Trường hợp cần phê duyệt khẩn cấp do sự cố vận hành nghiêm trọng, Tổng Giám đốc có thể chấp thuận qua kênh xác thực và yêu cầu hoàn thiện hồ sơ hệ thống trong vòng 48 giờ làm việc. Mọi hành vi ký hợp đồng vượt ngưỡng 300 triệu VND không trình CEO, tuyển dụng thiếu phê duyệt VP + HR hoặc chia nhỏ giao dịch đều bị xử lý kỷ luật nghiêm theo Nội quy lao động. Chính sách có hiệu lực từ ngày 01/01/2025 và được đánh giá cập nhật thường niên.
````

---

## 14. `MGT-STR-001_v1`

- **Item ID:** `MGT-STR-001_v1` ([MGT-STR-001_v1.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-STR-001_v1.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: pdf`
- **Version:** `1`
- **Effective date:** `2025-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `7200c7e2944503ccecec163590acfba4fcadf6ca4a117f91e8ca246299ca2be1`
- **Tóm tắt / Diff ngắn:** Phiên bản lịch sử v1 (effective `2025-01-01`), giữ nguyên chính sách năm 2025.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-STR-001
title: "EKA Tech 2025–2027 Strategic Roadmap and OKR Governance"
language: en
group_slugs: ["management"]
version: 1
effective_from: "2025-01-01"
target_format: pdf
fixture_kind: standard
length_exception_reason: null
---

# EKA Tech 2025–2027 Strategic Roadmap and OKR Governance

**Document Control:** `MGT-STR-001` | **Version:** 1.0 | **Effective Date:** January 1, 2025 | **Owner:** Chief Executive Officer & Strategy Office | **Audience:** Executive Management (`management`)

## 1. Executive Mandate and Strategic Horizon

This policy establishes the three-year strategic direction, investment allocation principles, and Objectives and Key Results (OKR) governance framework for EKA Tech covering fiscal years 2025 through 2027. The roadmap aligns product engineering, commercial expansion, customer success, and corporate operations under a unified operating cadence designed to scale EKA Tech from a mid-market knowledge management vendor into a category-defining enterprise platform.

During the 2025–2027 planning window, EKA Tech commits to disciplined, capital-efficient expansion. Management establishes a headline company-wide target ARR growth rate of 35% year-over-year across the planning horizon, paired with strict operating margin guardrails and net dollar retention discipline. All departmental budgets, headcount requisitions, and product discovery initiatives must trace directly to one of the company's three core product pillars or enabling operational foundations defined in this document.

### 1.1 Guiding Strategic Principles

Executive decision-making across all business units is governed by four non-negotiable operating principles:

1. **Enterprise Reliability First:** New feature velocity must never compromise uptime guarantees, tenant isolation, or audit traceability for regulated customers in financial services, manufacturing, and healthcare.
2. **Focused Portfolio Investment:** Research and development capacity is allocated strictly across three defined product pillars rather than fragmented custom client builds. Custom professional services engagements exceeding 200 engineering hours require Chief Product Officer and Chief Financial Officer sign-off.
3. **Evidence-Based Resource Reallocation:** Capital and headcount are reviewed quarterly against verified Key Result attainment. Underperforming initiatives that fail to achieve a 0.50 OKR confidence score for two consecutive quarters enter mandatory executive restructuring or sunsetting review.
4. **Transparent Cross-Functional Alignment:** Departmental goals are published internally to the leadership team prior to quarter start to expose cross-team dependencies, shared engineering bottlenecks, and go-to-market readiness gaps before commitments lock.

## 2. Three Core Product Pillars (2025–2027)

For the 2025–2027 roadmap cycle, EKA Tech organizes its product portfolio, engineering squads, and commercial positioning around exactly three product pillars. Each pillar is led by a designated Vice President of Product or Engineering Director accountable for adoption metrics, renewal contribution, and technical debt ratios.

### 2.1 Pillar One: Core Enterprise Knowledge Repository and Search

The foundational pillar delivers high-throughput document ingestion, structured taxonomy management, role-based access enforcement, and hybrid lexical-semantic retrieval across multilingual enterprise repositories. Priority milestones for 2025–2027 include sub-second search latency at ten million indexed documents per tenant, automated version lineage tracking, and native parsers for legacy office suites, PDFs, and technical schematics.

### 2.2 Pillar Two: Enterprise Workflow and Ecosystem Integrations

The integration pillar connects EKA Tech seamlessly into daily operational systems of record, including identity providers, ticketing platforms, collaboration hubs, and document management suites. Engineering deliverables center on real-time webhook synchronization, bi-directional permission mirroring with enterprise directories, and low-code connector templates that reduce average customer onboarding duration from eight weeks to under three weeks.

### 2.3 Pillar Three: Governance, Compliance, and Audit Analytics

The third pillar equips risk officers, legal counsel, and IT administrators with granular visibility into how institutional knowledge is accessed, updated, and retained. Roadmap priorities encompass immutable audit trails, automated retention schedule enforcement, stale-policy detection alerts, and executive readiness dashboards tailored for internal compliance reviews.

### 2.4 Strategic Roadmap Milestones and Financial Targets

The table below summarizes EKA Tech's baseline financial targets and flagship deliverables across the 2025–2027 strategic window.

| Fiscal Year | Target ARR Growth | Primary Product Pillar Focus | Commercial Expansion Focus | Target Gross Retention | Capital Allocation Split (P1 / P2 / P3) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| FY 2025 | 35% YoY | Core Search latency & multilingual parser maturity | Domestic enterprise & upper mid-market accounts | >= 91% | 45% / 30% / 25% |
| FY 2026 | 35% YoY | Real-time permission sync & connector marketplace | Multi-subsidiary conglomerates & regulated sectors | >= 92% | 35% / 40% / 25% |
| FY 2027 | 35% YoY | Automated compliance reporting & retention engine | Cross-border enterprise accounts via channel partners | >= 93% | 30% / 35% / 35% |

## 3. Capital Allocation and Portfolio Budgeting

Annual operating plans translate the three-year roadmap into binding fiscal budgets. The Strategy Office and Finance team partition total Research and Development expenditure into three investment buckets: 65% committed to core roadmap execution across the three product pillars, 20% dedicated to platform reliability, security hardening, and technical debt remediation, and 15% reserved for exploratory customer-validated prototypes.

Any proposed reallocation shifting more than 10% of quarterly engineering capacity between pillars requires a formal Change Request presented to the Executive Leadership Team (ELT). Requests must include customer revenue impact modeling, opportunity cost analysis for displaced deliverables, and dependency sign-off from affected functional leaders. Unplanned feature commitments made by commercial teams without Product Leadership approval are prohibited and will not bypass sprint planning gates.

## 4. OKR Architecture and Cascading Rules

EKA Tech utilizes a structured two-tier Objectives and Key Results methodology to bridge multi-year strategy with quarterly execution. Company-level OKRs are established annually with quarterly checkpoints, while functional and squad-level OKRs operate strictly on a quarterly cycle.

### 4.1 Structural Standards for Objectives and Key Results

To prevent vanity metrics and task-list proliferation, every drafted OKR must adhere to strict formulation standards reviewed by the Strategy Office prior to publication:

- **Objectives:** Qualitative, memorable statements of strategic intent limited to a maximum of three to four Objectives per organizational unit per quarter. Objectives must articulate measurable business value rather than routine operational maintenance.
- **Key Results:** Quantitative, time-bound outcome indicators bounded between three and five Key Results per Objective. Binary completion milestones ("launch feature X") are acceptable only when paired with adoption, latency, or revenue-impact Key Results.
- **Committed vs. Aspirational Tagging:** Every Key Result is explicitly labeled as either `Committed` (expected attainment of 1.0, tied to contractual or financial commitments) or `Aspirational` (stretch target where 0.70 attainment represents strong performance).
- **Single-Threaded Ownership:** Each Objective and Key Result carries exactly one named executive or functional owner. Shared accountability without a single escalation owner is rejected during OKR calibration.

### 4.2 Quarterly OKR Operating Cadence and Review Schedule

Execution discipline relies on predictable operating rhythms. EKA Tech mandates that the formal quarterly OKR review takes place on the last Friday of each quarter, chaired by the Chief Executive Officer with mandatory attendance from all Vice Presidents, Department Heads, and the Strategy Office Lead.

| Cadence Milestone | Timing | Chair / Facilitator | Required Participants | Mandatory Output Artifact |
| :--- | :--- | :--- | :--- | :--- |
| Next-Quarter Draft Circulation | Week 11 of current quarter (Monday) | Strategy Office | VPs and Department Heads | Draft OKR deck with cross-team dependency map |
| Dependency & Capacity Alignment | Week 12 of current quarter (Wednesday) | COO & CPO | Functional Leaders & Finance Partner | Conflict-resolved OKR slate and resource sign-off |
| Quarterly OKR Review & Scoring | Last Friday of each quarter | CEO | Full Executive Leadership Team | Final graded OKR scorecard (0.0–1.0) & lessons log |
| Company-Wide Cascade Briefing | First Tuesday of new quarter | CEO & Functional VPs | All People Managers | Published locked OKRs in internal strategy portal |
| Mid-Quarter Confidence Check | Week 6 of current quarter (Thursday) | COO | OKR Owners & Strategy Office | Red/Amber/Green variance memo & recovery actions |

## 5. Scoring Methodology, Escalation, and Remediation

At the quarterly OKR review on the last Friday of each quarter, every Key Result is scored on a decimal scale from 0.00 to 1.00 using audited data pulled directly from EKA Tech's finance, CRM, and product telemetry systems. Self-reported estimates without system-of-record backing are not accepted for official grading.

### 5.1 Grading Thresholds and Executive Action Triggers

- **0.70 to 1.00 (On Target / Exceeded):** Goal met or exceeded expectations. For `Committed` Key Results scoring below 0.90, owners still submit a brief root-cause note explaining the residual gap.
- **0.40 to 0.69 (Partial Attainment — Recovery Required):** Progress achieved, but material execution friction or market shifts prevented full realization. The owner must present a five-point remediation plan within five business days specifying whether the Key Result carries forward, is rescoped, or is retired.
- **0.00 to 0.39 (Critical Miss — Formal Escalation):** Triggers an immediate executive post-mortem facilitated by the Strategy Office. Structural blockers—such as underestimated integration complexity, hiring shortfalls, or customer churn patterns—must be documented and incorporated into next quarter's risk register.

### 5.2 Mid-Quarter Intervention Protocol

During the Week 6 Mid-Quarter Confidence Check, owners assign each Key Result a forward-looking confidence score from 1 to 10. Any `Committed` Key Result falling to a confidence rating of 5 or below triggers an automatic cross-functional tiger-team review within 72 hours. Permitted mid-quarter interventions include temporary squad reallocation, vendor escalation, scope de-risking, or executive customer outreach. Changing a Key Result target downward mid-quarter solely to manufacture a green score is strictly prohibited; targets remain frozen in the baseline record, while authorized scope pivots are logged as an annotated addendum.

## 6. Governance Roles, Strategy Reviews, and Policy Maintenance

The Chief Executive Officer holds ultimate authority over strategic direction and annual OKR approval, subject to Board of Directors endorsement of the annual operating plan. The Strategy Office maintains the canonical OKR ledger, audits quarterly telemetry submissions, and publishes the executive quarterly retrospective within three business days following the quarterly OKR review.

This roadmap document (`MGT-STR-001`) undergoes a comprehensive annual refresh every fourth quarter to incorporate updated market intelligence, competitive shifts, customer adoption signals, and multi-year financial performance. Material changes to product pillars, annual ARR growth targets, geographic expansion timelines, or governance bodies are issued as a formally versioned superseding edition approved by the Executive Leadership Team and archived in accordance with EKA Tech's document lifecycle retention standards.
````

---

## 15. `MGT-VEN-001_v1`

- **Item ID:** `MGT-VEN-001_v1` ([MGT-VEN-001.md](file:///Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)/data/synthetic/sources/management/MGT-VEN-001.md))
- **Metadata:** `item_type: corpus_doc` · `language: en` · `format: md`
- **Version:** `1`
- **Effective date:** `2026-01-01`
- **ACL:** `["management"]`
- **Content SHA-256:** `4d326cb15a31d8823b2df213f9621b3188f5571d64b75fbce21c326fc42a7b8a`
- **Tóm tắt / Diff ngắn:** Tài liệu chính sách chuẩn còn lại chưa duyệt.
- **Vấn đề thực chất còn tồn tại:** Không có mâu thuẫn thực chất.

### Toàn văn tài liệu

````markdown
---
fixture_id: MGT-VEN-001
title: "Strategic Vendor Risk Assessment and Data Processing Agreement Policy"
language: en
group_slugs: ["management"]
version: 1
effective_from: "2026-01-01"
target_format: md
fixture_kind: standard
length_exception_reason: null
---

# Strategic Vendor Risk Assessment and Data Processing Agreement Policy

**Document Control:** `MGT-VEN-001` | **Version:** 1.0 | **Effective Date:** January 1, 2026 | **Owner:** Chief Information Security Officer & General Counsel | **Audience:** Executive Management (`management`)

## 1. Policy Objective and Governance Scope

Third-party cloud infrastructure providers, artificial intelligence model hosts, observability platforms, identity suites, and specialized consulting firms form an integral extension of EKA Tech's enterprise delivery surface. While external vendors accelerate engineering velocity and APAC commercialization, unvetted suppliers introduce severe operational, security, and regulatory liability. This policy (`MGT-VEN-001`) establishes EKA Tech's mandatory risk tiering framework, onboarding due diligence gates, ongoing assurance reviews, and Data Processing Agreement (DPA) contractual standards.

This policy applies globally to every prospective and active vendor, SaaS tool, sub-processor, and independent contractor that either (a) accesses, processes, transmits, or stores EKA Tech corporate data or customer tenant data, (b) integrates into EKA Tech's production infrastructure or CI/CD pipelines, or (c) provides operational services whose disruption would impact customer service levels or financial reporting integrity. Shadow IT procurement via corporate credit cards without completing vendor risk intake is strictly prohibited.

### 1.1 Core Third-Party Governance Principles

1. **Risk-Proportional Assurance:** Security review depth, contractual protections, and reassessment frequency scale directly with data sensitivity and operational criticality rather than invoice amount alone.
2. **No Data Flow Before DPA Execution:** Zero production customer data, Confidential internal records, or employee personal data may be transmitted to a third party until a compliant Data Processing Agreement is countersigned by Legal.
3. **Zero Training on Customer or Corporate Data:** All AI, LLM inference, analytics, and search sub-processors must contractually warrant zero retention for model training and strict logical tenant isolation.
4. **Continuous Lifecycle Accountability:** Every approved vendor is assigned an internal Executive Business Owner accountable for annual reassessment completion, access revocation upon termination, and sub-processor change approvals.

## 2. Vendor Risk Tiering Framework

During procurement intake, the Security Risk team and Procurement Office jointly assign every vendor into one of three risk tiers (Tier-A, Tier-B, or Tier-C) based on data classification exposure, production connectivity, business continuity dependency, and annual contract value. Where criteria span multiple tiers, the highest applicable risk tier governs automatically.

| Vendor Risk Tier | Qualification Criteria | Onboarding Security Review | Ongoing Assurance Cadence | Required Executive Approval |
| :--- | :--- | :--- | :--- | :--- |
| Tier-A (Critical / High Risk) | Processes customer tenant data, Restricted/Confidential internal data, hosts production infrastructure or AI APIs, or annual spend > 500M VND | Full security questionnaire, architecture & encryption review, SOC 2 Type II / ISO 27001 verification, Legal DPA & CISO sign-off | Mandatory annual SOC 2 Type II or ISO/IEC 27001 review + quarterly sub-processor monitoring | CEO + Legal + CISO (per `MGT-GOV-001` v2) |
| Tier-B (Moderate Risk) | Processes Internal business data (non-customer), integrates via scoped OAuth/API with corporate SaaS, or spend 100M–500M VND | Standard security checklist, independent pen-test summary or compliance attestation, Legal DPA if personal data involved | Biennial (every 24 months) security review or triggered upon major service change | VP Business Owner + CFO + CISO |
| Tier-C (Low Risk) | Public data only, no system integration, no personal or customer data access, and annual spend <= 100M VND | Streamlined procurement verification and standard terms review | Reviewed at contract renewal | Department Head + Procurement |

### 2.1 Mandatory Annual Assurance for Tier-A Vendors

All Tier-A vendors require an annual SOC 2 Type II or ISO/IEC 27001 review conducted by EKA Tech's Information Security team no later than thirty calendar days prior to the vendor's renewal window or attestation expiration date. During the annual review, the vendor must furnish:

- A current, unaltered SOC 2 Type II audit report (covering at minimum Security, Availability, and Confidentiality Trust Services Criteria) or an accredited ISO/IEC 27001:2022 certificate accompanied by the Statement of Applicability (SoA).
- A formal bridge letter covering any gap exceeding 90 days between the audit period end date and EKA Tech's review date.
- Summary results of the vendor's most recent independent third-party penetration test and evidence that all Critical and High findings were remediated within contractual timelines.
- An updated list of fourth-party sub-processors, hosting regions, and business continuity test summaries.

If a Tier-A vendor fails to provide valid SOC 2 Type II or ISO/IEC 27001 evidence, discloses qualified audit opinions with unmitigated control exceptions, or refuses remediation milestones, the CISO must escalate the vendor to the Monthly Executive Risk Committee within 15 business days with an exit or compensating-control plan.

## 3. Mandatory Data Processing Agreement (DPA) Standards

Whenever a vendor processes personal data of EKA Tech employees, corporate contacts, or enterprise customer tenants, EKA Tech's standard Data Processing Agreement (or an approved vendor DPA redlined by Legal to meet equivalent protections) must be executed alongside the Master Services Agreement.

### 3.1 Non-Negotiable Contractual Clauses

Legal counsel will reject any vendor DPA that omits or materially weakens the mandatory protections summarized below.

| DPA Clause Domain | Mandatory EKA Tech Standard | Deviation / Escalation Authority |
| :--- | :--- | :--- |
| Breach Notification SLA | Mandatory 72-hour breach notification clause from vendor discovery of any confirmed or reasonably suspected security incident affecting EKA Tech or customer data | Non-negotiable (no waiver permitted; target 24–48h for Tier-A, strict maximum 72 hours) |
| Data Usage & AI Restriction | Processing strictly limited to documented instructions; explicit prohibition on selling data or training foundation/ML models on EKA Tech inputs or outputs | Non-negotiable |
| Encryption & Access Controls | AES-256 encryption at rest, TLS 1.3 in transit, strict RBAC, MFA for vendor privileged personnel, and tenant logical isolation | CISO written compensating-control exception only |
| Sub-Processor Governance | Minimum 30 calendar days advance written notice before adding or replacing sub-processors, with right to object and terminate without penalty | General Counsel only |
| Data Residency & Cross-Border Transfers | Explicit hosting region lock (e.g., Vietnam or Singapore APAC cluster) and Standard Contractual Clauses / regional transfer safeguards | General Counsel + CISO |
| Deletion & Return at Termination | Certified secure deletion or return of all data and backups within 30 calendar days of contract termination, accompanied by written deletion certificate | General Counsel only |
| Audit & Inspection Rights | Annual right to review independent audit reports (SOC 2 / ISO 27001) and conduct targeted forensic audit following a material security incident | CISO + General Counsel |

### 3.2 Enforcement of the 72-Hour Breach Notification Clause

A mandatory 72-hour breach notification clause must be incorporated in all Data Processing Agreements executed by EKA Tech without exception. To ensure EKA Tech can uphold its own enterprise customer commitments and statutory privacy obligations across Vietnam Decree 13/2023/ND-CP, Singapore PDPA, and global frameworks, every vendor DPA must obligate the supplier to notify `security-incidents@ekatech.example` within no more than 72 hours of becoming aware of a personal data or confidential data breach.

Notification payloads must specify the incident discovery timestamp, affected systems and data categories, estimated record counts, containment steps already executed, and a named 24/7 vendor incident contact. Vendors attempting to delay notification clocks until "full forensic completion" or "final root-cause confirmation" will not pass Legal redline clearance.

## 4. Vendor Onboarding Workflow and Lifecycle Governance

Onboarding any Tier-A or Tier-B supplier follows a sequential four-gate workflow tracked inside EKA Tech's Procurement and Vendor Risk Portal:

1. **Gate 1 — Business Justification and Intake:** The sponsoring Business Owner submits functional scope, data types processed, integration architecture, expected annual spend, and exit switching costs.
2. **Gate 2 — Security and Privacy Assessment:** Information Security assigns the vendor tier, evaluates SOC 2 Type II / ISO 27001 artifacts, inspects encryption and API permission scopes (enforcing least-privilege OAuth tokens), and logs any required pre-go-live remediation conditions.
3. **Gate 3 — Commercial and Legal Contracting:** Finance validates budget alignment and multi-year pricing caps while Legal negotiates the MSA, SLA credits, liability caps, and mandatory DPA containing the 72-hour breach notification clause.
4. **Gate 4 — Final Authorization and Provisioning:** Contracts meeting thresholds defined in `MGT-GOV-001` (v2) route to CEO + Legal sign-off. Only after executed signatures are uploaded does IT Operations provision production credentials, SSO federation, or network allow-lists.

### 4.1 Fourth-Party Risk and Sub-Processor Register

EKA Tech maintains a public-facing Enterprise Sub-Processor Register updated at least 30 days prior to authorizing any new Tier-A sub-processor touching customer data. When an existing Tier-A vendor notifies EKA Tech of a downstream fourth-party sub-processor change, the Security Risk team conducts an expedited 10-day impact evaluation. If the proposed fourth party operates in a prohibited jurisdiction or lacks baseline security controls, Legal exercises EKA Tech's contractual objection right immediately.

## 5. Offboarding, Access Revocation, and Policy Compliance

When a vendor relationship ends—whether through scheduled non-renewal, vendor consolidation, or termination for cause due to failed annual SOC 2 / ISO 27001 reviews—the Business Owner initiates formal offboarding at least 30 days before termination. IT Operations and Security revoke all API keys, OAuth grants, SSO applications, service accounts, and firewall rules within 24 hours of contract expiration. Legal tracks receipt of the vendor's mandatory Certificate of Data Destruction within 30 calendar days and archives it in the vendor compliance vault for five years.

Any employee onboarding an unapproved vendor that handles Internal, Confidential, or Restricted data without completing this review process violates EKA Tech corporate governance policy. Exception metrics and Tier-A annual review completion rates are reported monthly to the Executive Risk Committee and quarterly to the Board Audit and Risk review.
````
