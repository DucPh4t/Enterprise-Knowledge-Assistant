"""Opt-in A04-20 measurement: real HTTP models, complete ingestion, actual chat path.

Run explicitly with HF_HUB_OFFLINE=1, ALLOW_EXTERNAL_LLM=false and a dedicated
model-service. This is infrastructure measurement with disposable fixture data,
not a corpus/benchmark evaluation or retrieval configuration search.
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import os
import platform
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import UUID, uuid4

import httpx
import numpy as np
import pytest
from sqlalchemy import func, select

from app.db.models import Chunk, DocumentVersion, IndexGeneration, IngestionJob
from app.ingestion.chunker import HfTokenizerProvider
from app.providers.llm import FakeLLMProvider
from app.providers.model_client import HttpEmbeddingProvider, HttpRerankerProvider
from app.retrieval.hybrid import MilvusRetriever
from app.retrieval.pg_repository import PgChunkRepository
from app.services.authz import AuthorizationService
from app.services.chat import ChatService
from app.workers.worker import IngestionWorker, claim_next_job
from tests.integration.test_phase4_pg_milvus import _upload_md
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = pytest.mark.real_models


def _fixture_document(sections: int, *, prefix: str) -> str:
    paragraph = (
        "Employees submit a documented request through the internal support portal. "
        "The department manager checks the business purpose, dates and remaining budget. "
        "Approved requests receive a tracking number and an audit record. "
        "The operations team processes the request within three working days. "
        "Urgent requests require a written reason and manager approval before execution. "
        "Employees keep receipts and attach supporting evidence to the same record."
    )
    return "\n\n".join(f"# {prefix} procedure {i}\n\n{paragraph}" for i in range(sections))


def _metrics(samples: list[float]) -> dict[str, float | int]:
    return {
        "n": len(samples),
        "p50_ms": float(np.percentile(samples, 50)),
        "p95_ms": float(np.percentile(samples, 95)),
        "max_ms": max(samples),
    }


def test_chat_retrieval_latency_during_complete_real_model_ingestion(
    phase4_env: dict[str, Any],
) -> None:
    assert os.environ.get("ALLOW_EXTERNAL_LLM", "").lower() == "false"
    assert os.environ.get("HF_HUB_OFFLINE") == "1"
    env = phase4_env
    sf, ids, settings = env["sf"], env["ids"], env["settings"]
    base_url = os.environ.get("EKA_ACCEPTANCE_MODEL_URL", "http://127.0.0.1:18041")
    model_pid = int(os.environ["EKA_ACCEPTANCE_MODEL_PID"])
    repo_root = Path(__file__).resolve().parents[3]
    output = Path(
        os.environ.get(
            "EKA_PHASE4_LATENCY_OUTPUT",
            str(repo_root / ".local/phase4-acceptance/model-latency.json"),
        )
    )
    settings = settings.model_copy(
        update={
            "min_chunk_tokens": 50,
            "model_service_url": base_url,
            "dense_top_k": 30,
            "sparse_top_k": 30,
            "fusion_top_k": 20,
            "context_top_k": 5,
            "rrf_k": 60,
        }
    )
    authz, repository = AuthorizationService(), PgChunkRepository(sf)
    embedder = HttpEmbeddingProvider(base_url=base_url)
    reranker = HttpRerankerProvider(base_url=base_url)
    preflight_metadata = httpx.get(f"{base_url}/internal/metadata", timeout=5).json()
    embedder.model_revision = preflight_metadata["embedding_revision"]
    tokenizer = HfTokenizerProvider(settings.embedding_model)
    started = datetime.now(UTC).isoformat()
    ingestion_embedding_started = threading.Event()
    embedding_window: dict[str, float] = {}

    class IngestionEmbedder(HttpEmbeddingProvider):
        def embed_documents(self, texts: list[str]) -> list[list[float]]:
            embedding_window["started_monotonic"] = time.monotonic()
            embedding_window["chunks"] = len(texts)
            ingestion_embedding_started.set()
            result = super().embed_documents(texts)
            embedding_window["finished_monotonic"] = time.monotonic()
            return result

    worker = IngestionWorker(
        session_factory=sf,
        storage=env["storage"],
        milvus=env["milvus"],
        embedder=embedder,
        tokenizer=tokenizer,
        settings=settings,
    )
    seed_text = _fixture_document(24, prefix="Interactive")
    seed = _upload_md(env["client"], ids["admin"], "Interactive fixture", [ids["g_all"]], seed_text)
    assert worker.run_once()
    with sf() as session:
        principal, _ = authz.resolve_principal(session, ids["emp_hr"])
        assert session.get(DocumentVersion, UUID(seed["version_id"])).status == "READY"
    retriever = MilvusRetriever(
        store=env["milvus"],
        repository=repository,
        embedder=embedder,
        reranker=reranker,
    )
    current_sample: dict[str, Any] = {}

    class TimingLLM(FakeLLMProvider):
        async def generate(self, messages: Any, config: Any) -> Any:
            # The pre-LLM checkpoint has completed: no external generation latency.
            current_sample["retrieval_finished_monotonic"] = time.monotonic()
            return await super().generate(messages, config)

    llm = TimingLLM()
    chat = ChatService(
        session_factory=sf,
        authz=authz,
        chunk_repo=repository,
        retriever=retriever,
        llm_provider=llm,
        reranker=reranker,
        settings=settings,
    )

    async def query(index: int, *, warmup: bool) -> dict[str, Any]:
        # Independent conversations avoid changing H0 history length across samples.
        with sf() as session:
            conv = chat.create_conversation(session, principal, f"Latency sample {index}")
            session.commit()
            conv_id = conv.id
        current_sample.clear()
        t0 = time.monotonic()
        response = await chat.post_message(
            principal,
            conversation_id=conv_id,
            question=f"What steps and approvals apply to an internal support request {index}?",
            client_request_id=uuid4(),
            retrieval_mode="R3",
        )
        t1 = time.monotonic()
        assert response["storage_status"] == "completed" and response["citations"]
        end = current_sample["retrieval_finished_monotonic"]
        return {
            "index": index,
            "warmup": warmup,
            "started_monotonic": t0,
            "retrieval_finished_monotonic": end,
            "completed_monotonic": t1,
            "retrieval_ms": (end - t0) * 1000,
            "whole_turn_fake_llm_ms": (t1 - t0) * 1000,
        }

    async def measure() -> tuple[list[dict[str, Any]], dict[str, Any]]:
        warmups = [await query(i, warmup=True) for i in range(5)]
        ingest_text = _fixture_document(1024, prefix="Background")
        upload = _upload_md(
            env["client"], ids["admin"], "Complete ingestion fixture", [ids["g_all"]], ingest_text
        )
        job_id, version_id = UUID(upload["job_id"]), UUID(upload["version_id"])
        background_embedder = IngestionEmbedder(base_url=base_url)
        background_embedder.model_revision = embedder.model_revision
        background_worker = IngestionWorker(
            session_factory=sf,
            storage=env["storage"],
            milvus=env["milvus"],
            embedder=background_embedder,
            tokenizer=tokenizer,
            settings=settings,
        )
        claimed = claim_next_job(sf, embedding_revision=embedder.model_revision)
        assert claimed is not None and claimed.job_id == job_id
        samples = []
        with ThreadPoolExecutor(max_workers=1) as pool:
            future = pool.submit(background_worker.process_job, claimed)
            assert await asyncio.to_thread(ingestion_embedding_started.wait, 30)
            for i in range(30):
                with sf() as session:
                    before = session.get(IngestionJob, job_id).status
                assert before == "RUNNING" and not future.done(), "Ingestion ended before sample"
                sample = await query(i + 100, warmup=False)
                with sf() as session:
                    after = session.get(IngestionJob, job_id).status
                assert after == "RUNNING" and not future.done(), (
                    "Sample did not fully overlap ingestion"
                )
                sample.update(job_before=before, job_after=after, model_rss_mb=_rss_mb(model_pid))
                samples.append(sample)
                print(
                    f"sample {i + 1}/30: {sample['retrieval_ms']:.1f}ms, ingestion RUNNING",
                    flush=True,
                )
            assert await asyncio.to_thread(future.result, 900), "Complete ingestion failed"
        with sf() as session:
            job, version = (
                session.get(IngestionJob, job_id),
                session.get(DocumentVersion, version_id),
            )
            generation = session.get(IndexGeneration, version.active_index_generation_id)
            n_chunks = session.scalar(
                select(func.count()).select_from(Chunk).where(Chunk.version_id == version_id)
            )
            assert job.status == "SUCCEEDED" and version.status == "READY"
            assert generation.status == "PUBLISHED" and n_chunks == 1024
            assert env["milvus"].count() == n_chunks + 24
        return samples, {
            "warmups": warmups,
            "job_id": str(job_id),
            "version_id": str(version_id),
            "generation_id": str(generation.id),
            "job_final": job.status,
            "version_final": version.status,
            "generation_final": generation.status,
            "chunks": n_chunks,
            "file_sha256": hashlib.sha256(ingest_text.encode()).hexdigest(),
            "file_bytes": len(ingest_text.encode()),
            "embedding_window": embedding_window,
        }

    samples, ingestion = asyncio.run(measure())
    metadata = httpx.get(f"{base_url}/internal/metadata", timeout=5).json()
    assert metadata["embedding_revision"] not in ("lazy", "local-unpinned-unknown")
    assert metadata["reranker_revision"] not in ("lazy", "local-unpinned-unknown")
    result = {
        "gate": "A04-20",
        "started_at": started,
        "finished_at": datetime.now(UTC).isoformat(),
        "code_commit": _git(repo_root, "rev-parse", "HEAD"),
        "git_dirty": bool(_git(repo_root, "status", "--porcelain")),
        "code_file_sha256": {
            str(p.relative_to(repo_root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted((repo_root / "backend/app").rglob("*.py"))
        },
        "harness_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "model_service": metadata,
        "model_pid": model_pid,
        "model_rss_mb": _rss_mb(model_pid),
        "protocol": {
            "warmups": 5,
            "samples": 30,
            "concurrent_chat_requests": 1,
            "cache": "no result cache",
            "mode": "R3",
            "dense_top_k": 30,
            "sparse_top_k": 30,
            "fusion_top_k": 20,
            "rrf_k": 60,
            "context_top_k": 5,
            "scope": "disposable fixture documents only",
            "external_llm": False,
            "timing": (
                "post_message admission through pre-LLM checkpoint; "
                "excludes conversation creation and LLM"
            ),
            "reranking": (
                "existing chat path includes retriever reranking plus chat context reranking"
            ),
            "quantile": "numpy.percentile linear",
            "cpu_threads": 2,
        },
        "ingestion": ingestion,
        "samples": samples,
        "retrieval_latency": _metrics([s["retrieval_ms"] for s in samples]),
        "fake_llm_whole_turn_latency": _metrics([s["whole_turn_fake_llm_ms"] for s in samples]),
        "provider_calls": vars(retriever.counters),
        "external_llm_calls": 0,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result["retrieval_latency"]), flush=True)


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()  # noqa: S603,S607


def _rss_mb(pid: int) -> float:
    # A specific dedicated sidecar PID; no process command lines or environment.
    rss = subprocess.check_output(["ps", "-o", "rss=", "-p", str(pid)], text=True)  # noqa: S603,S607
    return int(rss.strip()) / 1024
