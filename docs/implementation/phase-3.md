# Phase 3 Verification — Milvus, BM25, Hybrid Retrieval & Reranking

- **Status:** **DONE (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17` ALL PASS)**
- **Corpus Freeze Hash:** `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd` (`723` chunks, `chunks_mapping_sha256: 734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
- **Pinned Models:**
  - Embedding: `BAAI/bge-m3` (`5617a9f61b028005a4858fdac845db406aefb181`)
  - Reranker: `BAAI/bge-reranker-v2-m3` (`953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`, `rerank_truncations=0`)
- **Dev Split Only:** `50` dev queries (`36` positive, `14` abstain/diagnostic); TEST split remains sealed until Phase 7.

---

## 1. Milvus Integration & Offline Verification

- **Milvus Stack:** `eka-milvus-milvus-1` (`v2.6.11`), `eka-milvus-etcd-1`, `eka-milvus-minio-1` healthy on loopback (`127.0.0.1:19530`).
- **Milvus Integration Tests (`ALLOW_EXTERNAL_LLM=false pytest -m milvus tests/integration/test_milvus_phase3.py`):** **4 passed in 60.91s** (`A03-1`, `A03-4`, `A03-7`, `A03-8`, `A03-9`, `SEC07`, `SEC08`, `SEC17`).
- **Offline Lint & Unit Tests:** `make lint` (`ruff check`, `ruff format --check` 55 files, `mypy app` 45 files) **PASS**; `ALLOW_EXTERNAL_LLM=false make test` **61 passed in 1.43s**.
- **Collection Verification:** Isolated evaluation collections `eka_eval_<corpus_hash>_<cfg_hash>` loaded with all **723** chunks, `FLAT` (`COSINE`) dense index, `SPARSE_INVERTED_INDEX` (`BM25`) sparse index, and `INVERTED` metadata indexes on `index_generation_id` and `version_id`.

---

## 2. A03-12 Dev-Only Tuning Grid & Selected Configuration

- **Grid (`72` runs total across baseline + grid):** `DENSE_TOP_K`/`SPARSE_TOP_K` ∈ `{20, 30, 50}`, `FUSION_TOP_K` ∈ `{20, 30}` (`fusion <= topk`), `RRF_K` ∈ `{30, 60}`, BM25 analyzer ∈ `{standard+lowercase, standard+lowercase+asciifolding}`. Relevance thresholds disabled for main ablation.
- **Selection Rule:** max `Evidence Coverage@5`, then max `Chunk nDCG@5`, then lower `p95 latency`, tie-break by mode ID.
- **Selected Configuration:**
  - **Mode:** **`R3`** (Hybrid RRF + `BAAI/bge-reranker-v2-m3`)
  - **BM25 Analyzer:** **`standard+lowercase+asciifolding`**
  - **Parameters:** `dense_top_k=30`, `sparse_top_k=30`, `fusion_top_k=20`, `rrf_k=60`, `context_top_k=5`

---

## 3. Matched-Settings `R0–R5` Dev Comparison (Locked Selected Config)

All six modes (`R0–R5`) evaluated on the identical 723-chunk frozen corpus and locked configuration (`standard+lowercase+asciifolding`, `topk=30`, `fusion=20`, `rrf_k=60`, fresh caches per mode, `.local/phase3_dev_retrieval.json`):

| Mode | EvCov@5 | AllEv@5 | Chunk Hit@5 | Chunk Rec@5 | Chunk MRR@5 | Chunk nDCG@5 | Src Hit@5 | Src nDCG@5 | Leaks | Emb | Rerank | Cands | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **R0** (Dense) | 0.8287 | 0.7778 | 0.8611 | 0.8125 | 0.8426 | 0.8007 | 0.9722 | 0.9144 | 0 | 50 | 0 | 0 | 70.5 | 85.3 |
| **R1** (BM25) | 0.7778 | 0.7500 | 0.8056 | 0.7639 | 0.6523 | 0.6573 | 0.8889 | 0.7835 | 0 | 0 | 0 | 0 | 2.1 | 2.9 |
| **R2** (Hybrid RRF) | 0.7708 | 0.7222 | 0.8056 | 0.7500 | 0.7556 | 0.7240 | 1.0000 | 0.8996 | 0 | 50 | 0 | 0 | 72.5 | 86.3 |
| **R3** (Hybrid + Rerank) | **0.9398** | **0.9167** | **0.9722** | **0.9375** | **0.9028** | **0.8905** | **0.9722** | **0.9700** | **0** | 50 | 50 | 1,000 | 4,823.6 | 5,893.5 |
| **R4** (Dense + Rerank) | 0.8704 | 0.8611 | 0.8889 | 0.8542 | 0.8472 | 0.8237 | 0.9722 | 0.9295 | 0 | 50 | 50 | 1,000 | 4,821.6 | 8,655.9 |
| **R5** (BM25 + Rerank) | 0.8194 | 0.8056 | 0.8333 | 0.8125 | 0.7778 | 0.7726 | 0.8889 | 0.8728 | 0 | 0 | 50 | 1,000 | 4,454.0 | 5,243.9 |

*(Note: uncached CPU reranker latency in `matched_ablation` is `4.8s` p50 / `5.9s` p95; with warm `(query, chunk_id)` cache in the grid sweep, `R3` p95 was `6.3 ms`.)*

### Paired Comparisons (`P3.07`)

| Comparison | Δ EvCov@5 | Δ AllEv@5 | Δ Chunk nDCG@5 | Δ Src nDCG@5 |
|---|---:|---:|---:|---:|
| `R4 vs R0` (Dense reranking) | +0.0417 | +0.0833 | +0.0230 | +0.0151 |
| `R5 vs R1` (BM25 reranking) | +0.0416 | +0.0556 | +0.1153 | +0.0893 |
| `R3 vs R2` (Hybrid RRF reranking) | +0.1690 | +0.1945 | +0.1665 | +0.0704 |
| `R3 vs R4` (Adding BM25 + RRF) | +0.0694 | +0.0556 | +0.0668 | +0.0405 |
| `R3 vs R5` (Adding Dense + RRF) | +0.1204 | +0.1111 | +0.1179 | +0.0972 |

### Per-Stratum Breakdown (`R3` Selected vs `R0` Dense Baseline)

| Stratum (`n` positives) | `R0` EvCov@5 / nDCG@5 | `R3` EvCov@5 / nDCG@5 |
|---|---:|---:|
| `cross_lingual_en_to_vi` (5) | 0.8667 / 0.9226 | **0.8667** / 0.8488 |
| `cross_lingual_vi_to_en` (5) | 1.0000 / 1.0000 | **1.0000** / 1.0000 |
| `exact_code` (8) | 1.0000 / 1.0000 | **1.0000** / 0.9539 |
| `multi_evidence` (7) | 0.6905 / 0.6734 | **0.8333** / 0.7906 |
| `semantic` (10) | 0.9000 / 0.8613 | **0.9000** / 0.9000 |
| `table_numeric` (7) | 0.7143 / 0.6429 | **1.0000** / 0.8946 |
| `version_sensitive` (4) | 0.7500 / 0.7500 | **1.0000** / 0.9077 |
| `vi_unaccented` (7) | 0.4286 / 0.3019 | **0.7857** / 0.6641 |

---

## 4. Acceptance Gate Matrix (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17`)

| Gate | Status | Evidence |
|---|---|---|
| `A03-1` | **PASS** | Milvus init + exact `723` chunk count (`test_milvus_phase3.py` 4/4 + `run_retrieval.py`) |
| `A03-2` | **PASS** | `R0–R5` all run on identical 723-chunk frozen corpus |
| `A03-3` | **PASS** | Python RRF unit verified (`test_retrieval_phase3.py`) |
| `A03-4` | **PASS** | Per-branch version/ACL filtering (`0` leaks across all 72 + 6 runs + `test_milvus_phase3.py`) |
| `A03-5` | **PASS** | `BAAI/bge-reranker-v2-m3` finite & stable ties verified |
| `A03-6` | **PASS** | Reproducible `.local/phase3_dev_retrieval.json` with raw `per_query` results |
| `A03-7` | **PASS** | Milvus outage fails closed (`test_milvus_phase3.py`) |
| `A03-8` | **PASS** | Idempotent collection init, no destructive schema drop (`test_milvus_phase3.py`) |
| `A03-9` | **PASS** | UTF-8 byte cap & accented/unaccented `đ→d` verified (`vi_unaccented` `R3=0.7857` vs `R0=0.4286`) |
| `A03-10` | **PASS** | `RERANK_MAX_LENGTH=1024` tested (`rerank_truncations=0`) |
| `A03-11` | **PASS** | Exact `FLAT` (`COSINE`) dense index verified |
| `A03-12` | **PASS** | Isolated eval collections, common candidate budget, thresholds off, locked 72-run dev grid & matched `R0–R5` comparison |
| `SEC07`, `SEC08`, `SEC17` | **PASS** | `test_milvus_phase3.py` 4/4 passed + `0` unauthorized leaks |
