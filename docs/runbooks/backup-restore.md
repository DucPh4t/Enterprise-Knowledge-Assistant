# Quiesced backup and disposable restore

Backups include PG (including auth/ACL state), private binaries, a selected identity/
hash/ACL snapshot and SHA256 manifest. Directory0700, files0600; never track or
publish backups. Writers api/worker/reconciler are stopped before pg_dump/binary
capture and resumed in finally if they were previously running. Do not add new
writers during this maintenance window.

```sh
python3 scripts/stack_backup.py backup --project eka-deploy --env-file .local/deploy.env --directory .local/backups/backup-001
python3 scripts/stack_backup.py restore --project eka-restore-check1 --env-file .local/deploy.env --directory .local/backups/backup-001
```

For explicitly fake test deployments append `--test-profile` to both commands.
Restore accepts only a new `eka-restore-*` namespace with no existing project volumes.
It validates exact manifest inventory, PG/tar/snapshot hashes and safe tar member
paths/types **before mutation**; no symlinks or traversal. Never point it at existing
production/dev resources, overwrite a backup or reset accounts. Restore namespace
has its own network and preserves source volumes.

Restore replays PG and binary files, compares exact identities/hashes/ACL snapshot,
then rebuilds a distinct `eka_restored_chunks` collection from PG active READY/
PUBLISHED chunks. Rebuild retains group ACLs and all locator anchors, rejects an
active/nonempty target or a changed embedding revision and verifies inserted IDs/
metadata/text hashes/schema/indexes. This is an operational index reconstruction,
not ingestion of benchmark source or new evaluation.

The helper **does not start restored API/worker/reconciler** or pretend a config
switch happened. After verification, explicitly set `EKA_MILVUS_COLLECTION` to the
replacement in a private restore env, confirm binary mount and run authenticated
ACL/source checks before resuming writers. Keep the old collection until that
verification succeeds; source namespace remains untouched. Default `down` preserves
volumes; destructive removal is only an explicit operator decision for a known
disposable namespace.

A failed restore is left for diagnosis; its namespace is never silently reused.
A safe public error omits provider/credential exception values; detailed operation
stderr is in ignored `.local/phase8/last-operation-error.log` (0600). Keep it private.
Do not claim RPO/RTO values until measured; correctness and restoration duration
are separate evidence.
