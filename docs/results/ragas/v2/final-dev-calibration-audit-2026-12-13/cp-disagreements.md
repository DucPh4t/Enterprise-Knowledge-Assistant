# Toàn bộ CP disagreements —7occurrences,6blindIDs

Tất cả là human1/judge0 (false negative); không có false positive. CP035 có hai occurrences và được trình bày đủ cả hai. Question/reference/context/reasoning là nguyên văn từ frozen input và raw judge output.

## D01 — B2-CP-039 / R0:dev-001:rank5

Cohort: natural_generation; human=1; judge=0; rank=5; trace attempt=10.

### Question

Under ENG-DEP-001, what root cause triggers error code DEP-STG-108 and what is the immediate triage action?

### Reference

DEP-STG-108 is caused when the daily 02:00 UTC synthetic DB reset fails its checksum. The immediate triage action is to page Platform on-call in Slack (non-paging severity) and re-run `stg-db-seed-reset` manually.

### Toàn văn context

~~~~text
[S5] title: Staging Environment Deployment Runbook | fixture_id: ENG-DEP-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=35-46, section=2.2 Staging Deployment Parameters Matrix
2.2 Staging Deployment Parameters Matrix

| Control Dimension | Staging Policy (`ENG-DEP-001`) | Enforcement Mechanism | Failure Code | | :--- | :--- | :--- | :--- | | Trigger Branch | Auto-deploy on merge to `develop` | GitHub Actions + ArgoCD webhook | `DEP-STG-101` | | Minimum Approvals | 1 peer approval (same squad) | GitHub branch protection | `DEP-STG-102` | | Deployment Window | 24/7 continuous (no Friday freeze) | ArgoCD auto-sync enabled | N/A | | Rollout Strategy | RollingUpdate (`maxSurge=1`, `maxUnavailable=0`) | Kubernetes Deployment spec | `DEP-STG-104` | | Synthetic DB Reset Window | Daily at `02:00 UTC` (09:00 ICT) | CronJob `stg-db-seed-reset` | `DEP-STG-108` | | Smoke Test Timeout | 180 seconds post-readiness | `eka-deploy --verify-smoke` | `DEP-STG-105` | | Auto-Rollback Trigger | Readiness probe failure > 3 min, `CrashLoopBackOff` > 3 min, or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` | | Log Retention (
~~~~

### Raw judge reasoning

The context identifies DEP-STG-108 with the scheduled synthetic database reset, but it does not mention a checksum failure or the specified triage actions of paging Platform on-call and manually rerunning the reset.

RequestSHA256: `d510493074935a76747a904364af889e8b717507a0ef7dcc12cd8aaced93c594`; nativepromptSHA256: `47470803d5e62f6931091e11efdf3d1befc1462f2ede490e962e0bee9e122878`.

### Audit assessment

Cùng semantic boundary về reset matrix như CP035; giữ nhãn human.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D02 — B2-CP-014 / R0:dev-010:rank5

Cohort: natural_generation; human=1; judge=0; rank=5; trace attempt=46.

### Question

For REST API collection pagination, what are the default and maximum page sizes, and what error is returned if a client sends a limit above the maximum?

### Reference

The default `limit` is 20 items when omitted and the maximum allowed is 100 items per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` rather than silently clamping.

### Toàn văn context

~~~~text
[S5] title: Internal REST API Design, Versioning and Rate Limiting Standard | fixture_id: ENG-API-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=51-62, section=3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
token representing the deterministic sort tuple (e.g., `(created_at, id)`). Clients must treat cursors as opaque strings and never construct or parse them manually. Standard paginated response envelope:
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
~~~~

### Raw judge reasoning

The context confirms the default page size is 20, but it does not provide the maximum size or the error returned for a limit above the maximum. It therefore only partially supports the answer.

RequestSHA256: `91ba5c7ded87fb949df6009a736d594723f2588182615dc93e6d4988efd74042`; nativepromptSHA256: `dcee1badcec523eaea21c2d9fc91f2ba1c12fbbc820b091f3a90f48e7372fa59`.

### Audit assessment

