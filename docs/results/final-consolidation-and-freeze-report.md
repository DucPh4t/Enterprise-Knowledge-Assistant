# Final Consolidation, Rebuild, Validation & Official Freeze Report

- **Date:** 2026-12-08
- **Git Base Commit (`HEAD`):** `291b5d3d78ede268b731ec4e9e8093d1d3fc087b` (plus PDF heading fix, multi-chunk sufficient-set mapping, and 61 unit tests)
- **Active Specification:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md`
- **External LLM Policy:** `ALLOW_EXTERNAL_LLM=false` (zero paid API calls executed; zero TEST retrieval/generation executed)

---

## 1. Executive Summary

1. **Phase 1 (`A01-1`–`A01-17`, `SEC22`, `SEC37`):** **ALL PASS (19/19)**. All 52 canonical corpus source files (`42` logical standard documents across 5 ACL groups + `5` confidential canaries + `8` negative/sentinel fixtures) are frozen (`corpus_freeze_hash: 04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd`), audited with `--strict-review` (`52/52` human-reviewed, `0` errors, `0` warnings), and embedded into **`723` `BAAI/bge-m3` chunks** after fixing PDF numeric-heading over-splitting in `backend/app/ingestion/parsers/pdf.py`.
2. **Phase 2 (`A02-1`–`A02-9`, `SEC21`, `SEC30`, `SEC55`):** **ALL PASS (12/12)**. Human Review coverage is **`279/279` effective `ACCEPT` (`0` pending)**, `A02-9` is **PASS**, official `benchmark.lock.json` is deterministically frozen (`0` bytes diff across repeated runs), offline lint + **61 unit tests** pass, and the `dev`-only `R0` baseline on the final 723-chunk index passes with **`0` unauthorized ACL leaks**.
3. **Phase 3 Readiness:** **READY FOR PHASE 3** (`R0–R5`, Milvus `FLAT`, BM25, Hybrid & Reranking on `dev` split only). Phase 3 and TEST execution have **NOT** been started.

---

## 2. Corpus Freeze & Audit (`data/synthetic/corpus.lock.json`)

- **Command:** `make generate-corpus` (`--seed 42`, run twice + `diff -u`) -> **0 bytes diff (`CORPUS_DETERMINISTIC_OK`)**
- **`corpus_freeze_hash`:** `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd`
- **`manifest_sha256`:** `fcedbbe702ec9505fe40603cf7e687e37b77b5422dba6eca8f5f3561bf2278e3`
- **`scripts/audit_corpus.py --strict-review`:**
  - Logical standard docs: **42** (`22` VI, `20` EN; `17` PDF, `11` MD, `11` DOCX, `3` TXT)
  - Total canonical version files: **52** (`10` multi-version `v1`/`v2` pairs, `34` documents with tables, `5` confidential canaries)
  - Canonical facts (`fact_registry.jsonl`): **75** (`22` dev families, `38` test families, `0` overlap)
  - `unreviewed_source_files`: **0** (`52/52` reviewed)
  - `a01_17_status`: **`PASS`** (`errors: []`, `warnings: []`)

---

## 3. Final Corpus Ingestion & Embeddings (`.local/ingest_bge_full`)

- **Model:** `BAAI/bge-m3` (Hugging Face revision `5617a9f61b028005a4858fdac845db406aefb181`)
- **Snapshot:** `--as-of 2026-01-01` -> `42/42` active docs parsed, `0` failures
- **Chunk Statistics:**
  - `total_chunks`: **723**
  - `chunks_per_doc`: min **6**, median **17.0**, max **25**
  - `tokens_per_chunk`: min **7**, median **135.0**, max **438** (<= 460 hard cap)
  - `bytes_per_chunk`: min **20**, max **1,985** (<= 16,384 UTF-8 byte cap)
  - Shortest chunks (7–10 tokens): verified standalone section headings at page/subsection boundaries (valid per SPEC §5.2; zero false numeric-heading splits)
- **Embeddings Integrity (`embeddings.npz`):**
  - Keys: `['embeddings', 'chunk_ids', 'version_ids']`
  - Shape & dtype: `(723, 1024)`, `float32`
  - `all_finite`: `True`
  - L2 norms: `norm_min = 0.9999998807907104`, `norm_max = 1.0000001192092896`, `norm_mean = 1.0`

---

## 4. Official Benchmark Freeze & Determinism (`data/benchmark/benchmark.lock.json`)

- **Repeat-freeze determinism:** `make freeze-benchmark` run twice + `diff -u` -> **0 bytes diff (`BENCHMARK_DETERMINISTIC_OK`)**
- **`chunks_mapping_source`:** `chunks.jsonl` (`chunks_mapping_sha256`: `734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
- **Counts & Quotas:**
  - `dev_single_turn`: **50** (`dev_positive_mapped`: **36**, 100% mapped)
  - `test_single_turn`: **150** (`test_positive_mapped`: **110**, 100% mapped)
  - `test_groups`: `ordinary_answerable=100`, `ordinary_unanswerable=30`, `version_resolvable=10`, `ambiguous_unresolved=10`
  - `test_positive_categories`: `exact_code=25`, `semantic=30`, `multi_evidence=25`, `table_numeric=20`, `version_sensitive=10`
  - `test_strata`: `cross_lingual_vi_to_en=10`, `cross_lingual_en_to_vi=10`, `vi_unaccented=15`, `near_miss_unanswerable=15`
  - `generation_subset` (60 queries): `40+12+4+4` (strata: `6, 4, 8, 6`)
  - `multi_turn_dev`: **5** conversations, **15** turns, **10** follow-ups
  - `multi_turn_test`: **15** conversations, **45** turns, **30** follow-ups
  - `equivalent_evidence.jsonl`: **7** units, **0** missing chunk mappings
  - `fact_family` split: `37` dev families, `133` test families, **0 overlap**

