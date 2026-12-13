"""Idempotent seed CLI: system 'all' group, dev fixture principals, and frozen corpus (§14)."""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path
from uuid import NAMESPACE_URL, UUID, uuid5

from sqlalchemy import select

from app.core.config import REPO_ROOT, get_settings
from app.db.models import Group, User, UserGroup
from app.db.session import get_session_factory
from app.domain.rag import Principal
from app.ingestion.chunker import HfTokenizerProvider, WhitespaceTokenizer
from app.providers.embedding import FakeEmbeddingProvider
from app.providers.model_client import HttpEmbeddingProvider
from app.retrieval.milvus_store import MilvusConfig, MilvusStore
from app.services.authz import AuthorizationService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider
from app.workers.worker import IngestionWorker, claim_next_job


def _det_uuid(kind: str, slug: str) -> UUID:
    return uuid5(NAMESPACE_URL, f"eka:{kind}:{slug}")


def _principal_uuid(raw_id: str) -> UUID:
    try:
        return UUID(raw_id)
    except ValueError:
        return _det_uuid("user", raw_id)


def seed_groups_and_users(session_factory: object) -> dict[str, UUID]:
    """Idempotently ensure system 'all' group, ACL groups, and dev fixture principals."""
    from sqlalchemy.orm import sessionmaker

    assert isinstance(session_factory, sessionmaker)
    principals_path = REPO_ROOT / "data" / "benchmark" / "principals.json"
    principals_data = json.loads(principals_path.read_text(encoding="utf-8"))

    group_slugs = ("all", "hr", "engineering", "finance", "management")
    group_ids: dict[str, UUID] = {}
    with session_factory() as session:
        for slug in group_slugs:
            existing = session.scalar(select(Group).where(Group.slug == slug))
            if existing is not None:
                group_ids[slug] = existing.id
            else:
                gid = _det_uuid("group", slug)
                session.add(
                    Group(
                        id=gid,
                        slug=slug,
                        name=f"Group {slug}",
                        is_system=(slug == "all"),
                    )
                )
                group_ids[slug] = gid
        session.flush()

        for key, p in principals_data.items():
            uid = _principal_uuid(p["user_id"])
            email = f"{key}@eka.local".lower()
            existing_u = session.get(User, uid)
            if existing_u is None:
                session.add(
                    User(
                        id=uid,
                        email=email,
                        display_name=key,
                        password_hash="seed-disabled-login",  # noqa: S106
                        role=p["role"],
                        is_active=True,
                        auth_version=1,
                    )
                )
                session.flush()
            for slug in p["group_slugs"]:
                gid = group_ids[slug]
                if session.get(UserGroup, (uid, gid)) is None:
                    session.add(UserGroup(user_id=uid, group_id=gid))
        session.commit()
    return group_ids


def main(
    *, use_fake_embedder: bool = False, max_docs: int | None = None, require_manifest: bool = False
) -> int:
    manifest_path = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
    if require_manifest and not manifest_path.is_file():
        print("Frozen rendered manifest required; no database mutation performed.")
        return 2
    settings = get_settings()
    sf = get_session_factory()
    group_ids = seed_groups_and_users(sf)
    principals_data = json.loads(
        (REPO_ROOT / "data" / "benchmark" / "principals.json").read_text(encoding="utf-8")
    )
    admin_entry = principals_data.get("admin") or principals_data["admin_user"]
    admin_uid = _principal_uuid(admin_entry["user_id"])
    admin_principal = Principal(
        user_id=str(admin_uid),
        role="admin",
        group_slugs=("all", "hr", "engineering", "finance", "management"),
    )

    manifest_path = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
    if not manifest_path.is_file():
        print(f"Manifest not found at {manifest_path}; seeded users/groups only.")
        return 0

    raw_lines = manifest_path.read_text(encoding="utf-8").splitlines()
    rows = [json.loads(x) for x in raw_lines if x.strip()]
    rows.sort(key=lambda r: (r["effective_from"], r["fixture_id"], int(r["version"])))
    if max_docs is not None:
        rows = rows[:max_docs]

    storage = LocalPrivateStorageProvider(settings.resolved_storage_root)
    authz = AuthorizationService()
    doc_svc = DocumentService(authz=authz, storage=storage)
    milvus = MilvusStore(
        MilvusConfig(
            uri=settings.milvus_uri,
            collection=settings.milvus_collection,
            consistency_level=settings.milvus_consistency_level,
        )
    )
    embedder = (
        FakeEmbeddingProvider()
        if use_fake_embedder
        else HttpEmbeddingProvider(
            base_url=settings.model_service_url,
            timeout_seconds=float(settings.model_service_timeout_seconds),
            batch_size=settings.model_batch_size,
        )
    )
    tokenizer = (
        WhitespaceTokenizer()
        if use_fake_embedder
        else HfTokenizerProvider(settings.embedding_model)
    )
    worker = IngestionWorker(
        session_factory=sf,
        storage=storage,
        milvus=milvus,
        embedder=embedder,
        tokenizer=tokenizer,
        settings=settings,
    )

    from app.db.models import Document, DocumentVersion

    seeded_versions = 0
    for r in rows:
        doc_id = UUID(r["document_id"])
        ver_id = UUID(r["version_id"])
        src_file = REPO_ROOT / "data" / "synthetic" / "generated" / r["path"]
        raw = src_file.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        with sf() as session:
            if session.get(DocumentVersion, ver_id) is not None:
                continue
            key = doc_svc.create_upload_lease(session, admin_uid)
            storage.write_temp_bytes(key, raw, max_bytes=settings.max_upload_bytes)
            eff = date.fromisoformat(r["effective_from"])
            if session.get(Document, doc_id) is None:
                doc_svc.finalize_new_document(
                    session,
                    principal=admin_principal,
                    storage_key=key,
                    filename=Path(r["path"]).name,
                    mime="application/octet-stream",
                    size_bytes=len(raw),
                    sha256=sha,
                    title=r["title"],
                    group_ids=[group_ids[s] for s in r["group_slugs"]],
                    effective_from=eff,
                    fixture_id=r["fixture_id"],
                    deterministic_doc_id=doc_id,
                    deterministic_version_id=ver_id,
                )
            else:
                doc_svc.finalize_new_version(
                    session,
                    principal=admin_principal,
                    document_id=doc_id,
                    storage_key=key,
                    filename=Path(r["path"]).name,
                    mime="application/octet-stream",
                    size_bytes=len(raw),
                    sha256=sha,
                    effective_from=eff,
                    deterministic_version_id=ver_id,
                )
            session.commit()
        claimed = claim_next_job(sf, embedding_revision=embedder.model_revision)
        if claimed is not None:
            worker.process_job(claimed)
            seeded_versions += 1
    print(f"Seeded {seeded_versions} new document versions.")
    return 0


if __name__ == "__main__":
    import argparse

    from app.core.deploy_test import fake_deploy_models

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-manifest", action="store_true")
    args = parser.parse_args()
    raise SystemExit(
        main(
            require_manifest=args.require_manifest,
            use_fake_embedder=fake_deploy_models(get_settings()),
        )
    )
