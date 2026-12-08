"""Embedding provider protocol, deterministic CI fake, and real BAAI/bge-m3 provider."""

from __future__ import annotations

import hashlib
import logging
import math
from pathlib import Path
from typing import Protocol

import numpy as np

logger = logging.getLogger("eka.providers.embedding")

EMBEDDING_DIMENSION = 1024


class EmbeddingProvider(Protocol):
    """Normative embedding interface (§8.1)."""

    model_name: str
    model_revision: str
    dimension: int

    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...

    def embed_query(self, text: str) -> list[float]: ...


def validate_normalized_vectors(
    vectors: list[list[float]],
    *,
    expected_count: int,
    expected_dim: int = EMBEDDING_DIMENSION,
    norm_tolerance: float = 1e-2,
) -> list[list[float]]:
    """Verify exact count, dimension, finiteness, and unit L2 norm."""
    if len(vectors) != expected_count:
        raise ValueError(f"Expected {expected_count} embeddings, got {len(vectors)}.")
    for idx, vec in enumerate(vectors):
        if len(vec) != expected_dim:
            raise ValueError(f"Vector {idx} has dimension {len(vec)}, expected {expected_dim}.")
        sq_sum = 0.0
        for val in vec:
            if not math.isfinite(val):
                raise ValueError(f"Vector {idx} contains non-finite value.")
            sq_sum += val * val
        norm = math.sqrt(sq_sum)
        if abs(norm - 1.0) > norm_tolerance:
            raise ValueError(f"Vector {idx} is not unit-normalized (norm={norm:.6f}).")
    return vectors


class FakeEmbeddingProvider:
    """Deterministic model-free embedding provider strictly for unit tests & offline CI."""

    def __init__(self, dimension: int = EMBEDDING_DIMENSION) -> None:
        self.model_name = "fake-deterministic-embedding"
        self.model_revision = "fake-v1"
        self.dimension = dimension

    def _embed_one(self, text: str) -> list[float]:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        seed = int.from_bytes(digest[:8], "big")
        rng = np.random.default_rng(seed)
        arr = rng.standard_normal(self.dimension, dtype=np.float32)
        norm = float(np.linalg.norm(arr))
        if norm == 0.0:
            arr[0] = 1.0
            norm = 1.0
        normalized = arr / norm
        return [float(x) for x in normalized.tolist()]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        vectors = [self._embed_one(t) for t in texts]
        return validate_normalized_vectors(
            vectors, expected_count=len(texts), expected_dim=self.dimension
        )

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]


class BgeM3EmbeddingProvider:
    """Real local BAAI/bge-m3 dense embedding provider (requires `models` dependency group)."""

    def __init__(
        self,
        *,
        model_name: str = "BAAI/bge-m3",
        device: str = "cpu",
        dtype: str = "float32",
        batch_size: int = 8,
    ) -> None:
        import torch
        from sentence_transformers import SentenceTransformer

        if device == "cpu" and dtype == "float16":
            raise ValueError("MODEL_DTYPE 'float16' is forbidden on CPU.")

        dtype_map = {
            "float32": torch.float32,
            "float16": torch.float16,
            "bfloat16": torch.bfloat16,
        }
        if dtype not in dtype_map:
            raise ValueError(f"Unsupported MODEL_DTYPE: {dtype}")

        self.model_name = model_name
        self.dimension = EMBEDDING_DIMENSION
        self._batch_size = max(batch_size, 1)
        self._device = device
        self._dtype = dtype

        logger.info(
            "loading_embedding_model",
            extra={"model": model_name, "device": device, "dtype": dtype},
        )
        self._model = SentenceTransformer(
            model_name,
            device=device,
            model_kwargs={"torch_dtype": dtype_map[dtype]},
        )
        self.model_revision = self._resolve_revision()

    def _resolve_revision(self) -> str:
        try:
            first_module = self._model[0]
            auto_model = getattr(first_module, "auto_model", None)
            cfg = getattr(auto_model, "config", None)
            commit = getattr(cfg, "_commit_hash", None)
            if isinstance(commit, str) and commit:
                return commit
            name_or_path = getattr(cfg, "_name_or_path", None) or getattr(
                auto_model, "name_or_path", None
            )
            if isinstance(name_or_path, str) and "snapshots" in name_or_path:
                parts = Path(name_or_path).parts
                idx = parts.index("snapshots")
                if idx + 1 < len(parts):
                    return parts[idx + 1]
            from huggingface_hub import try_to_load_from_cache

            cached_cfg = try_to_load_from_cache(self.model_name, "config.json")
            if isinstance(cached_cfg, str) and "snapshots" in cached_cfg:
                parts = Path(cached_cfg).parts
                idx = parts.index("snapshots")
                if idx + 1 < len(parts):
                    return parts[idx + 1]
        except Exception:
            return "local-unpinned-unknown"
        return "local-unpinned-unknown"

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        all_vectors: list[list[float]] = []
        for start in range(0, len(texts), self._batch_size):
            batch = texts[start : start + self._batch_size]
            raw = self._model.encode(
                batch,
                batch_size=self._batch_size,
                normalize_embeddings=True,
                convert_to_numpy=True,
                show_progress_bar=False,
            )
            arr = np.asarray(raw, dtype=np.float32)
            all_vectors.extend([[float(v) for v in row] for row in arr.tolist()])
        return validate_normalized_vectors(
            all_vectors,
            expected_count=len(texts),
            expected_dim=self.dimension,
        )

    def embed_query(self, text: str) -> list[float]:
        return self.embed_documents([text])[0]
