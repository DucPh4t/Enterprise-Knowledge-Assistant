# Phase 7 Plan — Evaluation, Ablation, Human Rubric, Security & Latency

- **Branch:** `codex/phase7-evaluation` (from `main` at `a7906e76f7084f26f99a6ae7e95b263eb25f6acb`, after PR #4 merge)
- **Active Spec:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§11 Phase 7, §12 Evaluation Contract, §13 Security Matrix)
- **Locked Corpus & Benchmark:**
  - `corpus_freeze_hash`: `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd` (`723` chunks, `chunks_mapping_sha256`: `734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
  - `benchmark.lock.json`: all 9 frozen files (`dev`/`test` single-turn, `gold_mapping`, `generation_subset`, `multi_turn`, `principals`, `review_log`) verified matching SHA-256.
  - Selected Phase 3 retrieval config (never re-tuned on TEST): `R3`, BM25 analyzer `standard+lowercase+asciifolding`, `dense_top_k=30`, `sparse_top_k=30`, `fusion_top_k=20`, `rrf_k=60`, `context_top_k=5`, `FLAT`/`COSINE`.

## 1. Phase 7 Gates, Dependencies & Required Evidence

| Gate | Description | Dependencies | Required Evidence | User Participation |
|---|---|---|---|---|
| `A07-1` | Corpus & benchmark hashes locked | Frozen Phase 1–2 files | Hash verification manifest (`corpus.lock.json`, `benchmark.lock.json`, `chunks.jsonl`) | None |
| `A07-2` | R0–R5 exact `FLAT` artifacts reproducible on 150 TEST queries | Isolated Milvus eval collection, `BAAI/bge-m3`, `BAAI/bge-reranker-v2-m3` | `runs/<run_id>/retrieval.jsonl`, `summary.json`, `manifest.json` | None (offline) |
| `A07-3` | Zero test tuning | Locked Phase 3 config (`topk=30`, `fusion=20`, `rrf_k=60`, `asciifolding`) | `config.yaml` + provenance hashes matching Phase 3 selection | None |
| `A07-4` | Metric calculations unit-tested | Unit test suite (`test_eval_metrics`, `test_retrieval_phase3`) | `pytest` unit results on EvCov@5, AllEv@5, Hit@5, Recall@5, MRR@5, nDCG@5 | None |
| `A07-5` | Exact denominators + NaN/error report | Generation & judge outputs | Exact valid/NaN/error counts; no NaN→0 substitution | Confirm paid DeepSeek budget |
| `A07-6` | Zero observed ACL leak across `SEC01`–`SEC78` + real-model injection/canary | Full backend + browser/SSE + real DeepSeek `SEC19`/`SEC20` | Combined `SEC01`–`SEC78` matrix + `security.jsonl` | Confirm paid DeepSeek budget (`SEC19`/`SEC20`) |
| `A07-7` | Latency & hardware recorded (profile-aligned concurrency) | `model-service`, PG/Redis/Milvus, DeepSeek API (`concurrency=1`, optional `=2` on `global>=2`) | `latency.csv` (warm/cold, per-stage p50/p95, RAM, device, model IDs, tokens, USD) | Confirm paid DeepSeek budget |
| `A07-8` | Results linked in `README.md` | `docs/results/evaluation.md` | Updated `README.md` link + summary table | None |
| `A07-9` | 60-query subset frozen, human rubric primary; secondary judge calibrated or `NOT_RUN` | Frozen `test/generation_subset.json`, DeepSeek API, Human Rubric | `generation.jsonl`, `human_rubric.jsonl` scored by human; judge calibration or `NOT_RUN` | **Approve DeepSeek budget + Score 60-query Human Rubric** |
| `A07-10` | Strata & policy quotas validated before lock | `benchmark.lock.json` + quota checks | Quota verification report (`40+12+4+4`, strata mins) | None |
| `A07-11` | Multi-turn locked & reported separately | `multi_turn/test/conversations.jsonl` (15×3=45 turns), `H0`, DeepSeek API | `multi_turn.jsonl` + separate multi-turn table in `evaluation.md` + Human Rubric | **Approve DeepSeek budget + Score 45-turn Multi-Turn Rubric** |
| `A07-12` | Ambiguous/version-sensitive split by `expected_policy` | Single-turn retrieval & generation outputs | Per-`evaluation_group` breakdown (`answer_current_version` vs `abstain_ambiguous`) | None |
| `A07-13` | Overlapping strata reported without summing to 150 | Single-turn retrieval & generation outputs | Separate strata table (`cross_lingual_*`, `vi_unaccented`, `near_miss_unanswerable`) | None |
| `A07-14` | Evidence coverage & context metrics | Gold sufficient-set mapping + `EvCov@5`, `AllEv@5` | `retrieval.jsonl` + unit tests | None |
| `A07-15` | Isolated snapshot integrity (`SEC75`) | Isolated eval DB/schema/collection + `MilvusStore.verify_collection_chunks` | Integrity check output + `SEC75` test | None |
| `A07-16` | Human denominator/failure accounting & paired bootstrap unit tests | `fact_family` cluster bootstrap + human rubric schema | Unit tests + bootstrap CIs in `summary.json` | **Human Rubric completion** |

## 2. Execution Order

1. **Offline / Local (can proceed immediately without paid API calls):**
   - Lock & verify all frozen hashes (`A07-1`, `A07-10`, `A07-15`).
   - Run `R0–R5` retrieval on all 150 frozen TEST queries in isolated Milvus collection (`A07-2`, `A07-3`, `A07-12`, `A07-13`, `A07-14`), including `fact_family` paired cluster bootstrap (`A07-16`).
   - Run offline `SEC01`–`SEC78` verification (unit + integration + Playwright browser/SSE) and local retrieval/rerank latency + RAM profiling.
   - Build Phase 7 evaluation scripts (`evaluation/run_generation.py`, `evaluation/run_multi_turn.py`, `evaluation/run_latency.py`, `evaluation/run_security.py`) and prepare blank/pre-populated Human Rubric templates.
2. **Paid DeepSeek API Runs (requires user budget confirmation first):**
   - Single-turn generation (`60` queries × `{R0, R3}` = ~120 calls).
   - Multi-turn evaluation (`15` conversations × 3 turns × `{R0, R3}` = ~90 calls).
   - Real-model injection/canary (`SEC19`, `SEC20`, ~4–8 calls).
   - End-to-end latency benchmark (`5` warmup + `30` measured calls at `concurrency=1`, plus `429 CHAT_CAPACITY_EXCEEDED` on `low_memory` `concurrency=2` or 2-user test on `full_stack`).
3. **Human Rubric & Final Export:**
   - User scores the generated answers (`60 × 2 = 120` single-turn + `45 × 2 = 90` multi-turn items) in `human_rubric.jsonl`.
   - Export final `docs/results/evaluation.md`, update `README.md` and `docs/STATUS.md`, run lint/tests, commit, push, and open Draft PR.
