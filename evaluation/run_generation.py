"""Phase 7 single-turn generation & Human Rubric sheet builder (P7.04, A07-5, A07-9).

Defaults to offline FakeLLMProvider unless `--llm deepseek --confirm-paid-budget` is passed.
Never modifies frozen benchmark data or substitutes NaN with 0.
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

from evaluation.phase7_lib import (  # noqa: E402
    RUBRIC_RULES_ST_V4,
    BudgetGuardedLLM,
    BudgetLedger,
    effective_paid_budget,
    finalize_paid_attempt,
    reserve_run_directory,
)
from evaluation.run_retrieval import (  # noqa: E402
    BENCH,
    GRID_ANALYZERS,
    INDEX_DIR,
    MANIFEST,
    _build_store,
    _collect_code_provenance,
    _jsonl,
    _sha256_file,
    _verify_frozen_artifacts,
)
from evaluation.run_test_retrieval import (  # noqa: E402
    LOCKED_ANALYZER,
    LOCKED_CONFIG,
    verify_test_benchmark_lock,
)

from app.core.config import get_settings  # noqa: E402
from app.domain.rag import AnswerStatus, GenerationConfig, RetrievalConfig  # noqa: E402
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


def select_generation_rows(
    root: Path, *, dev_pilot: bool
) -> tuple[list[dict[str, Any]], str, dict[str, Any]]:
    from evaluation.ragas_contract import prepare_dev_plan

    if dev_pilot:
        plan = prepare_dev_plan(root)
        split = "dev"
    else:
        plan = json.loads((root / "data/benchmark/test/generation_subset.json").read_text())
        split = "test"
        if len(plan["question_ids"]) != 60:
            raise ValueError("Expected 60 frozen TEST subset IDs")
    rows = {r["id"]: r for r in _jsonl(root / f"data/benchmark/{split}/questions.jsonl")}
    return [rows[qid] for qid in plan["question_ids"]], split, plan


def reject_unavailable_dev_generator(exc: Any) -> None:
    if (getattr(exc, "details", None) or {}).get("upstream_status") in (400, 401, 403, 404):
        raise RuntimeError("DEV generator rejected; original configuration preserved, no fallback")


def generation_ledger(root: Path, *, dev_pilot: bool) -> BudgetLedger:
    return BudgetLedger(
        root
        / "runs"
        / ("phase7_ragas" if dev_pilot else "phase7_offline_analysis")
        / "budget_ledger.json",
        approved_budget_usd=0.10 if dev_pilot else 1.40,
    )


async def _run_async(args: argparse.Namespace) -> int:
    settings = get_settings()
    if args.llm == "deepseek":
        if not args.confirm_paid_budget:
            raise SystemExit(
                "Refusing to call paid DeepSeek API without explicit --confirm-paid-budget."
            )
        if not settings.allow_external_llm:
            raise SystemExit("ALLOW_EXTERNAL_LLM=false blocks outbound DeepSeek calls (SEC30).")

    run_dir = reserve_run_directory(ROOT, args.run_id)
    started_at = datetime.now(UTC).isoformat()
    code_provenance = _collect_code_provenance()
    code_provenance["code_file_sha256"].update(
        {
            str(path.relative_to(ROOT)): _sha256_file(path)
            for path in (Path(__file__), ROOT / "evaluation/ragas_contract.py")
        }
    )
    test_lock = verify_test_benchmark_lock()

    subset_rows, split, subset_payload = select_generation_rows(
        ROOT, dev_pilot=getattr(args, "dev_pilot", False)
    )
    (run_dir / "subset.json").write_text(json.dumps(subset_payload, indent=2))
    principals = json.loads((BENCH / "principals.json").read_text(encoding="utf-8"))

    repo = FileBackedChunkRepository.from_ingest_dir(manifest_path=MANIFEST, index_dir=INDEX_DIR)
    artifact_checks = _verify_frozen_artifacts(repo)
    corpus_hash = artifact_checks["corpus_freeze_hash"]

    from app.domain.rag import Principal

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
    ledger = generation_ledger(ROOT, dev_pilot=split == "dev")
    attempt_id: str | None = None
    if args.llm == "deepseek":
        if not args.confirm_paid_budget:
            raise SystemExit(
                "Refusing to call paid DeepSeek API without explicit --confirm-paid-budget."
            )
        if not settings.allow_external_llm:
            raise SystemExit("ALLOW_EXTERNAL_LLM=false blocks outbound DeepSeek calls (SEC30).")
        rem = ledger.require_headroom(0.01)
        attempt_id = ledger.start_attempt(run_id=args.run_id, scope="single-turn generation")
        aid_cap = attempt_id

        def _on_usage(tr: CostTracker) -> None:
            ledger.update_attempt(
                attempt_id=aid_cap,
                estimated_cost_usd=tr.total_cost_usd,
                calls=max(tr.call_count, tr.outbound_call_count),
                status="in_progress",
                unknown_usage_calls=tr.unaccounted_call_count,
            )

        tracker = CostTracker(
            max_cost_usd=effective_paid_budget(
                float(args.max_cost_usd), rem, settings.llm_max_cost_usd_per_run
            ),
            min_call_headroom_usd=0.002,
            on_state_change=_on_usage,
        )
        llm_provider: Any = BudgetGuardedLLM(
            DeepSeekLLMProvider(
                api_key=settings.deepseek_api_key.get_secret_value(),
                base_url=settings.llm_base_url,
                model_name=settings.llm_model,
                allow_external_llm=settings.allow_external_llm,
                cost_tracker=tracker,
            )
        )
    else:
        tracker = CostTracker(max_cost_usd=float(args.max_cost_usd))
        llm_provider = BudgetGuardedLLM(FakeLLMProvider())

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
    gen_rows: list[dict[str, Any]] = []
    rubric_rows: list[dict[str, Any]] = []
    mode_stats: dict[str, dict[str, Any]] = {}
    run_completed = False
    run_error: str | None = None

    async def _run_modes() -> None:
        nonlocal run_completed
        for mode in modes:
            valid_count = 0
            error_count = 0
            policy_matches = 0
            prompt_tokens = 0
            completion_tokens = 0
            cache_hit_tokens = 0
            cost_usd = 0.0

            for idx, row in enumerate(subset_rows, start=1):
                pc = principals[str(row["principal_fixture"])]
                principal = Principal(
                    user_id=pc["user_id"], role=pc["role"], group_slugs=tuple(pc["group_slugs"])
                )
                as_of = date.fromisoformat(str(row["evaluation_as_of"]))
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
                try:
                    resp = await rag.answer(
                        question=str(row["question"]),
                        principal=principal,
                        as_of=as_of,
                        retrieval_config=rc,
                        generation_config=gen_cfg,
                    )
                    valid_count += 1
                    p_match = _policy_match(str(row["expected_policy"]), resp.answer_status.value)
                    if p_match:
                        policy_matches += 1
                    prompt_tokens += resp.usage.prompt_tokens
                    completion_tokens += resp.usage.completion_tokens
                    cache_hit_tokens += resp.usage.prompt_cache_hit_tokens
                    cost_usd += resp.usage.estimated_cost_usd
                    out_row = {
                        "mode": mode,
                        "question_id": str(row["id"]),
                        "evaluation_group": str(row["evaluation_group"]),
                        "expected_policy": str(row["expected_policy"]),
                        "answerable": bool(row["answerable"]),
                        "question": str(row["question"]),
                        "gold_answer": row.get("gold_answer"),
                        "gold_evidence": row.get("gold_evidence", []),
                        "answer_status": resp.answer_status.value,
                        "policy_match": p_match,
                        "answer": resp.answer,
                        "citations": [c.model_dump(mode="json") for c in resp.citations],
                        "supplied_chunk_ids": [str(c) for c in resp.supplied_chunk_ids],
                        "usage": resp.usage.model_dump(),
                        "retry_count": resp.retry_count,
                        "error": None,
                    }
                except Exception as exc:
                    if split == "dev":
                        (run_dir / "last_generation_error.json").write_text(
                            json.dumps(
                                {
                                    "question_id": row["id"],
                                    "mode": mode,
                                    "error_type": type(exc).__name__,
                                    "upstream_status": (getattr(exc, "details", None) or {}).get(
                                        "upstream_status"
                                    ),
                                    "code_provenance": code_provenance,
                                    "note": "Not a human-review packet or valid calibration output",
                                },
                                indent=2,
                            )
                        )
                        reject_unavailable_dev_generator(exc)
                    error_count += 1
                    print(
                        f"[{mode} {idx}/{len(subset_rows)}] ERROR {type(exc).__name__}: {exc}",
                        flush=True,
                    )
                    out_row = {
                        "mode": mode,
                        "question_id": str(row["id"]),
                        "evaluation_group": str(row["evaluation_group"]),
                        "expected_policy": str(row["expected_policy"]),
                        "answerable": bool(row["answerable"]),
                        "question": str(row["question"]),
                        "gold_answer": row.get("gold_answer"),
                        "gold_evidence": row.get("gold_evidence", []),
                        "answer_status": "error",
                        "policy_match": False,
                        "answer": "",
                        "citations": [],
                        "supplied_chunk_ids": [],
                        "usage": {},
                        "retry_count": 0,
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                gen_rows.append(out_row)
                rubric_rows.append(
                    {
                        "mode": mode,
                        "question_id": str(row["id"]),
                        "evaluation_group": str(row["evaluation_group"]),
                        "expected_policy": str(row["expected_policy"]),
                        "question": str(row["question"]),
                        "gold_answer": row.get("gold_answer"),
                        "model_answer": out_row["answer"],
                        "answer_status": out_row["answer_status"],
                        "citations_count": len(out_row["citations"]),
                        "rubric_rules": RUBRIC_RULES_ST_V4,
                        "reviewer": None,
                        "reviewed_at": None,
                        "answer_correctness": None,
                        "faithfulness": None,
                        "citation_support": None,
                        "policy_adherence": None,
                        "notes": "",
                    }
                )
                if idx % 10 == 0 or idx == len(subset_rows):
                    print(
                        f"[{mode} {idx}/{len(subset_rows)}] "
                        f"valid={valid_count} err={error_count} cost=${cost_usd:.4f}",
                        flush=True,
                    )
            mode_stats[mode] = {
                "denominator_total": len(subset_rows),
                "valid_count": valid_count,
                "error_count": error_count,
                "policy_match_count": policy_matches,
                "policy_match_rate": round(policy_matches / len(subset_rows), 4),
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "cache_hit_tokens": cache_hit_tokens,
                "estimated_cost_usd": round(cost_usd, 6),
            }
        run_completed = True

    try:
        await _run_modes()
    except BaseException as exc:
        run_error = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        finalize_paid_attempt(
            ledger=ledger,
            attempt_id=attempt_id,
            run_id=args.run_id,
            scope="single-turn generation",
            trackers=[tracker],
            in_flight=llm_provider.in_flight,
            unknown_usage_calls=llm_provider.unknown_usage_calls,
            completed=run_completed,
            error=run_error,
        )

    with (run_dir / "generation.jsonl").open("w", encoding="utf-8") as fh:
        for r in gen_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    with (run_dir / "human_rubric.jsonl").open("w", encoding="utf-8") as fh:
        for r in rubric_rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    if split == "dev":
        from evaluation.ragas_contract import export_dev_packets

        export_dev_packets(ROOT, run_dir, gen_rows, generator=args.llm)

    gen_summary = {
        "run_id": args.run_id,
        "llm_mode": args.llm,
        "llm_model": llm_provider.model_name,
        "started_at": started_at,
        "completed_at": datetime.now(UTC).isoformat(),
        "split": split,
        "subset_sha256": _sha256_file(
            run_dir / "subset.json" if split == "dev" else BENCH / "test/generation_subset.json"
        ),
        "modes": mode_stats,
        "secondary_llm_judge": {
            "status": "NOT_RUN",
            "reason": (
                "No separate non-DeepSeek judge model family configured; "
                "primary evaluation uses Human Rubric."
            ),
        },
        "code_provenance": code_provenance,
        "test_lock_checks": test_lock,
        "collection_verification": collection_verif,
    }
    (run_dir / "generation_summary.json").write_text(
        json.dumps(gen_summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Saved generation artifacts to {run_dir}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Phase 7 single-turn generation runner (P7.04).")
    parser.add_argument("--run-id", default="phase7_test_generation")
    parser.add_argument("--modes", default="R0,R3")
    parser.add_argument("--llm", choices=("fake", "deepseek"), default="fake")
    parser.add_argument("--max-cost-usd", type=float, default=2.0)
    parser.add_argument("--confirm-paid-budget", action="store_true")
    parser.add_argument(
        "--dev-pilot", action="store_true", help="Frozen DEV-only Ragas calibration pilot"
    )
    args = parser.parse_args()
    return asyncio.run(_run_async(args))


if __name__ == "__main__":
    raise SystemExit(main())
