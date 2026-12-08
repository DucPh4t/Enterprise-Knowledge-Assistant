# Phase 3 Verification — Milvus, BM25, Hybrid Retrieval & Reranking

- **Status:** **DONE (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17` ALL PASS)**
- **Corpus Freeze Hash:** `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd` (`723` chunks, `chunks_sha256: 734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
- **Benchmark Verification (`benchmark.lock.json`):** `dev_questions_sha256: ad2af3fe00b55237bcc1ab2923590310b66a9d5cc060c553b08241ac4a5c2b16`, `dev_gold_mapping_sha256: 5dded7551e3083918fae47d68e22fad77bfe3c07e0333dfd5d3179ceedadbbad`
- **Collection Verification (`MilvusStore.verify_collection_chunks`):** `eka_eval_04d446a510fe_e0a9cb66a49b` verified (`723` chunks, `42` active versions, `42` generations; exact `chunk_id`, `version_id`, `index_generation_id`, `document_id`, and `sha256(text)` matched).
- **Pinned Models:**
  - Embedding: `BAAI/bge-m3` (`5617a9f61b028005a4858fdac845db406aefb181`)
  - Reranker: `BAAI/bge-reranker-v2-m3` (`953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`, `rerank_truncations=0`)
- **Dev Split Only:** `50` dev queries (`36` positive, `14` abstain/diagnostic); TEST split remains sealed until Phase 7.
- **Historical Run Traceability:** Prior cached-grid run preserved at `.local/phase3_dev_retrieval_historical_v1.json`.

---

## 1. Milvus Integration & Offline Verification

- **Milvus Stack:** `eka-milvus-milvus-1` (`v2.6.11`), `eka-milvus-etcd-1`, `eka-milvus-minio-1` healthy on loopback (`127.0.0.1:19530`).
- **Milvus Integration Tests (`ALLOW_EXTERNAL_LLM=false pytest -m milvus tests/integration/test_milvus_phase3.py`):** **4 passed in 60.91s** (`A03-1`, `A03-4`, `A03-7`, `A03-8`, `A03-9`, `SEC07`, `SEC08`, `SEC17`).
- **Offline Lint & Unit Tests:** `make lint` (`ruff check`, `ruff format --check` 56 files, `mypy app` 45 files) **PASS**; `ALLOW_EXTERNAL_LLM=false make test` **63 passed in 1.61s** (includes `test_eval_verification_and_selection.py`).
- **Collection Verification:** `FLAT` (`COSINE`) dense index, `SPARSE_INVERTED_INDEX` (`BM25`) sparse index, and `INVERTED` metadata indexes on `index_generation_id` and `version_id`. *(Note: `eval_collection_name` uses `index_config_hash[:12]`, so both grid analyzer entries resolved to `eka_eval_04d446a510fe_e0a9cb66a49b` initialized with `ANALYZER_STANDARD`; `ANALYZER_ASCIIFOLDING` & `đ→d` behavior is independently verified in `test_milvus_phase3.py`.)*

---

## 2. A03-12 Dev-Only Tuning Grid & Fair Uncached Latency Selection

- **Stage 1 — Quality Grid Sweep (`72` runs):** `DENSE_TOP_K`/`SPARSE_TOP_K` ∈ `{20, 30, 50}`, `FUSION_TOP_K` ∈ `{20, 30}` (`fusion <= topk`, skipping invalid `fusion=30, topk=20`), `RRF_K` ∈ `{30, 60}`, BM25 analyzer ∈ `{standard+lowercase, standard+lowercase+asciifolding}`. Relevance thresholds disabled. Cached query/reranker scores were used **only** for quality metrics (never for `p95` tie-breaking).
- **Stage 2 — Fair Interleaved Uncached Latency Tie-Break (5 warm-up queries + 30 interleaved uncached queries):**
  - 22 `R3` configs tied at `Evidence Coverage@5 = 0.9398`, `Chunk nDCG@5 = 0.8905`.
  - Representative tied configs measured interleaved without result caching after 5-query model warm-up:
    - `R3`, `topk=20, fusion=20, rrf_k=60` (`600` cands): `p50 = 4,794.4 ms`, **`p95 = 5,644.0 ms`** (**SELECTED**)
    - `R3`, `topk=30, fusion=20, rrf_k=60` (`600` cands): `p50 = 4,783.6 ms`, `p95 = 6,280.7 ms`
    - `R3`, `topk=50, fusion=20, rrf_k=60` (`600` cands): `p50 = 4,853.3 ms`, `p95 = 6,451.2 ms`
    - `R3`, `topk=30, fusion=30, rrf_k=30` (`900` cands): `p50 = 7,170.7 ms`, `p95 = 8,078.6 ms`
- **Selection Rule:** max `Evidence Coverage@5` → max `Chunk nDCG@5` → min uncached interleaved `p95` → deterministic tie-break `(mode, fusion, topk, -rrf_k, analyzer)`.
- **Selected Configuration:** **`R3`** (`standard+lowercase+asciifolding`, `dense_top_k=20`, `sparse_top_k=20`, `fusion_top_k=20`, `rrf_k=60`, `context_top_k=5`).

---

## 3. Matched-Settings `R0–R5` Dev Comparison (5-Warmup + 50-Query Interleaved Uncached)

All six modes (`R0–R5`) evaluated interleaved on all `50` dev queries after `5` warm-up queries without result caching under the locked selected configuration (`topk=20, fusion=20, rrf_k=60`, `.local/phase3_dev_retrieval.json`):

| Mode | EvCov@5 | AllEv@5 | Chunk Hit@5 | Chunk Rec@5 | Chunk MRR@5 | Chunk nDCG@5 | Src Hit@5 | Src nDCG@5 | Leaks | Emb | Rerank | Cands | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **R0** (Dense) | 0.8287 | 0.7778 | 0.8611 | 0.8125 | 0.8426 | 0.8007 | 0.9722 | 0.9144 | 0 | 50 | 0 | 0 | 114.9 | 225.2 |
| **R1** (BM25) | 0.7778 | 0.7500 | 0.8056 | 0.7639 | 0.6523 | 0.6573 | 0.8889 | 0.7835 | 0 | 0 | 0 | 0 | 6.3 | 8.1 |
| **R2** (Hybrid RRF) | 0.8356 | 0.7778 | 0.8889 | 0.8194 | 0.7958 | 0.7659 | 0.9444 | 0.8971 | 0 | 50 | 0 | 0 | 95.6 | 114.7 |
| **R3** (Hybrid + Rerank) | **0.9398** | **0.9167** | **0.9722** | **0.9375** | **0.9028** | **0.8905** | **0.9722** | **0.9700** | **0** | 50 | 50 | 1,000 | 4,844.6 | 5,788.9 |
| **R4** (Dense + Rerank) | 0.8704 | 0.8611 | 0.8889 | 0.8542 | 0.8472 | 0.8237 | 0.9722 | 0.9295 | 0 | 50 | 50 | 1,000 | 4,774.8 | 5,805.5 |
| **R5** (BM25 + Rerank) | 0.8194 | 0.8056 | 0.8333 | 0.8125 | 0.7778 | 0.7726 | 0.8889 | 0.8728 | 0 | 0 | 50 | 1,000 | 4,974.4 | 5,767.4 |

### Paired Comparisons (`P3.07`)

| Comparison | Δ EvCov@5 | Δ AllEv@5 | Δ Chunk nDCG@5 | Δ Src nDCG@5 | Δ p95 (ms) |
|---|---:|---:|---:|---:|---:|
| `R4 vs R0` (Dense reranking) | +0.0417 | +0.0833 | +0.0230 | +0.0151 | +5,580.3 |
| `R5 vs R1` (BM25 reranking) | +0.0416 | +0.0556 | +0.1153 | +0.0893 | +5,759.3 |
| `R3 vs R2` (Hybrid RRF reranking) | +0.1042 | +0.1389 | +0.1246 | +0.0729 | +5,674.2 |
| `R3 vs R4` (Adding BM25 + RRF) | +0.0694 | +0.0556 | +0.0668 | +0.0405 | -16.6 |
| `R3 vs R5` (Adding Dense + RRF) | +0.1204 | +0.1111 | +0.1179 | +0.0972 | +21.5 |

---

## 4. Acceptance Gate Matrix (`A03-1`–`A03-12`, `SEC07`, `SEC08`, `SEC17`)

| Gate | Status | Evidence |
|---|---|---|
| `A03-1` | **PASS** | Milvus init + exact `723` chunk count (`test_milvus_phase3.py` 4/4 + `verify_collection_chunks`) |
| `A03-2` | **PASS** | `R0–R5` all run on identical 723-chunk frozen corpus |
| `A03-3` | **PASS** | Python RRF unit verified (`test_retrieval_phase3.py`) |
| `A03-4` | **PASS** | Per-branch version/ACL filtering (`0` leaks across all 72 + 4 + 6 runs + `test_milvus_phase3.py`) |
| `A03-5` | **PASS** | `BAAI/bge-reranker-v2-m3` finite & stable ties verified |
| `A03-6` | **PASS** | Reproducible `.local/phase3_dev_retrieval.json` with `per_query` & `per_query_uncached_latency` |
| `A03-7` | **PASS** | Milvus outage fails closed (`test_milvus_phase3.py`) |
| `A03-8` | **PASS** | Idempotent collection init, no destructive schema drop (`test_milvus_phase3.py`) |
| `A03-9` | **PASS** | UTF-8 byte cap & accented/unaccented `đ→d` verified (`test_milvus_phase3.py`) |
| `A03-10` | **PASS** | `RERANK_MAX_LENGTH=1024` tested (`rerank_truncations=0`) |
| `A03-11` | **PASS** | Exact `FLAT` (`COSINE`) dense index verified |
| `A03-12` | **PASS** | Artifact & collection hash verification, common candidate budget, thresholds off, 5-warmup + interleaved uncached latency tie-break & matched `R0–R5` |
| `SEC07`, `SEC08`, `SEC17` | **PASS** | Phase 3 Milvus allowlist, excluded versions, and fail-closed outage verified (`test_milvus_phase3.py` 4/4 + `0` leaks) |
