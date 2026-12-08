# Phase 3 Verification — Milvus, BM25, Hybrid Retrieval & Reranking

Status: `IMPLEMENTATION COMPLETE — EXPERIMENTS/TUNING PENDING ON FINAL SNAPSHOT`. Phase 1 (`A01-17`) and Phase 2 (`A02-9`, `279/279`) are now frozen. Milvus integration and historical fixed-configuration R0–R5 dev comparison below were measured on earlier corpus `cb35d6866fdf`; re-running `R0–R5` experiments, tuning, runtime configuration selection, and Phase 3 acceptance on the final 723-chunk snapshot (`04d446a510fe`) remain pending.

The R0–R5 tables below are historical measurements for corpus `cb35d6866fdf`. The [revised dataset](../results/benchmark-data-remediation.md) has a fresh R0 dev baseline and awaits review before the next six-mode comparison and tuning.

## Milvus integration

- Milvus `v2.6.11`, etcd and MinIO were healthy in the loopback-only Compose stack.
- From `backend/`, `ALLOW_EXTERNAL_LLM=false .venv/bin/python -m pytest -m milvus -p no:cacheprovider tests/integration/test_milvus_phase3.py` passed **4/4** in **58.87 s**. The tests cover idempotent creation, exact count, dense and BM25 allowlists, exclusion after generation deletion, UTF-8 byte limits, accented and unaccented queries, and simulated outage handling. They exercise `A03-1`, `A03-4`, `A03-7`–`A03-9`, `SEC07`, `SEC08` and the retrieval portion of `SEC17`.
- `make lint` and the offline `tests/unit` suite passed. The suite ran **55 tests**, including RRF and provider call-count checks.
- The isolated evaluation collection `eka_eval_phase3_verify_30a209fc0d` contained all **750** chunks from 42 synthetic documents. The dense index was confirmed as `FLAT`. Each stored chunk ID, version ID, generation ID and content SHA-256 matched the source index.

## Initial fixed-configuration dev comparison (R0–R3)

The comparison uses 50 dev questions. Chunk-level ranking metrics use the 36 answerable questions. It uses the existing BGE-M3 index and query model, `standard+lowercase+asciifolding`, dense and sparse top-k of 30, fusion top-k of 20, RRF k of 60, and final top-k of 5. Thresholds are disabled. The run reads the dev questions and dev evidence mapping. The provisional labels still await human review.

| Mode | Chunk Hit@5 | Chunk Recall@5 | Chunk nDCG@5 | Evidence Coverage@5 |
| --- | ---: | ---: | ---: | ---: |
| R0 — dense | 0.8611 | 0.8380 | 0.8081 | 0.8333 |
| R1 — BM25 | 0.8056 | 0.7824 | 0.7283 | 0.7824 |
| R2 — hybrid RRF | 0.8333 | 0.7963 | 0.7313 | 0.8009 |
| R3 — hybrid + reranker | 1.0000 | 0.9630 | 0.9451 | 0.9630 |

R3 found a relevant chunk in the top five on all 36 answerable dev queries and covered 96.30% of evidence units on average. Dense R0 scored above BM25 R1 and hybrid R2 on all four metrics in this configuration. All modes returned zero candidates outside the authorized version scope on this dataset. Provider call counts were 50 embeddings each for R0, R2, and R3, zero for R1, and 50 reranker calls for R3 only.

The first R3 attempt found an incomplete model download. The completed `BAAI/bge-reranker-v2-m3` weights matched SHA-256 `d9e3e081faff1eefb84019509b2f5558fd74c1a05a2c7db22f74174fcedb5286` and ran offline with zero truncations on these queries. [Pinned model revision](https://huggingface.co/BAAI/bge-reranker-v2-m3/tree/953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e)

The local artifact `.local/phase3_dev_baseline_verified.json` records the input checksums, model revisions, metrics and call counts. The local wrapper `.local/verify_phase3_dev.py` reuses `evaluation/run_retrieval.py` at the fixed configuration. R0–R2 shared a query embedding cache, and R3 ran in a separate process. Treat their latencies as local diagnostics. The tuning grid and runtime default selection remain pending.

## Matched R0–R5 dev comparison

`evaluation/run_retrieval.py --baseline-only --analyzer standard+lowercase+asciifolding` reran all six modes against the same 750 chunks and the same 50 dev queries. Collection `eka_eval_cb35d6866fdf_e0a9cb66a49b` used `FLAT` and matched all 750 IDs, version IDs, generation IDs and content hashes. The run used CPU, a fresh scoring cache for each mode, the fixed ranking configuration above, and up to 20 authorized inputs to the same cross-encoder for R3/R4/R5. Ranking metrics use the 36 answerable dev queries. Local p95 spans retrieval and reranking over all 50 queries. See `.local/phase3_dev_r0_r5_baseline.json` for model revisions, metrics and call counts.

| Mode | Chunk Hit@5 | Chunk Recall@5 | Chunk nDCG@5 | Evidence Coverage@5 | Retrieval p95 (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| R0 — dense | 0.8611 | 0.8380 | 0.8081 | 0.8333 | 105.0 |
| R1 — BM25 | 0.8056 | 0.7824 | 0.7283 | 0.7824 | 4.8 |
| R2 — hybrid RRF | 0.8333 | 0.7963 | 0.7313 | 0.8009 | 82.2 |
| R3 — hybrid + reranker | 1.0000 | 0.9630 | 0.9451 | 0.9630 | 6242.6 |
| R4 — dense + reranker | 0.8889 | 0.8657 | 0.8447 | 0.8611 | 6125.4 |
| R5 — BM25 + reranker | 0.8333 | 0.8102 | 0.7994 | 0.8148 | 5337.3 |

- Evidence Coverage@5 rose by 2.78 percentage points for R4 vs R0, 3.24 points for R5 vs R1, and 16.21 points for R3 vs R2. R3 remained 10.19 points ahead of R4 and 14.82 points ahead of R5 at these settings.
- R5 called the embedder zero times. R3, R4 and R5 each made 50 reranker calls and scored 1,000 authorized candidates. The run observed zero out-of-scope hits in all six modes.
- Lint and 58 local unit tests passed. All five Phase 3 unit tests also passed with the CI environment. The full unit suite under `APP_ENV=test` still has one pre-existing failure in the Phase 0 test that expects the default `development` environment.

The measurements use provisional dev labels. Tuning, configuration selection and the held-out test evaluation remain pending under the existing review gates.