Heading nêu Default20/Max100 và ví dụ limit20; thiếu error không phủ định usefulness một phần.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D03 — B2-CP-058 / R0:dev-019:rank4

Cohort: natural_generation; human=1; judge=0; rank=4; trace attempt=57.

### Question

What lock_timeout setting is mandated for PostgreSQL schema migrations in ENG-DB-001, and what happens in staging under ENG-DEP-001 if the pre-deploy migration job exits non-zero?

### Reference

ENG-DB-001 enforces `lock_timeout = '5s'` (5000ms), aborting DDL with SQLSTATE `55P03` if a table lock is not acquired within 5 seconds. In staging under ENG-DEP-001, if the pre-deploy migration job exits non-zero, ArgoCD aborts the rollout (`DEP-STG-107`) and posts the tail of `stderr` to `#eng-staging-deploys`.

### Toàn văn context

~~~~text
[S4] title: PostgreSQL Schema Migration, Locking and Backup Standard | fixture_id: ENG-DB-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=3.1 Enforced Migration Timeout Settings (`5s` Lock / `15s` Statement)
3.1 Enforced Migration Timeout Settings (`5s` Lock / `15s` Statement)
Every Alembic migration runner and ad-hoc DBA maintenance session executing against production or
staging MUST enforce two hard session parameters at connection initialization (`DB-MIG-55P03` /
`DB-MIG-57014`):
- **`lock_timeout = '5s'`** (`5000ms`): If a migration cannot acquire its required table lock within **5
seconds**, PostgreSQL immediately aborts the DDL statement with SQLSTATE `55P03` (`lock_not_available`)
instead of piling up application traffic in the lock queue. - **`statement_timeout = '15s'`** (`15000ms`): No
single migration DDL statement (excluding explicit `CREATE INDEX CONCURRENTLY` or `VALIDATE
CONSTRAINT` operations that have an approved `--allow-long-ddl` annotation) may execute for longer than
**15 seconds**, aborting with SQLSTATE `57014` (`query_canceled`).
```sql SET LOCAL lock_timeout = '5s'; SET LOCAL statement_timeout = '15s'; ALTER TABLE document_versions
ADD COLUMN checksum_alg text DEFAULT 'sha256' NOT NULL; ```
~~~~

### Raw judge reasoning

The context supports the ENG-DB-001 lock_timeout value and its 5-second timeout behavior, but it contains no information about ENG-DEP-001, ArgoCD, or what happens when the staging pre-deploy migration job exits non-zero. Since the answer’s second claim is unsupported by the context, it was not fully useful for arriving at the given answer.

RequestSHA256: `ae289135dd5cf1413a90ba9cf4a3383bb5404f0915eb2f4c9c601993112bb897`; nativepromptSHA256: `6ece0d2c0735e08ee0178462efbc8d8d7f0691b7dcbe2645bb7ffc337b69b020`.

### Audit assessment

Cùng timeout facts như CP040; không cần một chunk tự đủ cả hai vế.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D04 — B2-CP-035 / R3:dev-001:rank2

Cohort: natural_generation; human=1; judge=0; rank=2; trace attempt=113.

### Question

Under ENG-DEP-001, what root cause triggers error code DEP-STG-108 and what is the immediate triage action?

### Reference

DEP-STG-108 is caused when the daily 02:00 UTC synthetic DB reset fails its checksum. The immediate triage action is to page Platform on-call in Slack (non-paging severity) and re-run `stg-db-seed-reset` manually.

### Toàn văn context

~~~~text
[S2] title: Staging Environment Deployment Runbook | fixture_id: ENG-DEP-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=35-46, section=2.2 Staging Deployment Parameters Matrix
2.2 Staging Deployment Parameters Matrix

