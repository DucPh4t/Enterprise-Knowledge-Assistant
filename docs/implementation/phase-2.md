# Phase 2 Report — Naive RAG from Scratch, DeepSeek API Verification & Benchmark Freeze

- **Active Specification:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§8.1–§8.3, §11 Phase 2, §12.1–§12.1.1)
- **Date:** 2026-12-08
- **Host:** macOS 26.3 (`arm64`, Apple M4 10 cores, 16 GiB RAM), CPython `3.12.12`, `uv 0.10.9`
- **Overall Phase 2 Status:** **BLOCKED on Human Review (`A02-9`) ONLY** — All technical gates (`A02-1`–`A02-8`, `SEC21`, `SEC30`, `SEC55`), full BGE-M3 `dev`-only baseline (`R0`), 5 live DeepSeek API synthetic smoke & bilingual token-calibration queries, and mechanical benchmark freeze checks **PASS**; human review sign-off (`A02-9`) awaits real human entries in `data/benchmark/review_log.jsonl`.

---

## 1. Deliverables Completed

1. **File-Backed Repository, AccessPolicy & Exact Dense Retriever (`P2.01`, `A02-1`, `A02-2`):**
   - `backend/app/domain/rag.py`: normative RAG domain contracts (`Principal`, `RetrievalScope`, `RetrievalConfig`, `SearchHit`, `AuthoritativeChunk`, `CitationItem`, `AnswerStatus`, `ChatHistoryTurn`, `RAGResponse`, `LLMMessage`, `GenerationConfig`, `LLMUsage`, `LLMResult`).
   - `backend/app/retrieval/repository.py`: `AccessPolicy` & `ChunkRepository` protocols + Phase 1–3 file-backed adapters (`ManifestAccessPolicy` enforcing unified `effective_from <= as_of` and ACL groups + `FileBackedChunkRepository` loading Phase 1 `manifest.jsonl`, `chunks.jsonl`, `embeddings.npz`, zero PG dependency).
   - `backend/app/retrieval/dense.py`: `NumpyDenseRetriever` performing exact cosine top-K over L2-normalized vectors strictly inside `RetrievalScope.allowed_version_ids`, deterministic ascending `chunk_id` tie-break, `max_scope_versions=500` cap (`503 RETRIEVAL_SCOPE_TOO_LARGE`), and empty-allowlist short-circuit (`0` embedder/LLM calls).
2. **DeepSeek API Provider, Cost Tracker & ADR-0003 (`P2.02`, `A02-6`, `SEC30`):**
   - `backend/app/providers/llm.py`:
     - `DeepSeekLLMProvider` via direct `httpx.AsyncClient` calling `POST {LLM_BASE_URL}/chat/completions` (`model=deepseek-chat`, `response_format={"type":"json_object"}`, `temperature=0`, `max_tokens=MAX_OUTPUT_TOKENS`, `stream=false`, `seed=42`).
     - Hard kill-switch `ALLOW_EXTERNAL_LLM=false` → `503 EXTERNAL_LLM_DISABLED` before any outbound network request (`SEC30`).
     - `CostTracker` enforcing `LLM_MAX_COST_USD_PER_RUN` and recording `prompt_tokens`, `completion_tokens`, `prompt_cache_hit_tokens`, `prompt_cache_miss_tokens`, and estimated USD cost.
     - Bounded retry backoff on HTTP `429`/`5xx`, `504 LLM_TIMEOUT` on timeout (never masked as abstention), zero secret logging.
     - `FakeLLMProvider` deterministic offline provider for unit tests and PR CI.
   - `docs/adr/0003-deepseek-llm-and-no-langchain.md`.
   - `scripts/smoke_deepseek.py` ready for the 5 user-approved synthetic live DeepSeek API smoke & bilingual token-calibration queries once `DEEPSEEK_API_KEY` is configured.
