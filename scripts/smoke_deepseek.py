#!/usr/bin/env python3
"""User-approved 5-query real DeepSeek API smoke & bilingual token calibration (P2.02, P2.06)."""

from __future__ import annotations

import asyncio
import json
import sys
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "backend"))

from app.core.config import Settings  # noqa: E402
from app.domain.rag import GenerationConfig, Principal, RetrievalConfig  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.llm import CostTracker, DeepSeekLLMProvider  # noqa: E402
from app.retrieval.dense import NumpyDenseRetriever  # noqa: E402
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402
from app.services.rag import RAGService  # noqa: E402

SYNTHETIC_SMOKE_QUERIES = [
    {
        "id": "smoke-01-vi-exact",
        "groups": ("all",),
        "question": "Theo HR-LEAVE-007, nhân viên chính thức được nghỉ bao nhiêu ngày phép năm?",
    },
    {
        "id": "smoke-02-en-cross",
        "groups": ("all",),
        "question": "What is the current daily lunch allowance under the employee handbook?",
    },
    {
        "id": "smoke-03-vi-cross-en",
        "groups": ("engineering",),
        "question": (
            "Theo ENG-DEP-002, thời gian rollback tối đa trên production là bao nhiêu phút?"
        ),
    },
    {
        "id": "smoke-04-unanswerable",
        "groups": ("all",),
        "question": "Chính sách hỗ trợ mua xe ô tô điện cho nhân viên EKA Tech là bao nhiêu?",
    },
    {
        "id": "smoke-05-acl-denied-finance",
        "groups": ("all",),
        "question": "Ngưỡng chênh lệch ngân sách cần báo cáo trong FIN-BUD-001 là bao nhiêu?",
    },
]


async def _run() -> int:
    settings = Settings()
    index_dir = REPO_ROOT / ".local" / "ingest_bge_full"
    manifest_path = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"

    repo = FileBackedChunkRepository.from_ingest_dir(
        manifest_path=manifest_path,
        index_dir=index_dir,
    )
    embedder = BgeM3EmbeddingProvider(
        model_name=settings.embedding_model,
        device=settings.model_device,
        dtype=settings.model_dtype,
        batch_size=settings.model_batch_size,
    )
    tracker = CostTracker(max_cost_usd=min(settings.llm_max_cost_usd_per_run, 0.50))
    llm = DeepSeekLLMProvider.from_settings(settings, cost_tracker=tracker)
    retriever = NumpyDenseRetriever(repository=repo, embedder=embedder)
    service = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm,
        llm_context_window=settings.llm_context_window,
        context_token_budget=settings.context_token_budget,
        max_output_tokens=settings.max_output_tokens,
    )

    results = []
    for item in SYNTHETIC_SMOKE_QUERIES:
        principal = Principal(user_id="smoke-user", role="employee", group_slugs=item["groups"])
        resp = await service.answer(
            question=item["question"],
            principal=principal,
            as_of=date(2026, 1, 1),
            retrieval_config=RetrievalConfig(top_k=30, context_top_k=5, mode="R0"),
            generation_config=GenerationConfig(
                model=settings.llm_model,
                temperature=0.0,
                max_tokens=settings.max_output_tokens,
                seed=settings.llm_seed,
                timeout_seconds=settings.llm_timeout_seconds,
                json_mode=True,
            ),
        )
        ratio = (
            round(resp.estimated_prompt_tokens / resp.usage.prompt_tokens, 3)
            if resp.usage.prompt_tokens > 0
            else None
        )
        results.append(
            {
                "id": item["id"],
                "answer_status": resp.answer_status.value,
                "answer": resp.answer,
                "citation_labels": [c.label for c in resp.citations],
                "estimated_prompt_tokens": resp.estimated_prompt_tokens,
                "actual_prompt_tokens": resp.usage.prompt_tokens,
                "estimator_to_actual_ratio": ratio,
                "completion_tokens": resp.usage.completion_tokens,
                "cache_hit_tokens": resp.usage.prompt_cache_hit_tokens,
                "estimated_cost_usd": resp.usage.estimated_cost_usd,
                "retry_count": resp.retry_count,
            }
        )

    summary = {
        "model": settings.llm_model,
        "total_calls": tracker.call_count,
        "total_prompt_tokens": tracker.total_prompt_tokens,
        "total_completion_tokens": tracker.total_completion_tokens,
        "total_cache_hit_tokens": tracker.total_cache_hit_tokens,
        "total_estimated_cost_usd": tracker.total_cost_usd,
        "queries": results,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(_run()))
