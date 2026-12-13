"""Shared local model-inference sidecar (P4.02, ADR-0005, §8.1).

Single process holding BAAI/bge-m3 and BAAI/bge-reranker-v2-m3 with two priority lanes:
`interactive` (query embed, rerank) always dequeued ahead of `ingest` (document embed).
"""

from __future__ import annotations

import asyncio
import math
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Literal, TypeVar

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from app.core.config import Settings, get_settings
from app.domain.rag import AuthoritativeChunk
from app.providers.embedding import BgeM3EmbeddingProvider, EmbeddingProvider
from app.providers.reranker import BgeRerankerProvider, Reranker


class EmbedRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    texts: list[str] = Field(min_length=1, max_length=8)
    lane: Literal["interactive", "ingest"] = "interactive"


class EmbedResponse(BaseModel):
    vectors: list[list[float]]
    dimension: int
    model: str
    revision: str


class RerankRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    query: str = Field(min_length=1)
    texts: list[str] = Field(min_length=1, max_length=64)
    lane: Literal["interactive", "ingest"] = "interactive"


class RerankResponse(BaseModel):
    scores: list[float]
    model: str
    revision: str
    truncation_count: int


@dataclass
class _QueuedItem:
    lane: Literal["interactive", "ingest"]
    enqueued_at: float
    event: asyncio.Event = field(default_factory=asyncio.Event)
    cancelled: bool = False


T = TypeVar("T")


class PriorityInferenceScheduler:
    """Bounded two-lane scheduler: interactive always precedes ingest (§8.1)."""

    def __init__(
        self,
        *,
        max_concurrency: int = 1,
        max_queue_size: int = 16,
        max_wait_seconds: float = 30.0,
    ) -> None:
        self._max_concurrency = max_concurrency
        self._max_queue_size = max_queue_size
        self._max_wait_seconds = max_wait_seconds
        self._active = 0
        self._interactive: deque[_QueuedItem] = deque()
        self._ingest: deque[_QueuedItem] = deque()
        self._lock = asyncio.Lock()

    async def queue_depths(self) -> dict[str, int]:
        async with self._lock:
            return {"interactive": len(self._interactive), "ingest": len(self._ingest)}

    def _total_queued(self) -> int:
        return len(self._interactive) + len(self._ingest)

    async def acquire(self, lane: Literal["interactive", "ingest"]) -> None:
        item: _QueuedItem | None = None
        async with self._lock:
            if self._active < self._max_concurrency and self._total_queued() == 0:
                self._active += 1
                return
            if self._total_queued() >= self._max_queue_size:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="MODEL_SERVICE_BUSY",
                )
            item = _QueuedItem(lane=lane, enqueued_at=time.monotonic())
            if lane == "interactive":
                self._interactive.append(item)
            else:
                self._ingest.append(item)

        try:
            await asyncio.wait_for(item.event.wait(), timeout=self._max_wait_seconds)
        except TimeoutError as exc:
            async with self._lock:
                if item.event.is_set():
                    pass
                else:
                    item.cancelled = True
                    q = self._interactive if lane == "interactive" else self._ingest
                    if item in q:
                        q.remove(item)
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="MODEL_SERVICE_BUSY",
                    ) from exc
            # Race: event was set just as wait_for timed out; hand back the slot
            await self.release()
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="MODEL_SERVICE_BUSY",
            ) from exc
        except BaseException:
            # Cancelled while waiting; use shield so cleanup completes under CancelledError
            async def _cleanup() -> bool:
                async with self._lock:
                    if item.event.is_set():
                        return True
                    item.cancelled = True
                    q = self._interactive if lane == "interactive" else self._ingest
                    if item in q:
                        q.remove(item)
                    return False

            granted = await asyncio.shield(_cleanup())
            if granted:
                await asyncio.shield(self.release())
            raise

    async def release(self) -> None:
        async with self._lock:
            while self._interactive or self._ingest:
                nxt = self._interactive.popleft() if self._interactive else self._ingest.popleft()
                if not nxt.cancelled:
                    nxt.event.set()
                    return
            self._active = max(self._active - 1, 0)

    async def run(self, lane: Literal["interactive", "ingest"], fn: Callable[[], T]) -> T:
        """Acquire slot, run sync inference in threadpool, and retain slot until thread exits."""
        await self.acquire(lane)

        async def _exec_and_release() -> T:
            try:
                return await asyncio.to_thread(fn)
            finally:
                await self.release()

        task = asyncio.create_task(_exec_and_release())
        return await asyncio.shield(task)


class _LazyModels:
    def __init__(
        self,
        settings: Settings,
        embedder: EmbeddingProvider | None = None,
        reranker: Reranker | None = None,
    ) -> None:
        self._settings = settings
        self._embedder = embedder
        self._reranker = reranker

    def get_embedder(self) -> EmbeddingProvider:
        if self._embedder is None:
            self._embedder = BgeM3EmbeddingProvider(
                model_name=self._settings.embedding_model,
                device=self._settings.model_device,
                dtype=self._settings.model_dtype,
                batch_size=self._settings.model_batch_size,
            )
        return self._embedder

    def get_reranker(self) -> Reranker:
        if self._reranker is None:
            self._reranker = BgeRerankerProvider(
                model_name=self._settings.reranker_model,
                device=self._settings.model_device,
                max_length=self._settings.rerank_max_length,
                batch_size=self._settings.model_batch_size,
            )
        return self._reranker


