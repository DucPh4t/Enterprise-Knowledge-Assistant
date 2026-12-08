# ADR-0003: DeepSeek API Primary LLM & No LangChain/LlamaIndex Orchestration

- **Status:** Accepted
- **Date:** 2026-12-08
- **Spec Reference:** `ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md` (§2, §3.0, §8.1–§8.3, `P2.02`)

## Context

EKA runs on a single 16 GiB RAM laptop (Apple M4 / Docker VM) while hosting PostgreSQL, Redis, Milvus (`etcd` + `MinIO`), and local bilingual retrieval models (`BAAI/bge-m3` + `BAAI/bge-reranker-v2-m3`). Running an additional local 3B–7B LLM alongside those services leaves minimal RAM headroom and lowers Vietnamese/English grounding quality.

Additionally, RAG orchestration frameworks (LangChain / LlamaIndex) obscure prompt token accounting, citation validation, retry semantics, ACL checkpoint ordering, and HTTP error mapping.

## Decision

1. **Primary LLM Provider — DeepSeek API (`deepseek-chat`) via direct `httpx`:**
   - Implemented in `backend/app/providers/llm.py` (`DeepSeekLLMProvider`) calling `POST {LLM_BASE_URL}/chat/completions` directly over HTTPS using `httpx.AsyncClient`.
   - Enforces `ALLOW_EXTERNAL_LLM=true` as a hard kill-switch before any outbound request (`503 EXTERNAL_LLM_DISABLED`, `SEC30`).
   - Enforces `response_format={"type": "json_object"}`, `temperature=0`, `max_tokens=MAX_OUTPUT_TOKENS`, `stream=false`, `seed=42`, bounded retry backoff on 429/5xx, strict `504 LLM_TIMEOUT` on timeout, and a cumulative USD cost cap (`LLM_MAX_COST_USD_PER_RUN`).
   - Captures `usage.prompt_tokens`, `usage.completion_tokens`, `prompt_cache_hit_tokens`, and `prompt_cache_miss_tokens` for transparent budget calibration (`A02-8`) and cost reporting.
   - Only **synthetic/public** documents may be sent to external LLM APIs; unit tests and PR CI always run offline with `FakeLLMProvider` (`ALLOW_EXTERNAL_LLM=false`).
2. **No LangChain / LlamaIndex in Core RAG:**
   - Retrieval (`app/retrieval/`), context packing & token budgeting (`app/generation/context.py`), versioned prompts (`app/generation/prompts.py`), strict citation normalization/validation (`app/generation/citations.py`), and `RAGService` (`app/services/rag.py`) are implemented directly in typed Python (`mypy --strict`) with zero framework abstraction layers.
3. **Optional Offline Fallback:**
   - The `LLMProvider` protocol remains provider-agnostic so an optional offline Ollama adapter can be plugged in without modifying `RAGService` or API contracts.

## Consequences

- **Positive:** Frees 3–6 GiB RAM locally, yields strong Vietnamese/English JSON adherence, gives full visibility into exact HTTP payloads, prompt budgets, retry paths, ACL checkpoints, and cost limits, and keeps PR CI 100% deterministic and offline.
- **Trade-offs:** Live LLM generation requires an active `DEEPSEEK_API_KEY` and internet connectivity; cloud inference may exhibit minor floating-point non-determinism despite `temperature=0` and `seed=42`, which must be documented in evaluation reports.
