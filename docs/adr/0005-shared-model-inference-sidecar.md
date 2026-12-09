# ADR-0005: Shared Local Model-Inference Sidecar (`model-service`)

- **Status:** Accepted (Phase 4, `P4.02`, `A04-20`)
- **Date:** 2026-12-09

## Context

Both the FastAPI API process (interactive query embedding and cross-encoder reranking) and the background ingestion worker (document chunk embedding) require `BAAI/bge-m3` (1024-d) and `BAAI/bge-reranker-v2-m3`. Loading ~3.5 GB of model weights separately in both processes would exhaust local RAM on 16 GiB developer machines.

## Decision

Run a single loopback-only Uvicorn process (`app/model_service_main.py`, `--workers 1`, bound to `127.0.0.1:8001`) that lazily loads `BAAI/bge-m3` and `BAAI/bge-reranker-v2-m3` once, enforces `MODEL_INFERENCE_CONCURRENCY=1`, `MODEL_BATCH_SIZE=8`, bounded request body/queue limits, and schedules requests with two non-preemptive priority lanes:
- `interactive` (query embed + rerank) is always dequeued before `ingest` (document chunk embed).
- Queue overflow or exceeding `MODEL_SERVICE_MAX_QUEUE_WAIT_SECONDS` returns `503 MODEL_SERVICE_BUSY`.
- API and Worker communicate over `HttpEmbeddingProvider` and `HttpRerankerProvider` (`app/providers/model_client.py`).

## Consequences

- Only one copy of `BAAI/bge-m3` and `BAAI/bge-reranker-v2-m3` resides in RAM.
- Interactive chat queries are delayed by at most one in-flight `MODEL_BATCH_SIZE=8` ingest batch during concurrent corpus ingestion.