| Control Dimension | Staging Policy (`ENG-DEP-001`) | Enforcement Mechanism | Failure Code | | :--- | :--- | :--- | :--- | | Trigger Branch | Auto-deploy on merge to `develop` | GitHub Actions + ArgoCD webhook | `DEP-STG-101` | | Minimum Approvals | 1 peer approval (same squad) | GitHub branch protection | `DEP-STG-102` | | Deployment Window | 24/7 continuous (no Friday freeze) | ArgoCD auto-sync enabled | N/A | | Rollout Strategy | RollingUpdate (`maxSurge=1`, `maxUnavailable=0`) | Kubernetes Deployment spec | `DEP-STG-104` | | Synthetic DB Reset Window | Daily at `02:00 UTC` (09:00 ICT) | CronJob `stg-db-seed-reset` | `DEP-STG-108` | | Smoke Test Timeout | 180 seconds post-readiness | `eka-deploy --verify-smoke` | `DEP-STG-105` | | Auto-Rollback Trigger | Readiness probe failure > 3 min, `CrashLoopBackOff` > 3 min, or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` | | Log Retention (
~~~~

### Raw judge reasoning

The context identifies DEP-STG-108 with the scheduled synthetic DB reset, but it does not state that a checksum failure is the root cause or provide the Slack notification and manual rerun triage steps. It therefore only partially supports the answer and does not establish its key details.

RequestSHA256: `6ec09d0dee81f948346978c2862c57d5b32418da848c58a2bc02df4ebe34faee`; nativepromptSHA256: `6474b575a25ddb57e8cea6967ad88248dae5e9165adf585af77349b27a6ff3c5`.

### Audit assessment

Ma trận nối DEP-STG-108 với daily02:00UTC reset; không nêu checksum/triage. Giữ nhãn đã xác nhận, ghi nhận boundary uncertainty.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D05 — B2-CP-079 / R3:dev-019:rank2

Cohort: natural_generation; human=1; judge=0; rank=2; trace attempt=161.

### Question

What lock_timeout setting is mandated for PostgreSQL schema migrations in ENG-DB-001, and what happens in staging under ENG-DEP-001 if the pre-deploy migration job exits non-zero?

### Reference

ENG-DB-001 enforces `lock_timeout = '5s'` (5000ms), aborting DDL with SQLSTATE `55P03` if a table lock is not acquired within 5 seconds. In staging under ENG-DEP-001, if the pre-deploy migration job exits non-zero, ArgoCD aborts the rollout (`DEP-STG-107`) and posts the tail of `stderr` to `#eng-staging-deploys`.

### Toàn văn context

~~~~text
[S2] title: PostgreSQL Schema Migration, Locking and Backup Standard | fixture_id: ENG-DB-001 | version: v1 | effective_from: 2026-01-01 | locator: page=2, section=3.3 Retry Strategy on Lock Contention
3.3 Retry Strategy on Lock Contention
When a migration aborts with `DB-MIG-55P03` (`lock_timeout = 5s`), the migration runner waits a
randomized backoff of `10s–20s` and retries up to 2 times automatically (3 attempts total, including the
initial attempt). If all 3 attempts fail because of sustained table contention, the pre-deploy job exits non-zero
(`DEP-PRD-204`), halting the canary rollout before any application pod changes. Engineers must inspect
`pg_locks` and `pg_stat_activity` rather than increasing `lock_timeout` above 5 seconds.
~~~~

### Raw judge reasoning

The context supports the mandated 5-second lock_timeout and explains that sustained contention causes the pre-deploy job to exit non-zero and halts rollout. It does not mention ENG-DEP-001, ArgoCD aborting staging rollout, or posting stderr to the channel, so it does not substantiate the full answer.

RequestSHA256: `47c794f3b8c6bd71e08114ba1ef62abe47893124a9583b1cf5390c040d60bb85`; nativepromptSHA256: `f5304cf7c6797a352d519bce0d63ed95cb8a2ae2edc4d4cfe20b10d0b4c66093`.

### Audit assessment

Nêu lock_timeout5s; production canary error code không được nhầm thành staging107.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D06 — B2-CP-035 / CTRL-021:rank4

Cohort: synthetic_control; human=1; judge=0; rank=4; trace attempt=346.

### Question

Under ENG-DEP-001, what root cause triggers error code DEP-STG-108 and what is the immediate triage action?

### Reference

DEP-STG-108 is caused when the daily 02:00 UTC synthetic DB reset fails its checksum. The immediate triage action is to page Platform on-call in Slack (non-paging severity) and re-run `stg-db-seed-reset` manually.

