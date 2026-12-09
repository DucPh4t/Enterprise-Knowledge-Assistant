"""Milvus index rebuild CLI from authoritative PostgreSQL READY chunks (§14, P4.05)."""

from __future__ import annotations

import argparse
from uuid import uuid4

import numpy as np
from sqlalchemy import select

from app.core.config import get_settings
from app.db.models import Chunk, Document, DocumentVersion, IndexGeneration
from app.db.session import get_session_factory
from app.domain.rag import AuthoritativeChunk
from app.ingestion.models import Locator
from app.providers.model_client import HttpEmbeddingProvider
from app.retrieval.milvus_store import MilvusConfig, MilvusStore


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild Milvus collection from PG READY chunks.")
    parser.add_argument("--collection", default=None, help="Target replacement Milvus collection.")
    args = parser.parse_args()

    settings = get_settings()
    target_collection = args.collection or settings.milvus_collection
    sf = get_session_factory()
    embedder = HttpEmbeddingProvider(
        base_url=settings.model_service_url,
        timeout_seconds=float(settings.model_service_timeout_seconds),
        batch_size=settings.model_batch_size,
    )
    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=target_collection,
            consistency_level=settings.milvus_consistency_level,
        )
    )
    milvus.ensure_collection()

    with sf() as session:
        rows = session.execute(
            select(Chunk, DocumentVersion, Document, IndexGeneration)
            .join(DocumentVersion, Chunk.version_id == DocumentVersion.id)
            .join(Document, Document.active_version_id == DocumentVersion.id)
            .join(IndexGeneration, IndexGeneration.id == DocumentVersion.active_index_generation_id)
            .where(
                Document.status == "active",
                DocumentVersion.status == "READY",
                IndexGeneration.status == "PUBLISHED",
            )
            .order_by(DocumentVersion.id.asc(), Chunk.ordinal.asc())
        ).all()

    auth_chunks = [
        AuthoritativeChunk(
            chunk_id=ch.id,
            document_id=doc.id,
            version_id=ver.id,
            generation_id=gen.id,
            title=doc.title,
            fixture_id=doc.fixture_id or str(doc.id),
            version_number=ver.version_number,
            ordinal=ch.ordinal,
            effective_from=ver.effective_from,
            language="vi",
            text=ch.text,
            text_hash=ch.text_hash,
            locator=Locator(page=ch.page, section=ch.section),
            group_slugs=["all"],
        )
        for ch, ver, doc, gen in rows
    ]
    if auth_chunks:
        vecs = np.asarray(embedder.embed_documents([c.text for c in auth_chunks]), dtype=np.float32)
        milvus.insert_chunks(auth_chunks, vecs)
    milvus.load()
    print(f"Rebuilt {len(auth_chunks)} chunks into {target_collection} (run={uuid4()}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