3. **Versioned Prompts, Context Budget, Citation Validator & RAGService + CLI (`P2.03`, `P2.04`, `A02-3`–`A02-5`, `A02-8`, `SEC21`, `SEC55`):**
   - `backend/app/generation/prompts.py`: `PROMPT_VERSION = "eka-rag-prompt-1.0"`, mandatory `reference_date: YYYY-MM-DD` injection (server clock / `evaluation_as_of`, never from client), explicit `"json"` wording for DeepSeek JSON mode, untrusted-data prompt-injection defense, fixed bilingual safe abstention texts.
   - `backend/app/generation/context.py`: conservative bilingual `estimate_llm_tokens` (independent of BGE-M3 chunk token counts) and deterministic priority budget (1. system + question + `max_output_tokens`; 2. whole evidence chunks up to `CONTEXT_TOKEN_BUDGET`, regenerating `S1..SK`; 3. remaining window packs recent history pairs, dropping oldest history first).
   - `backend/app/generation/citations.py`: strict JSON parser rejecting duplicate keys/unknown fields/empty answered/invented URLs; normalizes `[S1, S2]` / `[S1,S2]` → `[S1][S2]`; enforces `set(inline) == set(citation_ids)`, `len(citation_ids) >= 1`, and `set(citation_ids) <= supplied_labels` (subset accepted, invented/malformed rejected).
   - `backend/app/services/rag.py`: `RAGService` with query validation (`<=2000` chars), empty-scope short-circuit, pre- and post-generation authoritative ACL rechecks (fail closed on repo outage), and single bounded retry on invalid model JSON/citations (`502 GENERATION_INVALID` on second failure).
   - `backend/app/cli/query.py`: local CLI (`--manifest`, `--index-dir`, `--as-of`, `--allowed-groups`, `--question`, `--embedding-provider fake|bge-m3`, `--llm-provider fake|deepseek`).
4. **Frozen Benchmark Datasets, Gold Mapping & 60-Query Generation Subset (`P2.05`, `A02-9`):**
   - `data/benchmark/principals.json`: 7 canonical test principal fixtures across all 5 ACL groups and 3 roles.
   - `data/benchmark/dev/questions.jsonl` (50 rows) & `data/benchmark/dev/gold_mapping.jsonl` (36 positives, 100% mapped).
   - `data/benchmark/test/questions.jsonl` (150 rows), `data/benchmark/test/gold_mapping.jsonl` (110 positives, 100% mapped), and `data/benchmark/test/generation_subset.json` (60 queries = `40+12+4+4`, `seed=42`).
   - `data/benchmark/multi_turn/dev/conversations.jsonl` (5 × 3 = 15 turns) & `data/benchmark/multi_turn/test/conversations.jsonl` (15 × 3 = 45 turns).
   - `scripts/freeze_benchmark.py` & `data/benchmark/benchmark.lock.json` (verified byte-identical across repeated runs).
   - `scripts/run_dev_baseline.py` (dev-only baseline runner; refuses non-dev splits).

---

## 2. Frozen Benchmark Lock & Quota Verification (`data/benchmark/benchmark.lock.json`)

- **Corpus Freeze Hash:** `cb35d6866fdf4d3ba4fe5b770a5736e799ba77157b6eabde044d1ca6fdf4bfaf`
- **Mapped Chunks Source:** `.local/ingest_bge_full/chunks.jsonl` (42 active docs, 750 real `BAAI/bge-m3` chunks, SHA256 `e15e410aaa77616f60e1d82c04e07590465c43bf230ab464518c01c9159b2780`)
- **Unmappable Positives:** **0** (`36/36` dev + `110/110` test + all multi-turn answerable turns mapped to ≥1 chunk)
- **Disjoint `fact_family` Split:** `35` dev families, `117` test families, **0 overlap** (verified against both splits and `data/synthetic/fact_registry.jsonl`)

| Dataset / Quota | Measured | Spec Contract (§12.1 / §12.1.1) | Status |
|---|---:|---|---|
| Dev single-turn (`dev/questions.jsonl`) | **50** (`32+10+4+4`) | 50 | PASS |
| Test single-turn (`test/questions.jsonl`) | **150** (`100+30+10+10`) | `100 + 30 + 10 + 10 = 150` | PASS |
| Test positive categories (110 positives) | `exact_code=25`, `semantic=30`, `multi_evidence=25`, `table_numeric=20`, `version_sensitive=10` | `≥20`, `≥30`, `≥20`, `≥15`, `10` | PASS |
| Test overlapping strata | `vi_to_en=10`, `en_to_vi=10`, `vi_unaccented=15`, `near_miss=15` | `10`, `10`, `15`, `15` | PASS |
| Frozen 60-query generation subset (`seed=42`) | **60** (`40+12+4+4`; strata: `6, 4, 8, 6`) | `40+12+4+4`; mins `≥3, ≥3, ≥5, ≥6` | PASS |
| Multi-turn dev (`multi_turn/dev/`) | **5 × 3 = 15 turns** (10 follow-ups) | 5 × 3 = 15 | PASS |
| Multi-turn test (`multi_turn/test/`) | **15 × 3 = 45 turns** (30 follow-ups; `5+5+5` patterns; `9` cross-lingual, `5` unaccented VI, `9` abstain, `20` new-evidence) | `15×3=45`; `5+5+5`; mins `≥3, ≥3, ≥5, ≥5` | PASS |
| Repeat-freeze determinism (`diff -u benchmark.lock.json`) | **0 bytes diff** | Deterministic freeze | PASS |
| Human review log (`data/benchmark/review_log.jsonl`) | **0 entries** | Human `accept` required (`A02-9`) | **BLOCKED** |

