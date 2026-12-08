"""Phase 2 local RAG CLI: query frozen Phase 1 index with ACL & reference_date (P2.04)."""

from __future__ import annotations

import argparse
import asyncio
import json
from datetime import date
from pathlib import Path

from app.core.config import Settings
from app.domain.rag import GenerationConfig, Principal, RetrievalConfig
from app.providers.embedding import (
    BgeM3EmbeddingProvider,
    EmbeddingProvider,
    FakeEmbeddingProvider,
)
from app.providers.llm import DeepSeekLLMProvider, FakeLLMProvider, LLMProvider
from app.retrieval.dense import NumpyDenseRetriever
from app.retrieval.repository import FileBackedChunkRepository
from app.services.rag import RAGService


def _build_embedder(provider_kind: str, settings: Settings) -> EmbeddingProvider:
    if provider_kind == "bge-m3":
        return BgeM3EmbeddingProvider(
            model_name=settings.embedding_model,
            device=settings.model_device,
            dtype=settings.model_dtype,
            batch_size=settings.model_batch_size,
        )
    return FakeEmbeddingProvider()


def _build_llm(provider_kind: str, settings: Settings) -> LLMProvider:
    if provider_kind == "deepseek":
        return DeepSeekLLMProvider.from_settings(settings)
    return FakeLLMProvider()


async def _run_query(args: argparse.Namespace) -> int:
    settings = Settings()
    repo = FileBackedChunkRepository.from_ingest_dir(
        manifest_path=Path(args.manifest).resolve(),
        index_dir=Path(args.index_dir).resolve(),
    )
    embedder = _build_embedder(args.embedding_provider, settings)
    llm = _build_llm(args.llm_provider, settings)
    retriever = NumpyDenseRetriever(repository=repo, embedder=embedder)

    service = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm,
        llm_context_window=settings.llm_context_window,
        context_token_budget=settings.context_token_budget,
        max_output_tokens=settings.max_output_tokens,
        max_chat_history_turns=settings.max_chat_history_turns,
        max_question_chars=settings.max_question_chars,
        request_timeout_seconds=settings.chat_request_timeout_seconds,
    )

    allowed_groups = tuple(g.strip() for g in str(args.allowed_groups).split(",") if g.strip())
    principal = Principal(
        user_id=args.user_id,
        role=args.role,
        group_slugs=allowed_groups,
        is_active=not args.inactive_user,
    )
    as_of = date.fromisoformat(args.as_of)

    response = await service.answer(
        question=args.question,
        principal=principal,
        as_of=as_of,
        retrieval_config=RetrievalConfig(
            top_k=settings.dense_top_k,
            context_top_k=settings.context_top_k,
            mode="R0",
        ),
        generation_config=GenerationConfig(
            model=settings.llm_model if args.llm_provider == "deepseek" else llm.model_name,
            temperature=settings.llm_temperature,
            max_tokens=settings.max_output_tokens,
            seed=settings.llm_seed,
            timeout_seconds=settings.llm_timeout_seconds,
            json_mode=True,
        ),
    )
    print(json.dumps(response.model_dump(mode="json"), ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="EKA Phase 2 CLI naive dense RAG query.")
    parser.add_argument("--manifest", required=True, help="Path to manifest.jsonl")
    parser.add_argument("--index-dir", required=True, help="Phase 1 ingest output directory")
    parser.add_argument("--question", required=True, help="User question in VI or EN")
    parser.add_argument("--as-of", default="2026-01-01", help="Reference date (YYYY-MM-DD)")
    parser.add_argument(
        "--allowed-groups",
        default="all",
        help="Comma-separated ACL group slugs (e.g., all,hr)",
    )
    parser.add_argument("--role", default="employee", choices=["employee", "manager", "admin"])
    parser.add_argument("--user-id", default="cli-user")
    parser.add_argument("--inactive-user", action="store_true")
    parser.add_argument(
        "--embedding-provider",
        choices=["fake", "bge-m3"],
        default="fake",
    )
    parser.add_argument(
        "--llm-provider",
        choices=["fake", "deepseek"],
        default="fake",
    )
    args = parser.parse_args()
    return asyncio.run(_run_query(args))


if __name__ == "__main__":
    raise SystemExit(main())
