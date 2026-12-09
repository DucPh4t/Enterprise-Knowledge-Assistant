"""HTTP clients for the shared local model-service sidecar (§8.1, P4.02)."""

from __future__ import annotations

import math
from typing import Literal

import httpx

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.domain.rag import AuthoritativeChunk


class HttpEmbeddingProvider:
    """EmbeddingProvider adapter calling shared loopback model-service."""

    def __init__(
        self,
        *,
        base_url: str = "http://127.0.0.1:8001",
        timeout_seconds: float = 60.0,
        batch_size: int = 8,
        expected_dimension: int = 1024,
        model_name: str = "BAAI/bge-m3",
        model_revision: str = "unknown",
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout_seconds
        self._batch_size = batch_size
        self.dimension = expected_dimension
        self.model_name = model_name
        self.model_revision = model_revision

    def _call_embed(
        self, texts: list[str], lane: Literal["interactive", "ingest"]
    ) -> list[list[float]]:
        out: list[list[float]] = []
        try:
            with httpx.Client(timeout=self._timeout) as client:
                for start in range(0, len(texts), self._batch_size):
                    batch = texts[start : start + self._batch_size]
                    resp = client.post(
                        f"{self._base_url}/internal/v1/embed",
                        json={"texts": batch, "lane": lane},
                    )
                    if resp.status_code == 503:
                        raise ServiceUnavailableError(
                            "Dịch vụ model đang bận.",
                            code=DomainErrorCode.MODEL_SERVICE_BUSY,
                        )
                    resp.raise_for_status()
                    data = resp.json()
                    self.model_name = str(data.get("model", self.model_name))
                    self.model_revision = str(data.get("revision", self.model_revision))
                    vecs = data["vectors"]
                    if len(vecs) != len(batch):
                        raise ServiceUnavailableError(
                            "Số lượng vector không khớp.",
                            code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
                        )
                    for vec in vecs:
                        if len(vec) != self.dimension or any(not math.isfinite(x) for x in vec):
                            raise ServiceUnavailableError(
                                "Vector embedding không hợp lệ.",
                                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
                            )
                    out.extend(vecs)
        except ServiceUnavailableError:
            raise
        except Exception as exc:
            raise ServiceUnavailableError(
                "Không thể kết nối dịch vụ embedding.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc
        return out

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        return self._call_embed(texts, lane="ingest")

    def embed_query(self, text: str) -> list[float]:
        return self._call_embed([text], lane="interactive")[0]


class HttpRerankerProvider:
    """Reranker adapter calling shared loopback model-service on interactive lane."""

    def __init__(
        self,
        *,
        base_url: str = "http://127.0.0.1:8001",
        timeout_seconds: float = 60.0,
        model_name: str = "BAAI/bge-reranker-v2-m3",
        model_revision: str = "unknown",
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout_seconds
        self.model_name = model_name
        self.model_revision = model_revision
        self.truncation_count = 0

    def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]:
        if not chunks:
            return []
        try:
            with httpx.Client(timeout=self._timeout) as client:
                resp = client.post(
                    f"{self._base_url}/internal/v1/rerank",
                    json={
                        "query": query,
                        "texts": [c.text for c in chunks],
                        "lane": "interactive",
                    },
                )
                if resp.status_code == 503:
                    raise ServiceUnavailableError(
                        "Dịch vụ model đang bận.",
                        code=DomainErrorCode.MODEL_SERVICE_BUSY,
                    )
                resp.raise_for_status()
                data = resp.json()
                self.model_name = str(data.get("model", self.model_name))
                self.model_revision = str(data.get("revision", self.model_revision))
                self.truncation_count = int(data.get("truncation_count", self.truncation_count))
                scores = [float(s) for s in data["scores"]]
                if len(scores) != len(chunks) or any(not math.isfinite(s) for s in scores):
                    raise ServiceUnavailableError(
                        "Điểm reranker không hợp lệ.",
                        code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
                    )
                return scores
        except ServiceUnavailableError:
            raise
        except Exception as exc:
            raise ServiceUnavailableError(
                "Không thể kết nối dịch vụ reranker.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc
