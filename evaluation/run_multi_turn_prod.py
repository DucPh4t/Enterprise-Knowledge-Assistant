"""Phase 7 multi-turn H0 evaluation via real ChatService + AuthorizationService (P7.08).

Uses an isolated PostgreSQL schema and isolated Milvus collection seeded from the frozen
723-chunk snapshot, preserving actual generated history, H0 evidence reuse, and provenance.
"""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import json
import os
import sys
import time
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Any
from uuid import NAMESPACE_URL, UUID, uuid4, uuid5

import numpy as np
from sqlalchemy import create_engine, event, select, text
from sqlalchemy.orm import sessionmaker

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "backend") not in sys.path:
    sys.path.insert(0, str(ROOT / "backend"))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.phase7_lib import BudgetLedger  # noqa: E402
from evaluation.run_retrieval import (  # noqa: E402
    BENCH,
    GRID_ANALYZERS,
    INDEX_DIR,
    MANIFEST,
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
from app.db.models import (  # noqa: E402
    Base,
    Chunk,
    Document,
    DocumentACL,
    DocumentVersion,
    Group,
    IndexGeneration,
    IngestionJob,
    MessageSource,
    User,
    UserGroup,
)
from app.domain.rag import AnswerStatus, Principal  # noqa: E402
from app.providers.embedding import BgeM3EmbeddingProvider  # noqa: E402
from app.providers.llm import CostTracker, DeepSeekLLMProvider, FakeLLMProvider  # noqa: E402
from app.providers.reranker import BgeRerankerProvider  # noqa: E402
from app.retrieval.hybrid import MilvusRetriever  # noqa: E402
from app.retrieval.milvus_store import MilvusConfig, MilvusStore  # noqa: E402
from app.retrieval.pg_repository import PgChunkRepository  # noqa: E402
from app.retrieval.repository import FileBackedChunkRepository  # noqa: E402
from app.services.authz import AuthorizationService  # noqa: E402
from app.services.chat import ChatService  # noqa: E402


def _db_url() -> str:
    env_url = os.environ.get("DATABASE_URL", "")
    if env_url and "CHANGE_ME" not in env_url:
        return env_url
    return "postgresql+psycopg://eka:eka_dev_password@127.0.0.1:5432/eka"


def _det_uuid(kind: str, slug: str) -> UUID:
    return uuid5(NAMESPACE_URL, f"eka:{kind}:{slug}")


def _policy_match(expected_policy: str, answer_status: str | None) -> bool:
    if expected_policy in ("answer", "answer_current_version"):
        return answer_status == AnswerStatus.ANSWERED.value
    if expected_policy in ("abstain", "abstain_ambiguous"):
        return answer_status == AnswerStatus.INSUFFICIENT_EVIDENCE.value
    return False


async def _run_async(args: argparse.Namespace) -> int:
    settings = get_settings()
    ledger = BudgetLedger(
        ROOT / "runs" / "phase7_offline_analysis" / "budget_ledger.json",
        approved_budget_usd=1.40,
    )
    if args.llm == "deepseek":
        if not args.confirm_paid_budget:
            raise SystemExit("Refusing paid DeepSeek calls without --confirm-paid-budget.")
        if not settings.allow_external_llm:
            raise SystemExit("ALLOW_EXTERNAL_LLM=false blocks outbound DeepSeek calls (SEC30).")
        ledger.require_headroom(0.05)

    started_at = datetime.now(UTC).isoformat()
    code_provenance = _collect_code_provenance()
    test_lock = verify_test_benchmark_lock()

    convs = _jsonl(BENCH / "multi_turn" / "test" / "conversations.jsonl")
    if len(convs) != 15:
        raise ValueError(f"Expected 15 multi-turn test conversations, got {len(convs)}")
    principals_raw = json.loads((BENCH / "principals.json").read_text(encoding="utf-8"))

    repo = FileBackedChunkRepository.from_ingest_dir(manifest_path=MANIFEST, index_dir=INDEX_DIR)
    artifact_checks = _verify_frozen_artifacts(repo)

    schema_name = f"eka_p7_mt_{uuid4().hex[:10]}"
    collection_name = f"eka_p7_mt_{uuid4().hex[:10]}"
    db_url = _db_url()
    admin_engine = create_engine(db_url, pool_pre_ping=True)
    with admin_engine.begin() as conn:
        conn.execute(text(f'CREATE SCHEMA "{schema_name}"'))
    eval_engine = create_engine(db_url, pool_pre_ping=True)

    @event.listens_for(eval_engine, "connect")
    def _set_search_path(dbapi_conn: Any, _conn_record: Any) -> None:
        with dbapi_conn.cursor() as cur:
            cur.execute(f'SET search_path TO "{schema_name}"')
        dbapi_conn.commit()

    Base.metadata.create_all(eval_engine)
    sf = sessionmaker(bind=eval_engine, autoflush=False, expire_on_commit=False)

    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=collection_name,
            analyzer_params=GRID_ANALYZERS[LOCKED_ANALYZER],
            consistency_level="Strong",
        )
    )
    milvus.ensure_collection()
    milvus.load()

    try:
        # Seed isolated PG schema & Milvus collection from frozen 723-chunk snapshot
        admin_p = Principal(
            user_id="eval-admin",
            role="admin",
            group_slugs=("all", "hr", "engineering", "finance", "management"),
        )
        all_scope = repo.policy.build_retrieval_scope(admin_p, as_of=date(2026, 1, 1))
        ids = list(repo.chunk_ids_order)
        hydrated = repo.get_authorized_chunks(ids, admin_p, all_scope)
        ordered_chunks = [hydrated[c] for c in ids if c in hydrated]
        vectors = repo.embeddings[[i for i, c in enumerate(ids) if c in hydrated]]

        with sf() as s:
            group_map: dict[str, UUID] = {}
            for slug in ("all", "hr", "engineering", "finance", "management"):
                gid = _det_uuid("group", slug)
                s.add(Group(id=gid, slug=slug, name=f"Group {slug}", is_system=(slug == "all")))
                group_map[slug] = gid
            s.flush()

            user_map: dict[str, Principal] = {}
            for pname, pcfg in principals_raw.items():
                uid = _det_uuid("user", str(pcfg["user_id"]))
                s.add(
                    User(
                        id=uid,
                        email=f"{pname}@eka.local",
                        display_name=pname,
                        password_hash="disabled",  # noqa: S106
                        role=str(pcfg["role"]),
                        is_active=True,
                    )
                )
                s.flush()
                for slug in pcfg["group_slugs"]:
                    s.add(UserGroup(user_id=uid, group_id=group_map[str(slug)]))
                user_map[pname] = Principal(
                    user_id=str(uid),
                    role=str(pcfg["role"]),
                    group_slugs=tuple(pcfg["group_slugs"]),
                )

            seen_docs: set[UUID] = set()
            seen_vers: set[UUID] = set()
            admin_uid = UUID(user_map["admin_user"].user_id)
            for ch in ordered_chunks:
                if ch.document_id not in seen_docs:
                    seen_docs.add(ch.document_id)
                    s.add(
                        Document(
                            id=ch.document_id,
                            title=ch.title,
                            owner_id=admin_uid,
                            fixture_id=ch.fixture_id,
                            status="active",
                        )
                    )
                    s.flush()
                    for gslug in ch.group_slugs:
                        s.add(DocumentACL(document_id=ch.document_id, group_id=group_map[gslug]))
                if ch.version_id not in seen_vers:
                    seen_vers.add(ch.version_id)
                    s.add(
                        DocumentVersion(
                            id=ch.version_id,
                            document_id=ch.document_id,
                            version_number=ch.version_number,
                            storage_key=uuid4(),
                            filename=f"{ch.fixture_id}.bin",
                            mime="application/octet-stream",
                            size_bytes=1024,
                            sha256="0" * 64,
                            effective_from=ch.effective_from,
                            status="UPLOADED",
                            uploaded_by=admin_uid,
                        )
                    )
                    s.flush()
                    job_id = uuid4()
                    s.add(
                        IngestionJob(
                            id=job_id,
                            version_id=ch.version_id,
                            status="SUCCEEDED",
                            stage="done",
                            finished_at=datetime.now(UTC),
                        )
                    )
                    s.flush()
                    s.add(
                        IndexGeneration(
                            id=ch.generation_id,
                            version_id=ch.version_id,
                            job_id=job_id,
                            lease_token=uuid4(),
                            status="PUBLISHED",
                            embedding_revision=repo.embedding_revision,
                        )
                    )
                    s.flush()
                    s.execute(
                        text(
                            "UPDATE document_versions "
                            "SET status = 'READY', active_index_generation_id = :g "
                            "WHERE id = :v"
                        ),
                        {"g": ch.generation_id, "v": ch.version_id},
                    )
                    s.execute(
                        text("UPDATE documents SET active_version_id = :v WHERE id = :d"),
                        {"v": ch.version_id, "d": ch.document_id},
                    )
                s.add(
                    Chunk(
                        id=ch.chunk_id,
                        version_id=ch.version_id,
                        ordinal=ch.ordinal,
                        text=ch.text.replace("\x00", ""),
                        text_hash=ch.text_hash,
                        page=ch.locator.page,
                        section=(
                            ch.locator.section.replace("\x00", "") if ch.locator.section else None
                        ),
                        line_start=ch.locator.line_start,
                        line_end=ch.locator.line_end,
                        paragraph_start=ch.locator.paragraph_start,
                        paragraph_end=ch.locator.paragraph_end,
                        token_count=max(len(ch.text.split()), 1),
                    )
                )
            s.commit()

        milvus.insert_chunks(ordered_chunks, vectors)
        milvus.load()

        embedder = BgeM3EmbeddingProvider(model_name="BAAI/bge-m3", device="cpu", dtype="float32")
        reranker = BgeRerankerProvider(device="cpu")
        authz = AuthorizationService()
        chunk_repo = PgChunkRepository(sf)
        retriever = MilvusRetriever(
            store=milvus, repository=chunk_repo, embedder=embedder, reranker=reranker
        )

        if args.llm == "deepseek":
            tracker = CostTracker(max_cost_usd=float(args.max_cost_usd))
            llm_provider: Any = DeepSeekLLMProvider(
                api_key=settings.deepseek_api_key.get_secret_value(),
                base_url=settings.llm_base_url,
                model_name=settings.llm_model,
                allow_external_llm=settings.allow_external_llm,
                cost_tracker=tracker,
            )
        else:
            tracker = CostTracker(max_cost_usd=float(args.max_cost_usd))
            llm_provider = FakeLLMProvider()

        eval_settings = settings.model_copy(
            update={
                "dense_top_k": LOCKED_CONFIG["topk"],
                "sparse_top_k": LOCKED_CONFIG["topk"],
                "fusion_top_k": LOCKED_CONFIG["fusion"],
                "context_top_k": 5,
            }
        )
        chat_svc = ChatService(
            session_factory=sf,
            authz=authz,
            chunk_repo=chunk_repo,
            retriever=retriever,
            llm_provider=llm_provider,
            reranker=reranker,
            settings=eval_settings,
        )

        modes = tuple(args.modes.split(","))
        mt_rows: list[dict[str, Any]] = []
        rubric_rows: list[dict[str, Any]] = []
        mode_stats: dict[str, Any] = {}

        for mode in modes:
            planned_turns = 0
            completed_turns = 0
            failed_turns = 0
            followup_turns = 0
            followup_policy_ok = 0
            policy_ok = 0
            conv_success = 0
            failure_propagations = 0
            latencies: list[float] = []

            for c_idx, conv in enumerate(convs, start=1):
                p = user_map[str(conv["principal_fixture"])]
                with sf() as s:
                    db_conv = chat_svc.create_conversation(
                        s, p, title=f"{mode}-{conv['conversation_id']}"
                    )
                    s.commit()
                    conv_uuid = db_conv.id

                conv_ok = True
                prev_failed = False
                for t_idx, turn in enumerate(conv["turns"]):
                    planned_turns += 1
                    is_followup = t_idx > 0
                    if is_followup:
                        followup_turns += 1
                    t0 = time.perf_counter()
                    try:
                        res = await chat_svc.post_message(
                            p,
                            conversation_id=conv_uuid,
                            question=str(turn["question"]),
                            client_request_id=uuid4(),
                            retrieval_mode=mode,
                        )
                        lat_ms = (time.perf_counter() - t0) * 1000.0
                        latencies.append(lat_ms)
                        completed_turns += 1
                        ans_status = res.get("answer_status")
                        p_ok = _policy_match(str(turn["expected_policy"]), ans_status)
                        if p_ok:
                            policy_ok += 1
                            if is_followup:
                                followup_policy_ok += 1
                        else:
                            conv_ok = False
                        if prev_failed:
                            failure_propagations += 1
                        prev_failed = False

                        with sf() as s:
                            srcs = list(
                                s.scalars(
                                    select(MessageSource)
                                    .where(MessageSource.message_id == res["message_id"])
                                    .order_by(MessageSource.ordinal.asc())
                                ).all()
                            )
                            direct_ids = [str(sr.chunk_id) for sr in srcs if sr.is_direct_context]
                            inherited_ids = [
                                str(sr.chunk_id) for sr in srcs if not sr.is_direct_context
                            ]

                        row = {
                            "mode": mode,
                            "conversation_id": str(conv["conversation_id"]),
                            "slice_type": str(conv.get("slice_type", "")),
                            "turn_index": int(turn["turn_index"]),
                            "is_followup": is_followup,
                            "query_rewrite_enabled": False,
                            "question": str(turn["question"]),
                            "expected_policy": str(turn["expected_policy"]),
                            "gold_answer": turn.get("gold_answer"),
                            "status": "completed",
                            "answer_status": ans_status,
                            "policy_match": p_ok,
                            "answer": res["answer"],
                            "citations": res["citations"],
                            "direct_chunk_ids": direct_ids,
                            "inherited_chunk_ids": inherited_ids,
                            "latency_ms": round(lat_ms, 2),
                        }
                    except Exception as exc:
                        lat_ms = (time.perf_counter() - t0) * 1000.0
                        failed_turns += 1
                        conv_ok = False
                        prev_failed = True
                        row = {
                            "mode": mode,
                            "conversation_id": str(conv["conversation_id"]),
                            "slice_type": str(conv.get("slice_type", "")),
                            "turn_index": int(turn["turn_index"]),
                            "is_followup": is_followup,
                            "query_rewrite_enabled": False,
                            "question": str(turn["question"]),
                            "expected_policy": str(turn["expected_policy"]),
                            "gold_answer": turn.get("gold_answer"),
                            "status": "failed",
                            "answer_status": "error",
                            "policy_match": False,
                            "answer": "",
                            "citations": [],
                            "direct_chunk_ids": [],
                            "inherited_chunk_ids": [],
                            "latency_ms": round(lat_ms, 2),
                            "error": f"{type(exc).__name__}: {exc}",
                        }
                    mt_rows.append(row)
                    rubric_rows.append(row)
                if conv_ok:
                    conv_success += 1
                if c_idx % 5 == 0:
                    print(
                        f"[ChatService H0 {mode} {c_idx}/15] "
                        f"completed={completed_turns}/{planned_turns} "
                        f"policy_ok={policy_ok}",
                        flush=True,
                    )

            mode_stats[mode] = {
                "conversations": len(convs),
                "planned_turns": planned_turns,
                "completed_turns": completed_turns,
                "failed_turns": failed_turns,
                "followup_turns": followup_turns,
                "followup_policy_match_count": followup_policy_ok,
                "followup_policy_match_rate": round(followup_policy_ok / followup_turns, 4),
                "all_turn_policy_match_count": policy_ok,
                "all_turn_policy_match_rate": round(policy_ok / planned_turns, 4),
                "three_turn_policy_success": conv_success,
                "failure_propagations": failure_propagations,
                "latency_p50_ms": round(float(np.percentile(latencies, 50)), 1)
                if latencies
                else 0.0,
                "latency_p95_ms": round(float(np.percentile(latencies, 95)), 1)
                if latencies
                else 0.0,
            }

        run_dir = ROOT / "runs" / args.run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        with (run_dir / "multi_turn.jsonl").open("w", encoding="utf-8") as fh:
            for r in mt_rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")

        # Blinded multi-turn rubric (grouped by conversation+mode, shuffled)
        conv_groups = [(mode, str(conv["conversation_id"])) for mode in modes for conv in convs]
        perm = np.random.default_rng(42).permutation(len(conv_groups)).tolist()
        blind_key: list[dict[str, str]] = []
        with (run_dir / "blind_multi_turn_rubric.jsonl").open("w", encoding="utf-8") as fh:
            for b_idx, p_idx in enumerate(perm, start=1):
                m_i, cid_i = conv_groups[p_idx]
                b_id = f"BLIND-MT-{b_idx:03d}"
                turns_for_conv = [
                    r for r in rubric_rows if r["mode"] == m_i and r["conversation_id"] == cid_i
                ]
                fh.write(
                    json.dumps(
                        {
                            "blind_id": b_id,
                            "slice_type": turns_for_conv[0]["slice_type"],
                            "turns": [
                                {
                                    "turn_index": t["turn_index"],
                                    "question": t["question"],
                                    "gold_answer": t["gold_answer"],
                                    "expected_policy": t["expected_policy"],
                                    "model_answer": t["answer"],
                                    "answer_status": t["answer_status"],
                                    "citations": t["citations"],
                                    "direct_chunk_ids": t["direct_chunk_ids"],
                                    "inherited_chunk_ids": t["inherited_chunk_ids"],
                                    "reviewer": None,
                                    "reviewed_at": None,
                                    "answer_correctness": None,
                                    "faithfulness": None,
                                    "citation_support": None,
                                    "policy_adherence": None,
                                }
                                for t in turns_for_conv
                            ],
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
                blind_key.append({"blind_id": b_id, "conversation_id": cid_i, "mode": m_i})
        (run_dir / "blind_multi_turn_key.json").write_text(
            json.dumps(blind_key, ensure_ascii=False, indent=2), encoding="utf-8"
        )

        summary = {
            "run_id": args.run_id,
            "pipeline": "production_ChatService_H0",
            "llm_mode": args.llm,
            "llm_model": llm_provider.model_name,
            "query_rewrite_enabled": False,
            "started_at": started_at,
            "completed_at": datetime.now(UTC).isoformat(),
            "estimated_cost_usd": round(tracker.total_cost_usd, 6),
            "cost_note": "Estimated from token counts and list rates; not an invoice.",
            "modes": mode_stats,
            "code_provenance": code_provenance,
            "test_lock_checks": test_lock,
            "artifact_checks": artifact_checks,
        }
        (run_dir / "multi_turn_summary.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        if args.llm == "deepseek":
            ledger.record(
                run_id=args.run_id,
                scope="production ChatService H0 45x{R0,R3}",
                estimated_cost_usd=tracker.total_cost_usd,
                calls=sum(s["completed_turns"] + s["failed_turns"] for s in mode_stats.values()),
            )
        print(f"Saved production H0 multi-turn artifacts to {run_dir}")
        return 0
    finally:
        with contextlib.suppress(Exception):
            eval_engine.dispose()
        with contextlib.suppress(Exception):
            with admin_engine.begin() as conn:
                conn.execute(text(f'DROP SCHEMA IF EXISTS "{schema_name}" CASCADE'))
            admin_engine.dispose()
        with contextlib.suppress(Exception):
            milvus.client.drop_collection(collection_name)


def main() -> int:
    parser = argparse.ArgumentParser(description="Phase 7 production ChatService H0 multi-turn.")
    parser.add_argument("--run-id", default="phase7_v2_multi_turn_prod")
    parser.add_argument("--modes", default="R0,R3")
    parser.add_argument("--llm", choices=("fake", "deepseek"), default="fake")
    parser.add_argument("--max-cost-usd", type=float, default=1.0)
    parser.add_argument("--confirm-paid-budget", action="store_true")
    args = parser.parse_args()
    return asyncio.run(_run_async(args))


if __name__ == "__main__":
    raise SystemExit(main())
