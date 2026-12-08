"""Phase 1-3 file-backed ChunkRepository and ManifestAccessPolicy adapters (§8.1)."""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path
from typing import Protocol
from uuid import UUID, uuid5

import numpy as np

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.domain.rag import AuthoritativeChunk, Principal, RetrievalScope
from app.ingestion.models import ChunkRecord, ManifestEntry
from app.ingestion.pipeline import load_manifest, select_active_versions


def derive_cli_generation_id(version_id: UUID, index_config_hash: str) -> UUID:
    """Derive deterministic CLI generation UUID from version_id + index config hash (§8.1)."""
    return uuid5(version_id, f"generation:{index_config_hash}")


class AccessPolicy(Protocol):
    """Phase-swappable authorization policy (manifest in Phase 1-3, PG in Phase 4+)."""

    def build_retrieval_scope(
        self,
        principal: Principal,
        *,
        as_of: date,
    ) -> RetrievalScope: ...

    def is_version_authorized(
        self,
        principal: Principal,
        version_id: UUID,
        *,
        as_of: date,
    ) -> bool: ...


class ChunkRepository(Protocol):
    """Authoritative chunk store rechecked before generation/delivery (§8.1-§8.2)."""

    def get_authorized_chunks(
        self,
        chunk_ids: list[UUID],
        principal: Principal,
        scope: RetrievalScope,
    ) -> dict[UUID, AuthoritativeChunk]: ...


class ManifestAccessPolicy:
    """Frozen manifest AccessPolicy enforcing unified effective_from <= as_of + ACL (§6.1)."""

    def __init__(
        self,
        manifest_entries: list[ManifestEntry],
        *,
        index_config_hash: str = "numpy-flat-v1",
    ) -> None:
        self._entries = list(manifest_entries)
        self._index_config_hash = index_config_hash
        self._by_version: dict[UUID, ManifestEntry] = {e.version_id: e for e in self._entries}

    @property
    def index_config_hash(self) -> str:
        return self._index_config_hash

    def _effective_groups(self, principal: Principal) -> set[str]:
        if not principal.is_active:
            return set()
        groups = set(principal.group_slugs)
        groups.add("all")
        return groups

    def _entry_allowed(self, principal: Principal, entry: ManifestEntry) -> bool:
        if not principal.is_active:
            return False
        if principal.role == "admin":
            return True
        eff_groups = self._effective_groups(principal)
        return bool(eff_groups.intersection(entry.group_slugs))

    def build_retrieval_scope(
        self,
        principal: Principal,
        *,
        as_of: date,
    ) -> RetrievalScope:
        if not principal.is_active:
            return RetrievalScope(allowed_version_ids=frozenset(), as_of=as_of)

        active_entries = select_active_versions(self._entries, as_of=as_of)
        allowed_versions: set[UUID] = set()
        ver_to_gen: dict[UUID, UUID] = {}
        for entry in active_entries:
            if self._entry_allowed(principal, entry):
                allowed_versions.add(entry.version_id)
                ver_to_gen[entry.version_id] = derive_cli_generation_id(
                    entry.version_id,
                    self._index_config_hash,
                )
        return RetrievalScope(
            allowed_version_ids=frozenset(allowed_versions),
            version_to_generation=ver_to_gen,
            as_of=as_of,
        )

    def is_version_authorized(
        self,
        principal: Principal,
        version_id: UUID,
        *,
        as_of: date,
    ) -> bool:
        scope = self.build_retrieval_scope(principal, as_of=as_of)
        return version_id in scope.allowed_version_ids


