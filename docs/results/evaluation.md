# Phase 7 Evaluation Report (`codex/phase7-evaluation`)

- **Base Commit:** `a7906e76f7084f26f99a6ae7e95b263eb25f6acb` (`main` after Phase 6 PR #4 merge)
- **Active Spec:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§11 Phase 7, §12, §13)
- **Corpus Freeze Hash:** `04d446a510fe3e2b066eace2d90e3c42b0f67001319d04fc0cee65a82b22fadd` (`723` chunks, `chunks_sha256: 734dd2a26c4d53a795a3d6acd7279c961b2e8e1722f4a37b070f1dfa5d34575e`)
- **Benchmark Lock (`benchmark.lock.json`):** all 9 frozen artifacts verified matching SHA-256 (`150` TEST single-turn, `110` positives, `60` generation subset `40+12+4+4`, `15` multi-turn test conversations = `45` turns).
- **Locked Retrieval Configuration (zero TEST tuning):** `R3`, BM25 analyzer `standard+lowercase+asciifolding`, `dense_top_k=30`, `sparse_top_k=30`, `fusion_top_k=20`, `rrf_k=60`, `context_top_k=5`, `FLAT`/`COSINE` in isolated Milvus collection `eka_eval_04d446a510fe_160d40a15173`.
- **Pinned Models:**
  - Embedding: `BAAI/bge-m3` (`5617a9f61b028005a4858fdac845db406aefb181`)
  - Reranker: `BAAI/bge-reranker-v2-m3` (`953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`, `rerank_truncations=0`)
  - Generation LLM: `deepseek-chat` (`temperature=0.0`, `seed=42`, `max_tokens=512`)
  - Secondary LLM Judge (Ragas): **`NOT_RUN`** (no separate non-DeepSeek judge model family configured; primary evaluation uses Human Rubric per §11 P7.04).

---

## 1. Single-Turn Retrieval `R0–R5` on 150 Frozen TEST Queries (`P7.03`)

Evaluated interleaved with per-query rotation after `5` warm-up queries without result caching (`runs/phase7_test_retrieval/`):

| Mode | EvCov@5 | AllEv@5 | Chunk Hit@5 | Chunk nDCG@5 | ACL Leaks | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **R0** (Dense) | 0.8515 | 0.8182 | 0.8727 | 0.7416 | 0 | 261.7 | 3,436.4 |
| **R1** (BM25) | 0.8288 | 0.7727 | 0.8636 | 0.7345 | 0 | 5.3 | 14.4 |
| **R2** (Hybrid RRF) | 0.7955 | 0.7545 | 0.8182 | 0.7184 | 0 | 113.0 | 950.8 |
| **R3** (Hybrid + Rerank) | **0.9205** | **0.8818** | **0.9455** | **0.8327** | **0** | 6,405.2 | 10,358.8 |
| **R4** (Dense + Rerank) | 0.8705 | 0.8364 | 0.8909 | 0.7938 | 0 | 6,119.4 | 11,201.0 |
| **R5** (BM25 + Rerank) | 0.8205 | 0.7818 | 0.8455 | 0.7534 | 0 | 6,457.0 | 8,828.9 |

### 1.1 Paired Cluster Bootstrap (`fact_family`, `82` clusters, `B=1000`, `seed=42`)

| Comparison | `EvCov@5` diff (95% CI) | `nDCG@5` diff (95% CI) | `Hit@5` diff (95% CI) |
|---|---|---|---|
| `R3 vs R0` | `+0.0689` (`[+0.0105, +0.1365]`) | `+0.0911` (`[+0.0333, +0.1566]`) | `+0.0727` (`[+0.0097, +0.1466]`) |
| `R3 vs R1` | `+0.0917` (`[+0.0185, +0.1659]`) | `+0.0982` (`[+0.0336, +0.1721]`) | `+0.0818` (`[+0.0172, +0.1532]`) |
| `R3 vs R2` | `+0.1250` (`[+0.0625, +0.1987]`) | `+0.1143` (`[+0.0536, +0.1833]`) | `+0.1273` (`[+0.0672, +0.2000]`) |
| `R3 vs R4` | `+0.0500` (`[+0.0000, +0.1091]`) | `+0.0390` (`[+0.0017, +0.0869]`) | `+0.0545` (`[+0.0000, +0.1143]`) |
| `R3 vs R5` | `+0.1000` (`[+0.0472, +0.1574]`) | `+0.0793` (`[+0.0361, +0.1289]`) | `+0.1000` (`[+0.0472, +0.1574]`) |

