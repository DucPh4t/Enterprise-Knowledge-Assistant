# Final Phase7 pre-merge audit and corrections

Authority: explicit current user request. No inference API, experiment rerun, result
changes, merge or Phase8. GitHub branch/CI control calls are permitted for the
requested push and exact-commit checks; no judge/generator request is permitted.

1. Snapshot current sizes and test identities (87/225 historical vs52/210 current).
2. Move verified627-member archive outside repository; retain only its checksummed
   manifest/location contract. Prove official runtime/calibration/audit and default
   regression fixtures require tracked official evidence, never external history.
3. Preserve exact official captured bytes and source lineage in compact tracked
   data; separate optional historical verification/restore from current evaluator.
4. Produce exhaustive old/new collected-test coverage map and add focused tests
   where coverage is missing, including archive-free clean-checkout CLI/runtime.
5. Verify A07/gates/statistical statements, docs/imports/links/dependency graph and
   before/after repository sizes. Independent read-only review.
6. Prepare final commit, test exported tracked tree without local files/archive,
   push existing authorized branch and inspect all required CI at exact head.
   No force push or rewrite. Report exact SHA, CI and any unpassed gate honestly.