---

## 3. Measured Phase 2 Dev-Only Baseline (`R0`, NEVER Run on Test)

- **Index build:** `uv run --directory backend python -m app.cli.ingest --manifest ../data/synthetic/generated/manifest.jsonl --as-of 2026-01-01 --output ../.local/ingest_bge_full --provider bge-m3`
  - `active_docs_count=42`, `failure_count=0`, `total_chunks=750`, `chunks_per_doc: min=6 / median=17 / max=29`, `tokens_per_chunk (hf:BAAI/bge-m3): min=6 / median=122 / max=444`, `bytes_per_chunk max=1972`.
- **Dev baseline run:** `make dev-baseline` (`ALLOW_EXTERNAL_LLM=false`, real `BAAI/bge-m3` revision `5617a9f61b028005a4858fdac845db406aefb181` + `NumpyDenseRetriever` + offline `FakeLLMProvider`, artifact `.local/phase2_dev_baseline.json`):

| Metric (`dev` split, `N_pos = 36`, `N_abstain_diag = 14`) | Chunk-Level `R0` | Source-Level `R0` |
|---|---:|---:|
| **Hit@1** | 0.8056 | 0.9167 |
| **Recall@1** | 0.7361 | 0.9028 |
| **MRR@1** | 0.8056 | 0.9167 |
| **nDCG@1** | 0.8056 | 0.9167 |
| **Hit@3** | 0.8611 | 0.9722 |
| **Recall@3** | 0.7731 | 0.9722 |
| **MRR@3** | 0.8287 | 0.9352 |
| **nDCG@3** | 0.7739 | 0.9444 |
| **Hit@5** | **0.8611** | **0.9722** |
| **Recall@5** | **0.8380** | **0.9722** |
| **MRR@5** | **0.8287** | **0.9352** |
| **nDCG@5** | **0.8081** | **0.9444** |
| **EvidenceCoverage@5 / AllEvidenceSuccess@5** | **0.8333 / 0.8056** | — |
| **Unauthorized ACL leaks** | **0** | **0** |
| **Offline `FakeLLMProvider` mechanical citation validity** | **50 / 50 (100%)** | — |

- **Offline lint & unit tests:** `make lint` (`ruff check`, `ruff format --check`, `mypy app --strict` across 41 source files) PASS; `make test` (`ALLOW_EXTERNAL_LLM=false pytest`) **53/53 passed** in 1.14s.

### 3.1 Live DeepSeek API Smoke & Bilingual Token Calibration (`P2.06`, `A02-7`, `A02-8`)
- **Command:** `uv run --directory backend python ../scripts/smoke_deepseek.py` (user-approved synthetic fixtures only; `model=deepseek-chat`, `response_format={"type":"json_object"}`, `temperature=0`, `seed=42`, local `.env` gitignored).
- **Totals (5 calls, `0` retries):** `9,196` prompt tokens (`1,024` cache-hit tokens across calls 2–5), `385` completion tokens, estimated cost **`$0.002702`**.

