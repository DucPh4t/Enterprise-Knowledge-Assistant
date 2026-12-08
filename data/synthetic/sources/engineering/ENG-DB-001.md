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