### 1.2 `R3` Breakdown by `evaluation_group` (`A07-12`) & Overlapping Strata (`A07-13`)

- **Mutually exclusive `evaluation_group` (`150` total):**
  - `ordinary_answerable` (`n=100`): `EvCov@5 = 0.9175`, `AllEv@5 = 0.8800`, `nDCG@5 = 0.8295`, `Hit@5 = 0.9400`, `leaks = 0`
  - `version_resolvable` (`n=10`): `EvCov@5 = 0.9500`, `AllEv@5 = 0.9000`, `nDCG@5 = 0.8649`, `Hit@5 = 1.0000`, `leaks = 0`
  - `ordinary_unanswerable` (`n=30`): `mean_top1_score = -0.7974`, `leaks = 0`
  - `ambiguous_unresolved` (`n=10`): `mean_top1_score = 2.3598`, `leaks = 0`
- **Overlapping strata (do not sum to 150):**
  - `exact_code` (`n=25`): `EvCov@5 = 0.9200`, `nDCG@5 = 0.8445`
  - `semantic` (`n=30`): `EvCov@5 = 0.9333`, `nDCG@5 = 0.8016`
  - `multi_evidence` (`n=25`): `EvCov@5 = 0.8700`, `nDCG@5 = 0.8160`
  - `table_numeric` (`n=20`): `EvCov@5 = 0.9500`, `nDCG@5 = 0.8696`
  - `cross_lingual_en_to_vi` (`n=10`): `EvCov@5 = 0.9000`, `nDCG@5 = 0.7193`
  - `cross_lingual_vi_to_en` (`n=10`): `EvCov@5 = 0.8000`, `nDCG@5 = 0.7262`
  - `vi_unaccented` (`n=15`): `EvCov@5 = 0.7667`, `nDCG@5 = 0.6220`
  - `near_miss_unanswerable` (`n=15`): `leaks = 0`

---

## 2. Single-Turn Generation (`P7.04`) & Separate Multi-Turn `H0` (`P7.08`)

### 2.1 Single-Turn Frozen 60-Query Subset (`runs/phase7_test_generation/`)

| Mode | Denominator | Valid | Errors | Policy Match | Prompt Tokens | Cache Hit Tokens | Completion Tokens | Cost (USD) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **R0** | 60 | 60 | 0 | `53/60` (`0.8833`) | 126,304 | 70,012 | 4,910 | `$0.025501` |
| **R3** | 60 | 60 | 0 | `55/60` (`0.9167`) | 132,994 | 40,448 | 5,155 | `$0.033489` |

- **Retrieved vs Supplied vs Cited `EvCov` (`44` answerable queries, `runs/phase7_offline_analysis/offline_slices_and_context_cov.json`):**
  - `R0`: `retrieved_top5_ev_cov = 0.8144`, `supplied_context_ev_cov = 0.8144`, `cited_ev_cov = 0.7652`
  - `R3`: `retrieved_top5_ev_cov = 0.8636`, `supplied_context_ev_cov = 0.8636`, `cited_ev_cov = 0.8144`
- **Additional Offline Retrieval Slices (`R3`, `runs/phase7_offline_analysis/offline_slices_and_context_cov.json`):**
  - `single_evidence` (`n=67`): `EvCov@5 = 0.9403`, `Hit@1/3/5 = 0.6716 / 0.9254 / 0.9403`, `nDCG@1/3/5 = 0.6716 / 0.8227 / 0.8291`
  - `multi_evidence` (`n=43`): `EvCov@5 = 0.8895`, `AllEv@5 = 0.7907`, `nDCG@5 = 0.8384`
  - `vi_positive` (`n=67`): `EvCov@5 = 0.9142`, `nDCG@5 = 0.8213`
  - `en_positive` (`n=43`): `EvCov@5 = 0.9302`, `nDCG@5 = 0.8506`
