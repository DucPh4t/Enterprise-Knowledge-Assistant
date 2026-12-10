"""Phase 7 separate multi-turn H0 evaluation runner (P7.08, §12.1.1, A07-11).

Evaluates the 15 frozen test conversations (45 turns, 30 follow-ups) with actual generated
history (never gold answer injection), H0 contextual retrieval, and separate Human Rubric output.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "backend") not in sys.path:
    sys.path.insert(0, str(ROOT / "backend"))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.run_retrieval import (  # noqa: E402
    BENCH,
    GRID_ANALYZERS,
    INDEX_DIR,
    MANIFEST,
    _build_store,
    _collect_code_provenance,
    _jsonl,
    _verify_frozen_artifacts,
)
from evaluation.run_test_retrieval import (  # noqa: E402
    LOCKED_ANALYZER,
    LOCKED_CONFIG,
    verify_test_benchmark_lock,
)

from app.core.config import get_settings  # noqa: E402
from app.domain.rag import (  # noqa: E402
    AnswerStatus,
    ChatHistoryTurn,
    GenerationConfig,
    Principal,
    RetrievalConfig,
)
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.llm import CostTracker, DeepSeekLLMProvider, FakeLLMProvider  # noqa: E402
from app.providers.reranker import BgeRerankerProvider  # noqa: E402
from app.retrieval.hybrid import MilvusRetriever  # noqa: E402
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402
from app.services.rag import RAGService  # noqa: E402


def _policy_match(expected_policy: str, answer_status: str) -> bool:
    if expected_policy in ("answer", "answer_current_version"):
        return answer_status == AnswerStatus.ANSWERED.value
    if expected_policy in ("abstain", "abstain_ambiguous"):
        return answer_status == AnswerStatus.INSUFFICIENT_EVIDENCE.value
    return False


async def _run_async(args: argparse.Namespace) -> int:
    if args.llm == "deepseek" and not args.confirm_paid_budget:
        raise SystemExit(
            "Refusing to call paid DeepSeek API without explicit --confirm-paid-budget."
        )

    started_at = datetime.now(UTC).isoformat()
    code_provenance = _collect_code_provenance()
    test_lock = verify_test_benchmark_lock()

    convs = _jsonl(BENCH / "multi_turn" / "test" / "conversations.jsonl")
    if len(convs) != 15:
        raise ValueError(f"Expected 15 multi-turn test conversations, got {len(convs)}")
    principals = json.loads((BENCH / "principals.json").read_text(encoding="utf-8"))

    repo = FileBackedChunkRepository.from_ingest_dir(manifest_path=MANIFEST, index_dir=INDEX_DIR)
    artifact_checks = _verify_frozen_artifacts(repo)
    corpus_hash = artifact_checks["corpus_freeze_hash"]

    admin = Principal(
        user_id="eval-admin",
        role="admin",
        group_slugs=("all", "hr", "engineering", "finance", "management"),
    )
    scope = repo.policy.build_retrieval_scope(admin, as_of=date(2026, 1, 1))
    ids = list(repo.chunk_ids_order)
    hydrated = repo.get_authorized_chunks(ids, admin, scope)
    ordered = [hydrated[c] for c in ids if c in hydrated]
    vectors = repo.embeddings[[i for i, c in enumerate(ids) if c in hydrated]]

    embedder = BgeM3EmbeddingProvider(model_name="BAAI/bge-m3", device="cpu", dtype="float32")
    reranker = BgeRerankerProvider(device="cpu")
    store, collection_verif = _build_store(
        repo,
        ordered,
        vectors,
        corpus_hash,
        LOCKED_ANALYZER,
        GRID_ANALYZERS[LOCKED_ANALYZER],
    )
    retriever = MilvusRetriever(store=store, repository=repo, embedder=embedder, reranker=reranker)

    settings = get_settings()
    if args.llm == "deepseek":
        if not args.confirm_paid_budget:
            raise SystemExit(
                "Refusing to call paid DeepSeek API without explicit --confirm-paid-budget."
            )
        if not settings.allow_external_llm:
            raise SystemExit("ALLOW_EXTERNAL_LLM=false blocks outbound DeepSeek calls (SEC30).")
        tracker = CostTracker(max_cost_usd=float(args.max_cost_usd))
        llm_provider: Any = DeepSeekLLMProvider(
            api_key=settings.deepseek_api_key.get_secret_value(),
            base_url=settings.llm_base_url,
            model_name=settings.llm_model,
            allow_external_llm=settings.allow_external_llm,
            cost_tracker=tracker,
        )
    else:
        llm_provider = FakeLLMProvider()

    rag = RAGService(
        access_policy=repo.policy,
        chunk_repository=repo,
        retriever=retriever,
        llm_provider=llm_provider,
        llm_context_window=settings.llm_context_window,
        context_token_budget=settings.context_token_budget,
        max_output_tokens=settings.max_output_tokens,
    )

    modes = tuple(args.modes.split(","))
    mt_rows: list[dict[str, Any]] = []
    rubric_rows: list[dict[str, Any]] = []
    mode_stats: dict[str, dict[str, Any]] = {}

    for mode in modes:
        total_turns = 0
        policy_matches = 0
        conv_all_policy_ok = 0
        cost_usd = 0.0

        for conv in convs:
            pc = principals[str(conv["principal_fixture"])]
            principal = Principal(
                user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
            )
            as_of = date.fromisoformat(str(conv["evaluation_as_of"]))
            history_turns: list[ChatHistoryTurn] = []
            conv_ok = True

            for turn in conv["turns"]:
                total_turns += 1
                q = str(turn["question"])
                # H0 baseline contextual query: prepend previous user turn when present
                h0_query = f"{history_turns[-1].question}\n{q}" if history_turns else q
                rc = RetrievalConfig(
                    mode=mode,
                    dense_top_k=LOCKED_CONFIG["topk"],
                    sparse_top_k=LOCKED_CONFIG["topk"],
                    fusion_top_k=LOCKED_CONFIG["fusion"],
                    rrf_k=LOCKED_CONFIG["rrf_k"],
                    context_top_k=5,
                    principal=principal,
                )
                gen_cfg = GenerationConfig(
                    model=llm_provider.model_name,
                    temperature=0.0,
                    max_tokens=settings.max_output_tokens,
                    seed=settings.llm_seed,
                    timeout_seconds=settings.llm_timeout_seconds,
                )
                resp = await rag.answer(
                    question=h0_query,
                    principal=principal,
                    as_of=as_of,
                    retrieval_config=rc,
                    generation_config=gen_cfg,
                    history_turns=list(history_turns),
                )
                p_match = _policy_match(str(turn["expected_policy"]), resp.answer_status.value)
                if p_match:
                    policy_matches += 1
                else:
                    conv_ok = False
                cost_usd += resp.usage.estimated_cost_usd
                history_turns.append(
                    ChatHistoryTurn(
                        question=q,
                        answer=resp.answer,
                        source_chunk_ids=[c.chunk_id for c in resp.citations],
                    )
                )
                mt_rows.append(
                    {
                        "mode": mode,
                        "conversation_id": str(conv["conversation_id"]),
                        "slice_type": str(conv.get("slice_type", "")),
                        "turn_index": int(turn["turn_index"]),
                        "query_rewrite_enabled": False,
                        "question": q,
                        "h0_query": h0_query,
                        "expected_policy": str(turn["expected_policy"]),
                        "gold_answer": turn.get("gold_answer"),
                        "answer_status": resp.answer_status.value,
                        "policy_match": p_match,
                        "answer": resp.answer,
                        "citations": [c.model_dump(mode="json") for c in resp.citations],
                        "usage": resp.usage.model_dump(),
                    }
                )
                rubric_rows.append(
                    {
                        "mode": mode,
                        "conversation_id": str(conv["conversation_id"]),
                        "turn_index": int(turn["turn_index"]),
                        "question": q,
                        "gold_answer": turn.get("gold_answer"),
                        "model_answer": resp.answer,
                        "expected_policy": str(turn["expected_policy"]),
                        "answer_status": resp.answer_status.value,
                        "reviewer": None,
                        "reviewed_at": None,
                        "answer_correctness": None,
                        "faithfulness": None,
                        "citation_support": None,
                        "policy_adherence": None,
                        "notes": "",
                    }
                )
            if conv_ok:
                conv_all_policy_ok += 1

        mode_stats[mode] = {
            "conversations": len(convs),
            "turns": total_turns,
            "policy_match_count": policy_matches,
            "policy_match_rate": round(policy_matches / total_turns, 4),
            "three_turn_policy_success": conv_all_policy_ok,
            "estimated_cost_usd": round(cost_usd, 6),
        }

    run_dir = ROOT / "runs" / args.run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    with (run_dir / "multi_turn.jsonl").open("w", encoding="utf-8") as fh:
        for r in mt_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (run_dir / "human_rubric_multi_turn.jsonl").open("w", encoding="utf-8") as fh:
        for r in rubric_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    summary = {
        "run_id": args.run_id,
        "llm_mode": args.llm,
        "llm_model": llm_provider.model_name,
        "query_rewrite_enabled": False,
        "started_at": started_at,
        "completed_at": datetime.now(UTC).isoformat(),
        "modes": mode_stats,
        "code_provenance": code_provenance,
        "test_lock_checks": test_lock,
        "collection_verification": collection_verif,
    }
    (run_dir / "multi_turn_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Saved multi-turn artifacts to {run_dir}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Phase 7 multi-turn H0 evaluation runner (P7.08).")
    parser.add_argument("--run-id", default="phase7_multi_turn")
    parser.add_argument("--modes", default="R0,R3")
    parser.add_argument("--llm", choices=("fake", "deepseek"), default="fake")
    parser.add_argument("--max-cost-usd", type=float, default=2.0)
    parser.add_argument("--confirm-paid-budget", action="store_true")
    args = parser.parse_args()
    return asyncio.run(_run_async(args))


if __name__ == "__main__":
    raise SystemExit(main())