def app_factory(
    *,
    settings: Settings | None = None,
    embedder: EmbeddingProvider | None = None,
    reranker: Reranker | None = None,
) -> FastAPI:
    cfg = settings or get_settings()
    from app.core.deploy_test import fake_deploy_models

    if fake_deploy_models(cfg):
        from app.providers.embedding import FakeEmbeddingProvider
        from app.providers.reranker import FakeReranker

        embedder = FakeEmbeddingProvider()
        reranker = FakeReranker()
    models = _LazyModels(cfg, embedder=embedder, reranker=reranker)
    scheduler = PriorityInferenceScheduler(
        max_concurrency=cfg.model_inference_concurrency,
        max_queue_size=cfg.model_service_max_queue_size,
        max_wait_seconds=float(cfg.model_service_max_queue_wait_seconds),
    )
    app = FastAPI(title="EKA Shared Model Service", docs_url=None, redoc_url=None)

    @app.middleware("http")
    async def enforce_body_limit(request: Request, call_next: Any) -> Any:
        content_len = request.headers.get("content-length")
        if content_len and int(content_len) > cfg.model_service_max_body_bytes:
            return JSONResponse(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                content={"error": {"code": "UPLOAD_TOO_LARGE", "message": "Request too large."}},
            )
        body = await request.body()
        if len(body) > cfg.model_service_max_body_bytes:
            return JSONResponse(
                status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                content={"error": {"code": "UPLOAD_TOO_LARGE", "message": "Request too large."}},
            )
        return await call_next(request)

    @app.get("/internal/metrics")
    async def private_metrics() -> Any:
        from fastapi.responses import Response

        from app.observability.metrics import metrics

        metrics.queue_depths(await scheduler.queue_depths())
        return Response(metrics.render(), media_type="text/plain; version=0.0.4")

    @app.get("/internal/health/live")
    async def health_live() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/internal/metadata")
    async def metadata() -> dict[str, Any]:
        emb_rev = getattr(models._embedder, "model_revision", "lazy")
        rer_rev = getattr(models._reranker, "model_revision", "lazy")
        return {
            "embedding_model": cfg.embedding_model,
            "embedding_revision": emb_rev,
            "reranker_model": cfg.reranker_model,
            "reranker_revision": rer_rev,
            "device": cfg.model_device,
            "dtype": cfg.model_dtype,
            "batch_size": cfg.model_batch_size,
            "dimension": 1024,
        }

    @app.post("/internal/v1/embed", response_model=EmbedResponse)
    async def embed(req: EmbedRequest) -> EmbedResponse:
        if len(req.texts) > cfg.model_batch_size:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=f"Batch exceeds MODEL_BATCH_SIZE={cfg.model_batch_size}",
            )

        def _do_embed() -> tuple[list[list[float]], str, str]:
            emb = models.get_embedder()
            vecs = emb.embed_documents(req.texts)
            return vecs, emb.model_name, emb.model_revision

        vectors, model_name, model_revision = await scheduler.run(req.lane, _do_embed)
        for vec in vectors:
            if len(vec) != 1024 or any(not math.isfinite(x) for x in vec):
                raise HTTPException(status_code=500, detail="Invalid embedding output")
        return EmbedResponse(
            vectors=vectors,
            dimension=1024,
            model=model_name,
            revision=model_revision,
        )

    @app.post("/internal/v1/rerank", response_model=RerankResponse)
    async def rerank(req: RerankRequest) -> RerankResponse:
        from datetime import date
        from uuid import uuid4

        from app.ingestion.models import Locator

        def _do_rerank() -> tuple[list[float], str, str, int]:
            rer = models.get_reranker()
            dummy_chunks = [
                AuthoritativeChunk(
                    chunk_id=uuid4(),
                    document_id=uuid4(),
                    version_id=uuid4(),
                    generation_id=uuid4(),
                    title="doc",
                    fixture_id="MS",
                    version_number=1,
                    ordinal=idx,
                    effective_from=date(2026, 1, 1),
                    language="vi",
                    text=t,
                    text_hash="0" * 64,
                    locator=Locator(page=1),
                    group_slugs=["all"],
                )
                for idx, t in enumerate(req.texts)
            ]
            scores = rer.score(req.query, dummy_chunks)
            return scores, rer.model_name, rer.model_revision, rer.truncation_count

        scores, model_name, model_revision, truncation_count = await scheduler.run(
            req.lane, _do_rerank
        )
        if len(scores) != len(req.texts) or any(not math.isfinite(s) for s in scores):
            raise HTTPException(status_code=500, detail="Invalid reranker output")
        return RerankResponse(
            scores=scores,
            model=model_name,
            revision=model_revision,
            truncation_count=truncation_count,
        )

    return app
