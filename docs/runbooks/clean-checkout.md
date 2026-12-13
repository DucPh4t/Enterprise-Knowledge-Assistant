# Clean-checkout verification

1. Checkout the candidate SHA into a separate clean directory. Install locked backend
   dev/corpus and frontend dependencies, and the isolated judge lock for the offline
   capture audit. No `.env`, `.local`, `runs`, archive or host test fixture is needed
   for unit tests/captured official evaluation.
2. `make lint`, `make test`, `npm --prefix frontend run build`, `make eval`.
   `eval` is REPORT_ONLY replay/integrity audit, not a model benchmark. It never
   scores new TEST outputs or resets a quota ledger.
3. Create fresh private deploy credentials, distinct Compose project/ports/subnet,
   and use the explicit test override for offline model-free boot. Run migration
   and bootstrap admin; upload a new synthetic fixture through the actual proxy.
4. Confirm READY job/index, authenticated chat SSE/citations/source view, refresh/
   logout, source ACL, private metric denial and operational snapshots. Existing
   Vite E2E remains separate; `npm --prefix frontend run e2e:deploy` targets packaged
   Nginx/SPA via `EKA_DEPLOY_BASE_URL` and private fixture credentials in environment.
   Playwright traces/screenshots containing auth are disabled for deployment smoke.
5. Test disposable backup/restore with hash/ACL verification. Preserve volumes on
   ordinary teardown. Revalidate frozen benchmark/human/raw hashes independently.
6. Record every executed/skipped/blocked gate, source SHA, image digests and environment.
   `make verify` aggregates offline checks; `--full` via VERIFY_ARGS adds infrastructure
   and browser regressions. A skipped/blocked mandatory check never becomes PASS.

PR CI requires real PG/Redis core tests; full-integration uses real Milvus+Playwright
with fake LLM on main, manual dispatch or the `full-integration` label. All workflows
run without inference secrets; untrusted PR code is not executed via pull_request_target.
The security workflow audits locked dependencies and scans the clean Git tree for
secrets. Findings need resolution or an explicitly documented release blocker, not
an automatic allowlist.

Live deployed DeepSeek calls, fresh benchmark execution, tag and public deployment
are separate approvals; none is part of this offline checklist.