### Official Locked Benchmark File Hashes

| Artifact | SHA-256 |
|---|---|
| `principals` | `08404440bcf4cb5608e12b296d0a56181966758c337d7566175198be1e6709bb` |
| `dev_questions` | `ad2af3fe00b55237bcc1ab2923590310b66a9d5cc060c553b08241ac4a5c2b16` |
| `dev_gold_mapping` | `5dded7551e3083918fae47d68e22fad77bfe3c07e0333dfd5d3179ceedadbbad` |
| `test_questions` | `8ca70d98c16456252dcf7ccc895b910ea8b9e20dc80e38e11a67bcb46b7c3d40` |
| `test_gold_mapping` | `425faa1804fb2ca93db0fd72638332676e6df33602e492df4a31f7a9fceaf342` |
| `test_generation_subset` | `dc478b862fe1d1aed7e6fe26b084c386636b208a26697a8ce3265dbbcc2540e3` |
| `multi_turn_dev` | `909e03d5eae8be93053b60f88040736ef3bcc26e4249867620ec006a8f40ac16` |
| `multi_turn_test` | `17237d238b31a8c8379a53348d794e515379b861576689e6245c6b6f51e5bfcb` |
| `review_log` | `c422393e010aea77284ba6228eda5984e82cda4b04f7f552b4677fbd40cfbbd2` |

---

## 5. Human Review Coverage (`scripts/build_human_review_inventory.py`)

- **Total items:** `279` | **Effective accepted:** **`279`** | **Pending:** **`0`**
- **Total log entries in `data/benchmark/review_log.jsonl`:** `281` (includes 281 historical/final entries yielding 279/279 active `accept`)

| Type | Total | Accepted | Pending |
|---|---:|---:|---:|
| `corpus_doc` | 52 | 52 | 0 |
| `benchmark_question_dev` | 50 | 50 | 0 |
| `benchmark_question_test` | 150 | 150 | 0 |
| `multi_turn_conversation_dev` | 5 | 5 | 0 |
| `multi_turn_conversation_test` | 15 | 15 | 0 |
| `equivalent_evidence_unit` | 7 | 7 | 0 |

