from __future__ import annotations

import asyncio
import math
from urllib.parse import urlsplit

import httpx
from ragas.embeddings.base import BaseRagasEmbedding

from evaluation.ragas_contract import digest

from .contracts import GlobalStopError, atomic_json


class SidecarEmbeddings(BaseRagasEmbedding):
    """Use existing model-service only. Never imports/loads/downloads model weights."""

    def __init__(self, base_url="http://127.0.0.1:8001", expected=None, transport=None):
        super().__init__()
        url = urlsplit(base_url)
        if (
            url.scheme != "http"
            or url.hostname not in {"127.0.0.1", "localhost", "::1"}
            or url.username
            or url.password
            or url.path not in {"", "/"}
            or url.query
            or url.fragment
        ):
            raise ValueError("Only the existing loopback model-service is allowed")
        self.base_url = base_url.rstrip("/")
        self.expected = expected
        self.transport = transport
        self._fingerprint = None

    def _metadata(self, client):
        response = client.get(self.base_url + "/internal/metadata")
        response.raise_for_status()
        data = response.json()
        if data["embedding_model"] != "BAAI/bge-m3" or data["dimension"] != 1024:
            raise GlobalStopError("Unexpected sidecar model/dimension")
        return data

    def _identity(self, metadata, revision):
        if not revision or revision in {"lazy", "unknown"}:
            raise GlobalStopError("Unpinned local model revision")
        fp = dict(
            model="BAAI/bge-m3",
            revision=revision,
            dimension=1024,
            device=metadata["device"],
            dtype=metadata["dtype"],
            normalized=True,
            base_url=self.base_url,
        )
        if self.expected is not None and fp != self.expected:
            raise GlobalStopError("Embedding fingerprint changed")
        if self._fingerprint is not None and fp != self._fingerprint:
            raise GlobalStopError("Embedding fingerprint changed within run")
        self._fingerprint = fp

    def fingerprint(self):
        if self._fingerprint is None:
            raise GlobalStopError("Real sidecar smoke has not established a fingerprint")
        return dict(self._fingerprint)

    def embed_text(self, text, **kwargs):
        return self.embed_texts([text])[0]

    def embed_texts(self, texts, **kwargs):
        if any(not isinstance(t, str) or not t.strip() for t in texts):
            raise ValueError("Nonempty embedding text required")
        vectors = []
        with httpx.Client(
            transport=self.transport,
            timeout=120,
            trust_env=False,
            follow_redirects=False,
        ) as client:
            metadata = self._metadata(client)
            for i in range(0, len(texts), 4):
                batch = texts[i : i + 4]
                response = client.post(
                    self.base_url + "/internal/v1/embed",
                    json=dict(texts=batch, lane="interactive"),
                )
                response.raise_for_status()
                data = response.json()
                if (
                    data["model"] != "BAAI/bge-m3"
                    or data["dimension"] != 1024
                    or len(data["vectors"]) != len(batch)
                ):
                    raise GlobalStopError("Sidecar vector identity/count mismatch")
                self._identity(metadata, data["revision"])
                for vector in data["vectors"]:
                    if len(vector) != 1024 or any(
                        type(v) not in (int, float) or not math.isfinite(v) for v in vector
                    ):
                        raise ValueError("Invalid BGE vector")
                    norm = math.sqrt(sum(v * v for v in vector))
                    if not 0.99 <= norm <= 1.01:
                        raise ValueError("BGE vector must be finite unit norm")
                    vectors.append(vector)
        return vectors

    async def aembed_text(self, text, **kwargs):
        return (await self.aembed_texts([text]))[0]

    async def aembed_texts(self, texts, **kwargs):
        return await asyncio.to_thread(self.embed_texts, texts)


def smoke(embedding: SidecarEmbeddings, output):
    texts = [
        "Theo chính sách, được nghỉ bao nhiêu ngày?",
        "How many leave days are allowed?",
        "Theo chinh sach, duoc nghi bao nhieu ngay?",
        "How many leave days are allowed?",
    ]
    vectors = embedding.embed_texts(texts)
    cosine = sum(a * b for a, b in zip(vectors[1], vectors[3], strict=True))
    if cosine < 0.999:
        raise GlobalStopError("Repeated text embedding smoke mismatch")
    report = dict(
        status="PASS",
        fingerprint=embedding.fingerprint(),
        texts_sha256=digest(texts),
        vectors_sha256=digest(vectors),
        vector_count=4,
        dimensions=1024,
        repeated_text_cosine=cosine,
        finite_unit_vectors=True,
        external_model_api_requests=0,
        new_weights_downloaded=False,
        model_loaded_in_evaluator=False,
        scope=(
            "Real existing local model-service BGE inference only; "
            "no retrieval/index mutation or semantic calibration claim"
        ),
    )
    atomic_json(output, report)
    return report