class FileBackedChunkRepository:
    """File-backed authoritative store backed by Phase 1 manifest.jsonl + chunks.jsonl + npz."""

    def __init__(
        self,
        *,
        manifest_entries: list[ManifestEntry],
        chunks: list[ChunkRecord],
        embeddings: np.ndarray,
        chunk_ids_order: list[UUID],
        policy: ManifestAccessPolicy,
        embedding_model: str = "unknown",
        embedding_revision: str = "unknown",
    ) -> None:
        if embeddings.ndim != 2 or embeddings.shape[0] != len(chunk_ids_order):
            raise ValueError(
                f"Embeddings shape {embeddings.shape} does not match {len(chunk_ids_order)} IDs."
            )
        self._policy = policy
        self._manifest_by_version: dict[UUID, ManifestEntry] = {
            e.version_id: e for e in manifest_entries
        }
        self._chunks_by_id: dict[UUID, ChunkRecord] = {c.chunk_id: c for c in chunks}
        self._embeddings: np.ndarray = np.asarray(embeddings, dtype=np.float32)
        self._chunk_ids_order: list[UUID] = list(chunk_ids_order)
        self._embedding_model = embedding_model
        self._embedding_revision = embedding_revision

        # Build row-aligned version_id array for fast allowlist masking in NumpyDenseRetriever
        self._row_version_ids: list[UUID] = []
        for cid in self._chunk_ids_order:
            chunk = self._chunks_by_id.get(cid)
            if chunk is None:
                raise ValueError(f"Chunk ID {cid} in embeddings.npz not found in chunks.jsonl.")
            self._row_version_ids.append(chunk.version_id)

    @property
    def policy(self) -> ManifestAccessPolicy:
        return self._policy

    @property
    def embeddings(self) -> np.ndarray:
        return self._embeddings

    @property
    def chunk_ids_order(self) -> list[UUID]:
        return self._chunk_ids_order

    @property
    def row_version_ids(self) -> list[UUID]:
        return self._row_version_ids

    @property
    def embedding_model(self) -> str:
        return self._embedding_model

    @property
    def embedding_revision(self) -> str:
        return self._embedding_revision

    @classmethod
    def from_ingest_dir(
        cls,
        *,
        manifest_path: Path,
        index_dir: Path,
    ) -> FileBackedChunkRepository:
        """Load frozen Phase 1 ingestion output directory (chunks.jsonl + embeddings.npz)."""
        chunks_path = index_dir / "chunks.jsonl"
        npz_path = index_dir / "embeddings.npz"
        report_path = index_dir / "ingest_report.json"

        if not manifest_path.is_file() or not chunks_path.is_file() or not npz_path.is_file():
            raise ServiceUnavailableError(
                "Kho chỉ mục cục bộ không đầy đủ hoặc không tồn tại.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            )

        manifest_entries = load_manifest(manifest_path)
        chunks: list[ChunkRecord] = []
        for raw_line in chunks_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if line:
                chunks.append(ChunkRecord.model_validate_json(line))

        npz = np.load(npz_path, allow_pickle=False)
        embeddings = np.asarray(npz["embeddings"], dtype=np.float32)
        chunk_ids_order = [UUID(str(cid)) for cid in npz["chunk_ids"].tolist()]

        emb_model = "unknown"
        emb_rev = "unknown"
        if report_path.is_file():
            report = json.loads(report_path.read_text(encoding="utf-8"))
            emb_model = str(report.get("embedding_model", "unknown"))
            emb_rev = str(report.get("embedding_revision", "unknown"))

        cfg_seed = f"numpy-flat:{emb_model}:{emb_rev}:{embeddings.shape[1]}"
        index_config_hash = hashlib.sha256(cfg_seed.encode("utf-8")).hexdigest()[:16]
        policy = ManifestAccessPolicy(manifest_entries, index_config_hash=index_config_hash)

        return cls(
            manifest_entries=manifest_entries,
            chunks=chunks,
            embeddings=embeddings,
            chunk_ids_order=chunk_ids_order,
            policy=policy,
            embedding_model=emb_model,
            embedding_revision=emb_rev,
        )

    def get_authorized_chunks(
        self,
        chunk_ids: list[UUID],
        principal: Principal,
        scope: RetrievalScope,
    ) -> dict[UUID, AuthoritativeChunk]:
        """Hydrate chunks while strictly rechecking current ACL & active version scope (§8.2.5)."""
        fresh_scope = self._policy.build_retrieval_scope(principal, as_of=scope.as_of)
        effective_allowed = scope.allowed_version_ids & fresh_scope.allowed_version_ids

        result: dict[UUID, AuthoritativeChunk] = {}
        for cid in chunk_ids:
            chunk = self._chunks_by_id.get(cid)
            if chunk is None:
                continue
            if chunk.version_id not in effective_allowed:
                continue
            meta = self._manifest_by_version.get(chunk.version_id)
            if meta is None:
                continue
            gen_id = fresh_scope.version_to_generation.get(
                chunk.version_id,
                derive_cli_generation_id(chunk.version_id, self._policy.index_config_hash),
            )
            result[cid] = AuthoritativeChunk(
                chunk_id=chunk.chunk_id,
                document_id=chunk.document_id,
                version_id=chunk.version_id,
                generation_id=gen_id,
                fixture_id=meta.fixture_id,
                title=meta.title,
                version_number=meta.version,
                effective_from=meta.effective_from,
                language=meta.language,
                group_slugs=list(meta.group_slugs),
                ordinal=chunk.ordinal,
                text=chunk.text,
                text_hash=chunk.text_hash,
                locator=chunk.locator,
            )
        return result
