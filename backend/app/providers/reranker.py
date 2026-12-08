"""BGE-Reranker-v2-m3 cross-encoder with query-preserving truncation and stable ties (P3.04)."""

from __future__ import annotations

import logging
import math
from typing import Protocol

from app.domain.rag import AuthoritativeChunk

logger = logging.getLogger("eka.providers.reranker")


class Reranker(Protocol):
    """Normative reranker interface (§8.1)."""

    model_name: str
    model_revision: str
    truncation_count: int

    def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]: ...


class FakeReranker:
    """Deterministic lexical-overlap reranker for offline tests/CI."""

    model_name = "fake-reranker"
    model_revision = "fake-v1"

    def __init__(self) -> None:
        self.truncation_count = 0
        self.call_count = 0

    def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]:
        self.call_count += 1
        q_tokens = set(query.lower().split())
        out: list[float] = []
        for ch in chunks:
            c_tokens = set(ch.text.lower().split())
            out.append(float(len(q_tokens & c_tokens)))
        return out


class BgeRerankerProvider:
    """Real BAAI/bge-reranker-v2-m3 via sentence-transformers CrossEncoder (raw logits)."""

    def __init__(
        self,
        *,
        model_name: str = "BAAI/bge-reranker-v2-m3",
        device: str = "cpu",
        max_length: int = 1024,
        batch_size: int = 8,
    ) -> None:
        import torch
        from sentence_transformers import CrossEncoder

        self.model_name = model_name
        self._max_length = max_length
        self._batch_size = batch_size
        self.truncation_count = 0
        self._model = CrossEncoder(
            model_name,
            device=device,
            max_length=max_length,
            activation_fn=torch.nn.Identity(),
        )
        self._tokenizer = self._model.tokenizer
        self.model_revision = self._resolve_revision()

    def _resolve_revision(self) -> str:
        try:
            from pathlib import Path

            from huggingface_hub import try_to_load_from_cache

            cached = try_to_load_from_cache(self.model_name, "config.json")
            if isinstance(cached, str) and "snapshots" in cached:
                parts = Path(cached).parts
                return parts[parts.index("snapshots") + 1]
        except Exception:
            return "local-unpinned-unknown"
        return "local-unpinned-unknown"

    def _truncate_passage(self, query_ids: list[int], passage: str) -> str:
        """Keep the full query; truncate only the passage to fit max_length (log truncations)."""
        budget = self._max_length - len(query_ids) - 4  # specials between/around the pair
        p_ids: list[int] = self._tokenizer.encode(passage, add_special_tokens=False)
        if budget <= 0:
            self.truncation_count += 1
            return ""
        if len(p_ids) <= budget:
            return passage
        self.truncation_count += 1
        decoded = self._tokenizer.decode(p_ids[:budget], skip_special_tokens=True)
        return decoded if isinstance(decoded, str) else " ".join(decoded)

    def score(self, query: str, chunks: list[AuthoritativeChunk]) -> list[float]:
        if not chunks:
            return []
        q_ids: list[int] = self._tokenizer.encode(query, add_special_tokens=False)
        pairs = [(query, self._truncate_passage(q_ids, ch.text)) for ch in chunks]
        raw = self._model.predict(
            pairs, batch_size=self._batch_size, show_progress_bar=False, convert_to_numpy=True
        )
        scores = [float(x) for x in raw]
        if len(scores) != len(chunks) or not all(math.isfinite(s) for s in scores):
            raise ValueError("Reranker returned non-finite or mismatched scores.")
        return scores
