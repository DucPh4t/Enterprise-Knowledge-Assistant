# Phase7 final implementation and evaluation

SPEC V1.6 unchanged. Primary evaluation and supplementary Ragas T8 are actually
human-accepted; the cleanup changes await pre-merge code/report review.
[Integrated report](../results/evaluation.md), [gate matrix](../results/phase7-final/gates.md),
[final acceptance/release verification](../results/phase7-final/acceptance-report.md).

## Canonical architecture

- Existing retrieval/generation/security/multi-turn runners retain the DEV-locked
  R0–R5/DeepSeek experiment logic. Duplicate exploratory primary entrypoints were
  retired; production implementations now use `run_multi_turn.py` and
  `run_security_and_latency.py`. Their old executed source paths remain in archive.
- One supplementary package `evaluation/ragas`; one CLI `evaluation/run_ragas.py`.
  Luna-only route/factory; C/F/CR only in active scoring. No remote embedding,
  unrelated provider adapter or five-metric research executor remains active.
- `sources.py` verifies pinned, tracked official captures and original-byte hashes.
  `history.py` provides a separate optional external627-member retention audit.
  The official evaluator does not require the archive or local runtime data.
- `acceptance.py` reconstructs C/F/CR DEV statistics from actual unchanged user
  annotations and captured outputs; original CP FAIL remains captured data.
- `audit.py` rechecks120frozen TEST outputs,360native prompt/response bindings,
  checkpoint, quota, exact scalar/paired/human summaries and pinned original-capture integrity.
  It does not call `.ascore` or perform a new evaluation experiment.
- Native engine/strict schemas/journal/exclusive leases/persistent quota remain
  shared by the canonical executor. Explicit fresh execution consent cannot be
  inferred from old TEST approval; migrated source hash differs from the closed
  original scope, so it cannot silently resume that experiment under new code.

## Developer and CI contract

`make test` includes isolated evaluator tests, backend units and frontend units.
`make lint` checks canonical evaluator plus backend Ruff/mypy and frontend types.
`make ragas-audit` directly on a clean checkout reproduces local evidence validation;
`make test-ragas` uses synthetic/mock fixtures with sockets blocked. The judge venv
must first be installed from `evaluation/judge/uv.lock`; README states that setup.
CI adds canonical source lint/format to the existing isolated/model-free suites.

The exact original Ragas dependency lock is retained: no obsolete direct provider
package existed to remove; Ragas/OpenAI/httpx/dotenv are still needed. Upstream
framework transitive packages remain as required. No packages/models were
fetched during cleanup; offline lock/installed-compatibility checks pass.

## Preservation and acceptance

Original282/282protected bytes are verified in the archive.232remain byte-identical
at original paths;50code/doc originals were migrated/archived with explicit old/new
hash mapping. All frozen benchmark/corpus, actual human annotations, raw official
DEV/TEST runs, quotas and execution fingerprints remain unchanged. Old status
fields inside captured evidence are not retroactively rewritten; current actual
human acceptance is a separate signed-attribution record.

[Migration manifest](../archive/phase7-migration-manifest.json), [archive guide](../archive/README.md).
No Git history rewrite, external API call, benchmark rerun, merge or Phase8 work.