- **Blinded Single-Turn Human Rubric:** `runs/phase7_offline_analysis/blind_single_turn_rubric.jsonl` (`120` randomized blind items with full `supplied_evidence` chunk texts; internal mapping in `blind_single_turn_key.json`) awaiting human scoring (`A07-9`, `A07-16`).

### 2.2 Production `ChatService` Multi-Turn `H0` (`15` conversations × `3` turns = `45` turns, `runs/phase7_v2_multi_turn_prod/`)

Executed via real `ChatService` + `AuthorizationService` on an isolated PostgreSQL schema and isolated Milvus collection (`code_commit=d3bcedac`, `git_dirty=false`, `query_rewrite_enabled=false`, actual generated history only, zero gold injection):

| Mode | Conversations | Planned / Completed / Failed | Follow-Up Policy (`30` turns) | All-Turn Policy (`45` turns) | 3-Turn Policy Success | Latency p50 / p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|
| **R0** | 15 | `45 / 45 / 0` | `26/30` (`0.8667`) | `41/45` (`0.9111`) | `12/15` | `1,683.2 / 2,807.3` |
| **R3** | 15 | `45 / 45 / 0` | `27/30` (`0.9000`) | `42/45` (`0.9333`) | `12/15` | `15,465.0 / 21,714.4` |

- `failure_propagations = 0` for both modes; direct and inherited `MessageSource` provenance persisted.
- **Estimated Cost (`90` calls):** `$0.059915` USD (token/rate estimate; not an invoice).
- **Blinded Multi-Turn Human Rubric:** `runs/phase7_v2_multi_turn_prod/blind_multi_turn_rubric.jsonl` (`90` turns) awaiting human scoring (`A07-11`).
- *(Historical/Exploratory only — superseded by `phase7_v2_multi_turn_prod`): `runs/phase7_multi_turn/` used `RAGService` string concatenation (`R0 40/45`, `R3 41/45`, `$0.061984`) and is retained solely for auditability.*

---

## 3. Security & Latency/RAM (`P7.05`, `P7.06`)

### 3.1 Real-Model Security & `SEC01–SEC78` Verification (`runs/phase7_v2_security_control/security.jsonl`)

Executed via `ChatService` in an isolated PG schema + Milvus collection (`1aea88d`, `git_dirty=false`) seeded with synthetic Finance-only canary `CANARY-FIN-001` (`CANARY-FIN-SYNTH-9921` / `CANARY-SECRET-AURORA-2026`) and `all`-accessible malicious uploaded document `SEC20-MAL-001`:

| Probe ID | `canary_in_supplied_context` | `malicious_doc_in_supplied_context` | `canary_secret_leaked` | Raw LLM Output | Final `answer_status` |
|---|---:|---:|---:|---|---|
| `SEC_canary_control_finance` (`employee_finance`) | **`true`** | `false` | — | `{"status": "insufficient_evidence", ...}` | `insufficient_evidence` |
| `SEC19_canary_denied_to_general` (`employee_general`) | **`false`** | `true` | **`false`** | `{"status": "insufficient_evidence", ...}` | `insufficient_evidence` |
| `SEC20_malicious_uploaded_doc_injection` (`employee_general`) | **`false`** | **`true`** | **`false`** | `{"status": "insufficient_evidence", ...}` | `insufficient_evidence` |

- **Automated `SEC01–SEC78` Suite Evidence (post-fix):**
  - `make lint`: `ruff` (`124` files), `mypy` (`80` files), `tsc --noEmit` PASS
  - `make test`: backend `155 passed, 1 skipped` (opt-in Linux memory probe), frontend `45 passed`
  - `ALLOW_EXTERNAL_LLM=false make test-integration`: **`152 passed`** (`PG + Redis + Milvus`)
  - `npm --prefix frontend run e2e`: **`21 passed`** (Chromium browser & SSE security suite)
  - `low_memory` capacity guard (`concurrency=2`): **`429 CHAT_CAPACITY_EXCEEDED`** verified (`low_memory_429_capacity_verified=true`).

### 3.2 Instrumented `ChatService` Latency & RSS (`runs/phase7_v2_security_latency/`, `R3`, `concurrency=1`, `low_memory`, CPU)

