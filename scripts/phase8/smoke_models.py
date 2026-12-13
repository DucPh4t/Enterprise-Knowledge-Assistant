"""Two synthetic local model calls, no retrieval benchmark or generation API."""

import hashlib
import json
import math
from datetime import date
from uuid import uuid4

import torch

from app.domain.rag import AuthoritativeChunk
from app.ingestion.models import Locator
from app.providers.embedding import BgeM3EmbeddingProvider
from app.providers.reranker import BgeRerankerProvider

assert torch.version.cuda is None, "CPU deployment must not require CUDA"
embedder = BgeM3EmbeddingProvider(device="cpu", dtype="float32", batch_size=1)
vector = embedder.embed_query("Offline deployment smoke: annual leave policy.")
assert len(vector) == 1024 and all(math.isfinite(x) for x in vector)
text = "A synthetic policy grants fifteen days of annual leave."
chunk = AuthoritativeChunk(
    chunk_id=uuid4(),
    document_id=uuid4(),
    version_id=uuid4(),
    generation_id=uuid4(),
    fixture_id="phase8-smoke",
    title="Synthetic smoke",
    version_number=1,
    effective_from=date(2026, 1, 1),
    language="en",
    group_slugs=["all"],
    ordinal=0,
    text=text,
    text_hash=hashlib.sha256(text.encode()).hexdigest(),
    locator=Locator(line_start=1, line_end=1),
)
reranker = BgeRerankerProvider(device="cpu", batch_size=1)
scores = reranker.score("How many leave days?", [chunk])
assert len(scores) == 1 and math.isfinite(scores[0])
print(
    json.dumps(
        {
            "status": "PASS",
            "scope": "model compatibility smoke, not benchmark",
            "embedding_dimension": len(vector),
            "embedding_revision": embedder.model_revision,
            "reranker_revision": reranker.model_revision,
            "cuda": torch.version.cuda,
            "network": "none",
            "weight_downloads": 0,
            "generation_api_calls": 0,
        }
    )
)
