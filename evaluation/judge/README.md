# Canonical supplementary Ragas evaluator

Sole judge: `cx/gpt-6-luna` through9Router/Codex OAuth. Official secondary
metrics: rubric Correctness, Faithfulness and Context Recall. Human evaluation
is primary. Context Precision is UNRELIABLE/excluded; Answer Relevancy is a
recorded DEV diagnostic only. No alternate judge, paid fallback or remote embeddings.

Implementation: `evaluation/ragas/`; single CLI: `evaluation/run_ragas.py`.
Default CLI operation is a local integrity/results audit, not live evaluation.

```sh
make ragas-audit
make test-ragas
```

Both commands disable external calls; judge regression tests block sockets and
use scripted synthetic fixtures. Captured DEV/TEST outputs are audited, never
rescored by a model. Installing the pinned environment is a separate dependency
setup step, not an evaluation command.

Native Ragas0.4.4, OpenAI SDK3.68.0 and Instructor1.18.0 remain pinned by the
existing lock. Dependencies used only through the upstream framework remain
transitive; no obsolete standalone provider dependency or embedding download is
required. The source archive preserves the previous environment lock and code.

[Final results](../../docs/results/evaluation.md), [accepted protocol](../../docs/results/ragas/protocol.md),
[acceptance](../../docs/results/ragas/acceptance.json), [history/migration](../../docs/archive/README.md).

Historical execution fingerprints are not rewritten after source migration. The
closed original TEST scope cannot resume under a different implementation hash.
Any future API execution requires a new explicitly reviewed protocol/approval;
this cleanup and acceptance authorize no additional inference. Never place the
local API credential in argv, chat, tracked files or traces.