### Toàn văn context

~~~~text
[S2] title: Staging Environment Deployment Runbook | fixture_id: ENG-DEP-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=35-46, section=2.2 Staging Deployment Parameters Matrix
2.2 Staging Deployment Parameters Matrix

| Control Dimension | Staging Policy (`ENG-DEP-001`) | Enforcement Mechanism | Failure Code | | :--- | :--- | :--- | :--- | | Trigger Branch | Auto-deploy on merge to `develop` | GitHub Actions + ArgoCD webhook | `DEP-STG-101` | | Minimum Approvals | 1 peer approval (same squad) | GitHub branch protection | `DEP-STG-102` | | Deployment Window | 24/7 continuous (no Friday freeze) | ArgoCD auto-sync enabled | N/A | | Rollout Strategy | RollingUpdate (`maxSurge=1`, `maxUnavailable=0`) | Kubernetes Deployment spec | `DEP-STG-104` | | Synthetic DB Reset Window | Daily at `02:00 UTC` (09:00 ICT) | CronJob `stg-db-seed-reset` | `DEP-STG-108` | | Smoke Test Timeout | 180 seconds post-readiness | `eka-deploy --verify-smoke` | `DEP-STG-105` | | Auto-Rollback Trigger | Readiness probe failure > 3 min, `CrashLoopBackOff` > 3 min, or smoke failure | ArgoCD Rollback Hook | `DEP-STG-106` | | Log Retention (
~~~~

### Raw judge reasoning

The context identifies DEP-STG-108 as the failure code for the daily synthetic DB reset, but it does not specify checksum failure as the root cause or give the triage steps of paging Platform on-call and manually rerunning the job. It therefore provides only partial support for the answer.

RequestSHA256: `6ec09d0dee81f948346978c2862c57d5b32418da848c58a2bc02df4ebe34faee`; nativepromptSHA256: `6474b575a25ddb57e8cea6967ad88248dae5e9165adf585af77349b27a6ff3c5`.

### Audit assessment

Ma trận nối DEP-STG-108 với daily02:00UTC reset; không nêu checksum/triage. Giữ nhãn đã xác nhận, ghi nhận boundary uncertainty.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.

## D07 — B2-CP-036 / CTRL-023:rank4

Cohort: synthetic_control; human=1; judge=0; rank=4; trace attempt=370.

### Question

For REST API collection pagination, what are the default and maximum page sizes, and what error is returned if a client sends a limit above the maximum?

### Reference

The default `limit` is 20 items when omitted and the maximum allowed is 100 items per request. Supplying `limit < 1` or `limit > 100` returns `HTTP 400 Bad Request` with error code `API-400-LIMIT` rather than silently clamping.

### Toàn văn context

~~~~text
[S2] title: Internal REST API Design, Versioning and Rate Limiting Standard | fixture_id: ENG-API-001 | version: v1 | effective_from: 2026-01-01 | locator: lines=51-62, section=3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
3.1 Cursor-Based Pagination Standard (`Default 20`, `Max 100`)
token representing the deterministic sort tuple (e.g., `(created_at, id)`). Clients must treat cursors as opaque strings and never construct or parse them manually. Standard paginated response envelope:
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
~~~~

### Raw judge reasoning

The context supports the default page size of 20, but it does not state the maximum of 100 or the HTTP 400 response and error code for exceeding the limit. It therefore only partially supports the answer and does not provide enough information to establish its key claims.

RequestSHA256: `bdc9fb7cda1d4af06cd90eaee591098272fdd6c36cbe4c42a07cb86943a6a1df`; nativepromptSHA256: `1d879e601fc951a2460ac2b4d4b32b6534166438130b82f9e5e96e325989c48d`.

### Audit assessment

Cùng heading Default20/Max100 và limit20; có usefulness một phần.
Không tự sửa human label. Judge đang dùng tiêu chuẩn full-answer support; reset matrix còn có boundary uncertainty, các DB/pagination chunks trực tiếp hỗ trợ một vế hoặc các giá trị được hỏi.