---

## 6. Offline Lint, Unit Tests & Final DEV Baseline (`R0`)

- **`make lint`:** `ruff check` PASS, `ruff format --check` (55 files) PASS, `mypy app` (45 files) PASS.
- **`ALLOW_EXTERNAL_LLM=false make test`:** **61 passed in 1.57s**.
- **`ALLOW_EXTERNAL_LLM=false make dev-baseline` (`R0_numpy_dense_flat` on `723` chunks, `FakeLLMProvider`, `.local/phase2_dev_baseline.json`):**
  - `total_dev_queries`: `50` (`positive_ranking_denominator`: `36`, `abstain_diagnostic_count`: `14`)
  - `unauthorized_leaks`: **`0`** | `fake_llm_mechanical_citation_validity`: **`50/50`**
  - `evidence_coverage_at_5`: **`0.8287`** | `all_evidence_success_at_5`: **`0.7778`**

| Metric (`dev`, `N_pos = 36`) | Chunk-Level `R0` | Source-Level `R0` |
|---|---:|---:|
| **Hit@1** | 0.8333 | 0.8889 |
| **Recall@1** | 0.7222 | 0.8750 |
| **MRR@1** | 0.8333 | 0.8889 |
| **nDCG@1** | 0.8333 | 0.8889 |
| **Hit@3** | 0.8611 | 0.9444 |
| **Recall@3** | 0.7708 | 0.9444 |
| **MRR@3** | 0.8426 | 0.9074 |
| **nDCG@3** | 0.7830 | 0.9167 |
| **Hit@5** | **0.8611** | **0.9722** |
| **Recall@5** | **0.8125** | **0.9722** |
| **MRR@5** | **0.8426** | **0.9130** |
| **nDCG@5** | **0.8007** | **0.9274** |

- **Live DeepSeek Smoke Provenance (`docs/implementation/phase-2.md` §3.1):** 5 prior synthetic smoke calls (`9,196` prompt tokens, `385` completion tokens, `$0.002702`, `0` retries, estimator/actual ratio `1.372–1.766`). Zero new paid API calls were executed.

---

## 7. Acceptance Gate Matrices

### Phase 1 (`A01-1`–`A01-17`, `SEC22`, `SEC37`) — 19/19 PASS

| Gate | Status | Evidence |
|---|---|---|
| `A01-1`–`A01-16`, `SEC22`, `SEC37` | **PASS** | `42/42` active docs parsed into `723` chunks (`0` failures), `embeddings.npz` `(723, 1024)` finite & normalized, `make test` `61 passed` |
| `A01-17` | **PASS** | `52/52` corpus docs accepted (`audit_corpus.py --strict-review`: `PASS`, `0` errors) |

### Phase 2 (`A02-1`–`A02-9`, `SEC21`, `SEC30`, `SEC55`) — 12/12 PASS

| Gate | Status | Evidence |
|---|---|---|
| `A02-1`–`A02-6`, `SEC21`, `SEC30`, `SEC55` | **PASS** | `make lint` + `make test` (`61 passed`) + `ALLOW_EXTERNAL_LLM=false` kill-switch verified |
| `A02-7` | **PASS** | Final `R0` dev baseline on `723` chunks (`Hit@5=0.8611` chunk / `0.9722` source, `0` leaks) + 5 prior DeepSeek smoke queries |
| `A02-8` | **PASS** | Bilingual token calibration (`1.372–1.766x` est/actual) & `json_object` verified |
| `A02-9` | **PASS** | **`279/279` effective ACCEPT (`0` pending)**, `0` unmappable positives, `0` fact-family overlap, deterministic `benchmark.lock.json` (`0` bytes diff) |
