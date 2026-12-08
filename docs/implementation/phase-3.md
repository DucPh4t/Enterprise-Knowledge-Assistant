# Phase 3 Verification — Milvus, BM25, Hybrid Retrieval & Reranking

- **Status:** **DONE (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17` ALL PASS)**
- **Corpus Freeze Hash:** `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd` (`723` chunks, `chunks_sha256: 734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
- **Benchmark Verification (`benchmark.lock.json`):** `dev_questions_sha256: ad2af3fe00b55237bcc1ab2923590310b66a9d5cc060c553b08241ac4a5c2b16`, `dev_gold_mapping_sha256: 5dded7551e3083918fae47d68e22fad77bfe3c07e0333dfd5d3179ceedadbbad`
- **Pinned Models:**
  - Embedding: `BAAI/bge-m3` (`5617a9f61b028005a4858fdac845db406aefb181`)
  - Reranker: `BAAI/bge-reranker-v2-m3` (`953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`, `rerank_truncations=0`)
- **Dev Split Only:** `50` dev queries (`36` positive, `14` abstain/diagnostic); TEST split remains sealed until Phase 7.
- **Artifact Provenance:** `.local/phase3_dev_retrieval.json` (`sha256: 67c2b7143fa92e81867edf1ab8d6655a8d70cf7503f597dd3da2342a949617e7`, `mtime: 2026-12-09T03:21:26+07:00`) was produced by the dirty working tree matching `0b95b40` before commit (while `HEAD` was `50f0c17`). See [phase3-provenance-supplement.md](../results/phase3-provenance-supplement.md) for proven schema/log markers and verification limits. `evaluation/run_retrieval.py` now also records `git_dirty` and `code_file_sha256` for future runs.
- **Historical Traceability (NOT used for final selection):** `.local/phase3_dev_retrieval_historical_v1.json`, `.local/phase3_dev_retrieval_historical_v2.json`.

---

## 1. Independent Analyzer Collections & Integrity Verification

`combined_index_config_hash` hashes both the base index config and `analyzer_params` before generating `eval_collection_name`, ensuring each analyzer uses its own isolated Milvus collection verified by `MilvusStore.verify_collection_chunks`:

| Analyzer Requested | Collection Name | Config Hash | Actual Analyzer Verified | Indexes Verified | Chunks / Versions / Gens |
|---|---|---|---|---|---|
| `standard+lowercase` | `eka_eval_04d446a510fe_ffc99a54145b` | `ffc99a54145b` | `{"tokenizer":"standard","filter":["lowercase"]}` | `FLAT`/`COSINE`, `SPARSE_INVERTED_INDEX`/`BM25`, `INVERTED` | `723` / `42` / `42` |
| `standard+lowercase+asciifolding` | `eka_eval_04d446a510fe_160d40a15173` | `160d40a15173` | `{"tokenizer":"standard","filter":["lowercase","asciifolding"]}` | `FLAT`/`COSINE`, `SPARSE_INVERTED_INDEX`/`BM25`, `INVERTED` | `723` / `42` / `42` |

- **Milvus Integration Tests (`ALLOW_EXTERNAL_LLM=false pytest -m milvus tests/integration/test_milvus_phase3.py`):** **4 passed** (`A03-1`, `A03-4`, `A03-7`, `A03-8`, `A03-9`, `SEC07`, `SEC08`, `SEC17`).
- **Offline Lint & Unit Tests:** `make lint` **PASS** (56 files formatted, 45 mypy files); `ALLOW_EXTERNAL_LLM=false make test` **64 passed** (includes `test_eval_verification_and_selection.py`).

---

## 2. A03-12 Dev-Only Tuning Grid & Exhaustive Uncached Tie-Break

- **Stage 1 — Quality Grid Sweep (`72` runs across both independent collections):** `DENSE_TOP_K`/`SPARSE_TOP_K` ∈ `{20, 30, 50}`, `FUSION_TOP_K` ∈ `{20, 30}` (`fusion <= topk`, skipping invalid `fusion=30, topk=20`), `RRF_K` ∈ `{30, 60}`, BM25 analyzer ∈ `{standard+lowercase, standard+lowercase+asciifolding}`. Thresholds disabled. Cached scores used **only** for quality metrics.
- **Stage 2 — Equivalence Check & Rotated Interleaved Uncached Tie-Break (`5` warm-up + `30` measured queries):**
  - Exactly **5** configurations tied at `Evidence Coverage@5 = 0.9676`, `Chunk nDCG@5 = 0.9183` (all `R3` on `standard+lowercase+asciifolding`).
  - Pre-rerank candidate signature verification confirmed all 5 produce distinct ordered candidate lists on the 30 measurement queries, so **0** configs were merged (`equivalence_groups = 5`, `members = 1` each) and **all 5** were measured interleaved with per-query rotation without result caching:

| Candidate Config (`R3`, `standard+lowercase+asciifolding`) | Reranked Cands (30q) | Leaks | p50 (ms) | p95 (ms) | Selected |
|---|---:|---:|---:|---:|---|
| `topk=30, fusion=20, rrf_k=30` | 600 | 0 | 5,932.7 | 7,146.6 | — |
| **`topk=30, fusion=20, rrf_k=60`** | **600** | **0** | **5,946.9** | **6,966.0** | **SELECTED** |
| `topk=50, fusion=20, rrf_k=30` | 600 | 0 | 6,013.6 | 8,116.9 | — |
| `topk=50, fusion=30, rrf_k=30` | 900 | 0 | 8,792.3 | 10,542.7 | — |
| `topk=50, fusion=30, rrf_k=60` | 900 | 0 | 8,703.8 | 10,551.1 | — |

- **Selection Rule (`A03-12`):** max `Evidence Coverage@5` → max `Chunk nDCG@5` → min uncached rotated interleaved `p95` → `mode` ID → deterministic intra-mode tie-break `(fusion, topk, -rrf_k, analyzer)`.

---

## 3. Matched-Settings `R0–R5` Dev Comparison (5-Warmup + 50-Query Rotated Interleaved Uncached)

All six modes (`R0–R5`) evaluated interleaved with per-query rotation on all `50` dev queries after `5` warm-up queries without result caching under the locked selected configuration (`standard+lowercase+asciifolding`, `topk=30`, `fusion=20`, `rrf_k=60`, `.local/phase3_dev_retrieval.json`):

| Mode | EvCov@5 | AllEv@5 | Chunk Hit@5 | Chunk Rec@5 | Chunk MRR@5 | Chunk nDCG@5 | Src Hit@5 | Src nDCG@5 | Leaks | Emb | Rerank | Cands | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **R0** (Dense) | 0.8287 | 0.7778 | 0.8611 | 0.8125 | 0.8426 | 0.8007 | 0.9722 | 0.9144 | 0 | 50 | 0 | 0 | 121.8 | 196.6 |
| **R1** (BM25) | 0.7917 | 0.7778 | 0.8056 | 0.7847 | 0.7361 | 0.7324 | 0.8611 | 0.8121 | 0 | 0 | 0 | 0 | 5.2 | 10.0 |
| **R2** (Hybrid RRF) | 0.8403 | 0.8056 | 0.8611 | 0.8194 | 0.7565 | 0.7450 | 1.0000 | 0.8968 | 0 | 50 | 0 | 0 | 99.4 | 143.3 |
| **R3** (Hybrid + Rerank) | **0.9676** | **0.9444** | **1.0000** | **0.9653** | **0.9306** | **0.9183** | **1.0000** | **0.9978** | **0** | 50 | 50 | 1,000 | 5,546.4 | 6,359.6 |
| **R4** (Dense + Rerank) | 0.8704 | 0.8611 | 0.8889 | 0.8542 | 0.8472 | 0.8237 | 0.9722 | 0.9295 | 0 | 50 | 50 | 1,000 | 5,333.7 | 6,316.2 |
| **R5** (BM25 + Rerank) | 0.8194 | 0.8056 | 0.8333 | 0.8125 | 0.7639 | 0.7623 | 0.8889 | 0.8764 | 0 | 0 | 50 | 1,000 | 5,523.0 | 6,639.4 |

### Paired Comparisons (`P3.07`)

| Comparison | Δ EvCov@5 | Δ AllEv@5 | Δ Chunk nDCG@5 | Δ Src nDCG@5 | Δ p95 (ms) |
|---|---:|---:|---:|---:|---:|
| `R4 vs R0` (Dense reranking) | +0.0417 | +0.0833 | +0.0230 | +0.0151 | +6,119.6 |
| `R5 vs R1` (BM25 reranking) | +0.0277 | +0.0278 | +0.0299 | +0.0643 | +6,629.4 |
| `R3 vs R2` (Hybrid RRF reranking) | +0.1273 | +0.1388 | +0.1733 | +0.1010 | +6,216.3 |
| `R3 vs R4` (Adding BM25 + RRF) | +0.0972 | +0.0833 | +0.0946 | +0.0683 | +43.4 |
| `R3 vs R5` (Adding Dense + RRF) | +0.1482 | +0.1388 | +0.1560 | +0.1214 | -279.8 |

### `R3` Per-Stratum Breakdown

| Stratum (`n` positives) | `R3` EvCov@5 | `R3` Chunk nDCG@5 |
|---|---:|---:|
| `cross_lingual_en_to_vi` (5) | 0.8667 | 0.8488 |
| `cross_lingual_vi_to_en` (5) | 1.0000 | 1.0000 |
| `exact_code` (8) | 1.0000 | 0.9539 |
| `multi_evidence` (7) | 0.8333 | 0.7906 |
| `semantic` (10) | 1.0000 | 1.0000 |
| `table_numeric` (7) | 1.0000 | 0.8946 |
| `version_sensitive` (4) | 1.0000 | 0.9077 |
| `vi_unaccented` (7) | **0.9286** | **0.8070** |

---

## 4. Acceptance Gate Matrix (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17`)

| Gate | Status | Evidence |
|---|---|---|
| `A03-1`–`A03-11` | **PASS** | Independent collections verified (`verify_collection_chunks`), `test_milvus_phase3.py` 4/4, `test_retrieval_phase3.py`, `test_eval_verification_and_selection.py`, `FLAT`/`COSINE`, `rerank_truncations=0` |
| `A03-12` | **PASS** | Artifact & collection schema/analyzer/index/hash verification, two independent analyzer collections (`ffc99a54145b`, `160d40a15173`), equivalence-checked 5-group exhaustive rotated uncached tie-break & matched `R0–R5` |
| `SEC07`, `SEC08`, `SEC17` | **PASS** | Phase 3 Milvus allowlist, excluded versions, and fail-closed outage verified (`test_milvus_phase3.py` 4/4 + `0` leaks; Phase 4–7 security gates out of scope for Phase 3) |
