# Official supplementary evaluation

Sole judge: **cx/gpt-6-luna via9Router/Codex OAuth**. Human evaluation is primary;
Correctness, Faithfulness and Context Recall are official secondary metrics.
CP remains UNRELIABLE; AR is recorded DEV-only diagnostic evidence.

- [Accepted protocol](protocol.md), [actual human T8 acceptance](acceptance.json).
- [Final integrated Phase7 report](../evaluation.md), [release verification](../phase7-final/acceptance-report.md).
- [DEV calibration source report](dev/calibration-report.json), [original measured protocol](dev/execution-protocol.json).
- [TEST per-mode results](test/metrics.json), [human comparison](test/human-comparison.json), [paired CIs](test/paired-comparison.json).
- [Disagreements/failure analysis](test/disagreement-analysis.md), [complete evidence](test/disagreements.md).
- [Usage and judge HTTP latency](test/usage-latency.json), [cumulative ledger lineage](test/usage-history.json).
- [Immutable history and migration](../../archive/README.md).

Canonical data files are byte-preserved copies or digest-verified materializations.
The original raw execution paths/metadata remain unchanged. Old global calibration
PENDING/FAIL fields in captured data retain their original meaning; current
per-metric human acceptance is separate. No raw score or annotation is overwritten.

Single implementation: `evaluation/ragas`; single entrypoint:
`evaluation/run_ragas.py`. `make ragas-audit` performs local verification only.