| Smoke Query | ACL Groups | Status | Citations | Est. Prompt Tok | Actual Prompt Tok | Est/Actual Ratio | Retries |
|---|---|---|---|---:|---:|---:|---:|
| `smoke-01-vi-exact` (`HR-LEAVE-007`, 12 days) | `all` | `answered` | `S1, S5` | 3,178 | 2,317 | **1.372** | 0 |
| `smoke-02-en-cross` (EN → VI `GEN-HBK-001` v2, 60k VND) | `all` | `answered` | `S1, S3` | 2,020 | 1,455 | **1.388** | 0 |
| `smoke-03-vi-cross-en` (VI → EN `ENG-DEP-002` v2, 10 min) | `engineering` | `answered` | `S1, S2` | 2,727 | 1,544 | **1.766** | 0 |
| `smoke-04-unanswerable` (EV subsidy explicitly excluded in `GEN-BEN-001`) | `all` | `answered` | `S1` | 3,310 | 2,054 | **1.611** | 0 |
| `smoke-05-acl-denied-finance` (`FIN-BUD-001` denied to `all`) | `all` | `insufficient_evidence` | `[]` | 2,931 | 1,826 | **1.605** | 0 |

- **Calibration conclusion (`A02-8`):** Conservative estimator stays strictly above actual DeepSeek `usage.prompt_tokens` (`1.372x–1.766x` across VI and EN) → zero risk of silent prompt truncation, `json_object` mode succeeded on 5/5 calls with 0 retries, `reference_date: 2026-01-01` resolved v2 policies cleanly (`60,000 VND`, `10 min`, `12 days`), and ACL-denied finance query cleanly abstained with zero leaks.

---

## 4. Acceptance Criteria & Security Gate Status

| Gate | Description | Status | Evidence |
|---|---|---|---|
| `A02-1` | Exact cosine top-K + deterministic tie-break + ACL filtering | **PASS** | `test_a02_1_exact_cosine_topk_tiebreak_and_acl_exclusion` |
| `A02-2` | Empty allowlist skips retrieval & LLM | **PASS** | `test_a02_2_empty_allowlist_skips_retrieval_and_llm` (`0` embedder/LLM calls) |
| `A02-3` | Valid citations map accurately to `CitationItem` | **PASS** | `test_a02_3_a02_4_sec21_sec55_*` + CLI query smoke on real BGE-M3 index |
| `A02-4` | Invented/mismatched citations rejected; subset accepted | **PASS** | `test_a02_3_a02_4_sec21_sec55_*` + single retry recovery & `502` test |
| `A02-5` | Genuine abstention safe (ignores model free text) | **PASS** | `test_a02_5_safe_abstention_and_single_retry_recovery_and_502` |
| `A02-6` | Infra/timeout/429 errors never masked & `SEC30` kill-switch | **PASS** | `test_a02_6_sec30_deepseek_kill_switch_payload_backoff_timeout_and_cost_cap` |
| `A02-7` | Dev baseline & 5 real DeepSeek smoke queries recorded | **PASS** | Real BGE-M3 `R0` dev baseline + 5 live DeepSeek synthetic smoke queries recorded (`9,196` prompt / `385` completion tokens, `$0.002702`, 0 retries) |
| `A02-8` | Bilingual token budget calibrated vs DeepSeek `usage.prompt_tokens`, `json_object`, `reference_date` | **PASS** | Live `estimator/actual` ratio `1.372–1.766` across VI/EN, `json_object` 5/5 valid on first attempt, `reference_date: 2026-01-01` verified |
| `A02-9` | All 50 dev + 150 test + gold mapping + 60 gen subset + multi-turn frozen & human-reviewed | **PARTIAL / BLOCKED** | Mechanical freeze, 0 unmappable positives, 0 family overlap, exact quotas & SHA256 lock PASS; human `review_log.jsonl` sign-off BLOCKED awaiting real human review |
| `SEC21` | Invented model citation label rejected/retried | **PASS** | `test_a02_3_a02_4_sec21_sec55_*` + `test_a02_5_*` |
| `SEC30` | `ALLOW_EXTERNAL_LLM=false` → `503 EXTERNAL_LLM_DISABLED`, 0 outbound calls | **PASS** | `test_a02_6_sec30_*` (`len(calls) == 0`) |
| `SEC55` | Grouped `[S1, S2]` normalized, subset accepted, malformed rejected | **PASS** | `test_a02_3_a02_4_sec21_sec55_*` |

---

## 5. Remaining Blockers & Next Phase

1. **Human Review Sign-Off (`A01-17`, `A02-9`):** Review the canonical corpus and benchmark rows and record `"decision": "accept"` entries in `data/benchmark/review_log.jsonl` before formal Phase 7 evaluation freeze.
2. **Next Phase:** **Phase 3 — Milvus (`FLAT`), BM25, Hybrid Retrieval & Reranking** (`P3.01`–`P3.07`, `A03-1`–`A03-12`).
