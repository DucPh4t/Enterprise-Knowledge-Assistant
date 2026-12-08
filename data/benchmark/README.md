# Benchmark & Human Review Log (`A01-17` & `A02-9`)

Per `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§0 Rule 12, §5.1, §12.1), every canonical corpus source file (Phase 1, `A01-17`) and every dev/test benchmark row (Phase 2, `A02-9`) requires **real human review** recorded in `review_log.jsonl`.

AI agents are strictly forbidden from fabricating `"decision": "accept"` entries. Until a human reviews and records every file's `content_sha256` in `review_log.jsonl`, gate `A01-17` remains `BLOCKED`.

## JSONL Entry Format

One JSON object per line in `data/benchmark/review_log.jsonl`:

```json
{"item_type":"corpus_doc","item_id":"GEN-POL-001_v1","content_sha256":"<sha256-of-source-md>","reviewer":"<human-name>","reviewed_at":"2026-12-08T10:00:00Z","decision":"accept","notes":""}
```

- `item_type`: `"corpus_doc"` (Phase 1) or `"benchmark_question"` / `"multi_turn_conversation"` (Phase 2).
- `decision`: `"accept"`, `"revise"`, or `"reject"`.
- `content_sha256`: SHA256 hex digest of the canonical file at review time (matches `data/synthetic/corpus.lock.json`).
