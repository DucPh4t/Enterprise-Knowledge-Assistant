# Phase7 final acceptance and evaluator cleanup implementation plan

Goal: record user-confirmed Ragas TEST acceptance after final source checks, consolidate
all Phase7 measurements, and migrate to one Luna-only evaluation/ragas implementation.
Authority: current explicit user instruction; SPEC V1.6 unchanged. No API, benchmark
rerun, Git-history rewrite, merge or Phase8 implementation.

1. Verify original TEST integrity/T0–T7; record actual conditional human T8 decision.
2. Before deleting/moving anything, archive historical code/docs/protocols/pilots,
   raw evidence, all cumulative ledgers and every protected282 source byte. Verify
   archive contents against source hashes. Preserve original archive filenames.
3. TDD migration: one evaluation/ragas package and evaluation/run_ragas.py CLI.
   Retire v1 research/duplicate entrypoints and unsupported judge choices. Keep
   frozen benchmark/human/raw evidence paths and bytes; map changed code/docs in
   migration manifest. Canonical official DEV/TEST records retain original hashes.
4. Consolidate final Phase7 report from existing raw/accepted sources only, with
   exact denominators/invalid/N/A/paired CIs and distinct latency/resource scopes.
5. Full offline regression/lint/typecheck/build plus local infrastructure/browser
   regressions if available. Independent review; no experimental API calls.
6. Verify archive + migration mapping before/after, source/annotation equality,
   links/imports/dependency lock, gates and final acceptance report for pre-merge review.

Rulings: user already authorizes this concrete migration, implementation and local
cleanup; no extra design permission needed. Archive source code is historical data,
not an alternate active evaluator. Historical raw paths/config hashes never rewritten.
New implementation fingerprint must be distinguished from old execution fingerprint.