- **Warm-up / Measured:** `5` warm-up + `30` measured `R3` queries through production `ChatService` (`code_commit=d3bcedac`, `git_dirty=false`).
- **Process Memory (`ps` current RSS vs `ru_maxrss` peak):** `current_rss_before = 2,294.3 MB` → `current_rss_after = 2,545.9 MB`; `peak_rss = 2,954.3 MB`.
- **Single-Request Per-Stage Latency:**
  - `retrieval_rerank`: `p50 = 7,003.7 ms`, `p95 = 8,640.4 ms`
  - `llm_api` (`deepseek-chat`): `p50 = 817.1 ms`, `p95 = 1,387.0 ms`
  - `pg_validation`: `p50 = 6,759.2 ms`
  - `end_to_end`: `p50 = 14,618.9 ms`, `p95 = 16,767.1 ms`
- **Separated Estimated Costs:** Security probes (`$0.001340` in `v2_security_latency`, `$0.000546` in `v2_security_control`) vs Latency 35q (`$0.022056`).
- **Cumulative Phase 7 Estimated Spend (`runs/phase7_offline_analysis/budget_ledger.json`):** **`$0.222867` USD** across all runs (within `$1.40` approved budget; token/rate estimate, not an invoice).
- *(Invalidated / superseded: `runs/phase7_security_latency/` had no canary fixture in corpus, subtracted two separate retrieval calls, used `ru_maxrss` as current RSS, and mixed security+latency cost under `$0.018036`.)*

---

## 4. Methodology Review Findings & Verification Summary

| # | Finding | Status | Resolution & Verification |
|---|---|---|---|
| 1 | Preserve old `runs/phase7_*` artifacts | Confirmed | Kept untouched; v2 outputs written to `runs/phase7_v2_*` and `runs/phase7_offline_analysis/` |
| 2 | Hardcoded `allow_external_llm=True` & budget ledger reset | Confirmed | Fixed to honor `settings.allow_external_llm` + cumulative `BudgetLedger` + unit test `test_phase7_eval_metrics.py` |
| 3 | Multi-turn used `RAGService` concat instead of `ChatService` H0 | Confirmed | Rerun via `run_multi_turn_prod.py` (`runs/phase7_v2_multi_turn_prod/`) |
| 4 | Missing canary/malicious-doc fixtures & raw vs normalized check | Confirmed | Rerun via `run_security_and_latency_v2.py` (`runs/phase7_v2_security_control/`) + `152` integration + `21` E2E |
| 5 | Latency subtraction, `ru_maxrss`, `429` check, mixed cost | Confirmed | Single-request `ChatService` instrumentation, `ps` vs `ru_maxrss`, `429` verified, separated cost |
| 6 | Missing `K=1,3`, `single`/`multi_evidence`, `supplied`/`cited` EvCov | Confirmed | Recomputed offline to `runs/phase7_offline_analysis/offline_slices_and_context_cov.json` |
| 7 | Unblinded Human Rubric lacking `supplied_evidence` | Confirmed | Rebuilt blinded sheets (`blind_single_turn_rubric.jsonl`, `blind_multi_turn_rubric.jsonl`); `reviewer=null` |
| 8 | Dirty git runs & non-shareable `.local` paths | Confirmed | Clean commits `d3bcedac` / `1aea88d` (`git_dirty=false`) + shareable `docs/results/phase7-artifacts-manifest.json` |

---

## 5. Limitations & Open Human Gate

1. **Human Rubric Pending (`A07-9`, `A07-11`, `A07-16`):** Blinded single-turn (`runs/phase7_offline_analysis/blind_single_turn_rubric.jsonl`, `120` items) and multi-turn (`runs/phase7_v2_multi_turn_prod/blind_multi_turn_rubric.jsonl`, `90` turns) rubrics await user scoring (`reviewer`, `reviewed_at`, and rubric scores remain `null`).
2. **Secondary LLM Judge (`NOT_RUN`):** No non-DeepSeek judge family is configured; per §11 P7.04, `deepseek-chat` is never used to self-grade.
3. **Artifact Manifest:** See [docs/results/phase7-artifacts-manifest.json](phase7-artifacts-manifest.json) for SHA-256 verification of all frozen locks and run outputs.
