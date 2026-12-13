"""Milvus index rebuild CLI from authoritative PostgreSQL READY chunks (§14, P4.05)."""

from __future__ import annotations

import argparse
from uuid import uuid4

import numpy as np
from sqlalchemy import select
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings
from app.db.models import Chunk, Document, DocumentACL, DocumentVersion, Group, IndexGeneration
from app.db.session import get_session_factory
from app.domain.rag import AuthoritativeChunk
from app.ingestion.models import Locator
from app.providers.model_client import HttpEmbeddingProvider
from app.retrieval.milvus_store import MilvusConfig, MilvusStore


def load_authoritative_chunks(sf: sessionmaker[Session]) -> list[AuthoritativeChunk]:
    """Read exact active PG identities and ACLs, never widen to the public all group."""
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

        acl_rows = session.execute(
            select(DocumentACL.document_id, Group.slug)
            .join(Group, Group.id == DocumentACL.group_id)
            .where(DocumentACL.document_id.in_({row[2].id for row in rows}))
        ).all()
        slugs: dict[object, list[str]] = {}
        for document_id, slug in acl_rows:
            slugs.setdefault(document_id, []).append(slug)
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
            locator=Locator(
                page=ch.page,
                section=ch.section,
                line_start=ch.line_start,
                line_end=ch.line_end,
                paragraph_start=ch.paragraph_start,
                paragraph_end=ch.paragraph_end,
            ),
            group_slugs=sorted(slugs.get(doc.id, [])),
        )
        for ch, ver, doc, gen in rows
    ]
    return auth_chunks


def main() -> int:
    parser = argparse.ArgumentParser(description="Rebuild Milvus collection from PG READY chunks.")
    parser.add_argument("--collection", default=None, help="Target replacement Milvus collection.")
    args = parser.parse_args()

    settings = get_settings()
    if not args.collection or args.collection == settings.milvus_collection:
        raise ValueError(
            "Use an explicit replacement collection; never rebuild over the active index"
        )
    target_collection = args.collection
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
    if milvus.count():
        raise ValueError("Replacement collection must be empty")

    auth_chunks = load_authoritative_chunks(sf)
    if auth_chunks:
        vecs = np.asarray(embedder.embed_documents([c.text for c in auth_chunks]), dtype=np.float32)
        with sf() as session:
            revisions = set(
                session.scalars(
                    select(DocumentVersion.embedding_revision).where(
                        DocumentVersion.id.in_({chunk.version_id for chunk in auth_chunks})
                    )
                ).all()
            )
        if revisions != {embedder.model_revision}:
            raise ValueError("Restored embedding revision differs; explicit migration required")
        milvus.insert_chunks(auth_chunks, vecs)
    milvus.load()
    milvus.verify_collection_chunks(auth_chunks)
    print(f"Rebuilt {len(auth_chunks)} chunks into {target_collection} (run={uuid4()}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
