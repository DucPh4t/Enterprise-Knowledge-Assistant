"""Milvus collection contract (§7): idempotent init, FLAT dense + BM25 sparse, allowlist search."""

from __future__ import annotations

import hashlib
import json
import logging
from dataclasses import dataclass
from typing import Any
from uuid import UUID, uuid5

import numpy as np
from pymilvus import DataType, Function, FunctionType, MilvusClient

from app.core.errors import DomainErrorCode, ServiceUnavailableError
from app.domain.rag import AuthoritativeChunk, SearchHit

logger = logging.getLogger("eka.retrieval.milvus")

TEXT_MAX_BYTES = 16384
DENSE_DIM = 1024

ANALYZER_STANDARD: dict[str, Any] = {"tokenizer": "standard", "filter": ["lowercase"]}
ANALYZER_ASCIIFOLDING: dict[str, Any] = {
    "tokenizer": "standard",
    "filter": ["lowercase", "asciifolding"],
}


def analyzer_hash(params: dict[str, Any]) -> str:
    return hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()[:8]


def combined_index_config_hash(base_index_hash: str, analyzer_params: dict[str, Any] | None) -> str:
    """Hash both base index config and analyzer params so different analyzers never collide."""
    effective_analyzer = analyzer_params or ANALYZER_ASCIIFOLDING
    payload = f"{base_index_hash}:{analyzer_hash(effective_analyzer)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def eval_collection_name(corpus_hash: str, index_config_hash: str) -> str:
    """eka_eval_<corpus_hash>_<index_config_hash> (§7)."""
    return f"eka_eval_{corpus_hash[:12]}_{index_config_hash[:12]}"


@dataclass(frozen=True)
class MilvusConfig:
    uri: str = "http://127.0.0.1:19530"
    collection: str = "eka_chunks_v1"
    analyzer_params: dict[str, Any] | None = None
    consistency_level: str = "Strong"
    timeout_seconds: float = 30.0


def generation_vector_id(generation_id: UUID, chunk_id: UUID) -> str:
    """Compute generation-scoped Milvus primary key: UUID5(generation_id, str(chunk_id))."""
    return str(uuid5(generation_id, str(chunk_id)))


def _quote_uuid_list(ids: list[UUID]) -> str:
    # Filter strings are built ONLY from server-validated UUID objects (never client strings).
    return "[" + ", ".join(f'"{UUID(str(i))}"' for i in sorted(ids, key=str)) + "]"


class MilvusStore:
    """Thin fail-closed wrapper over MilvusClient for the `eka_chunks_v1` contract."""

    def __init__(self, config: MilvusConfig) -> None:
        self._cfg = config
        try:
            self._client = MilvusClient(uri=config.uri, timeout=config.timeout_seconds)
        except Exception as exc:
            raise ServiceUnavailableError(
                "Không thể kết nối Milvus.", code=DomainErrorCode.RETRIEVAL_UNAVAILABLE
            ) from exc

    @property
    def collection(self) -> str:
        return self._cfg.collection

    @property
    def client(self) -> MilvusClient:
        return self._client

    def ensure_collection(self) -> bool:
        """Idempotent create (A03-8: never drops). Returns True if newly created."""
        if self._client.has_collection(self._cfg.collection, timeout=self._cfg.timeout_seconds):
            return False
        analyzer = self._cfg.analyzer_params or ANALYZER_ASCIIFOLDING
        schema = self._client.create_schema(auto_id=False, enable_dynamic_field=False)
        schema.add_field("vector_id", DataType.VARCHAR, is_primary=True, max_length=36)
        schema.add_field("chunk_id", DataType.VARCHAR, max_length=36)
        schema.add_field("index_generation_id", DataType.VARCHAR, max_length=36)
        schema.add_field("document_id", DataType.VARCHAR, max_length=36)
        schema.add_field("version_id", DataType.VARCHAR, max_length=36)
        schema.add_field(
            "text",
            DataType.VARCHAR,
            max_length=TEXT_MAX_BYTES,
            enable_analyzer=True,
            analyzer_params=analyzer,
        )
        schema.add_field("dense", DataType.FLOAT_VECTOR, dim=DENSE_DIM)
        schema.add_field("sparse", DataType.SPARSE_FLOAT_VECTOR)
        schema.add_function(
            Function(
                name="text_bm25",
                function_type=FunctionType.BM25,
                input_field_names=["text"],
                output_field_names=["sparse"],
            )
        )
        index_params = self._client.prepare_index_params()
        index_params.add_index(field_name="dense", index_type="FLAT", metric_type="COSINE")
        index_params.add_index(
            field_name="sparse", index_type="SPARSE_INVERTED_INDEX", metric_type="BM25"
        )
        index_params.add_index(field_name="index_generation_id", index_type="INVERTED")
        index_params.add_index(field_name="version_id", index_type="INVERTED")
        self._client.create_collection(
            collection_name=self._cfg.collection,
            schema=schema,
            index_params=index_params,
            consistency_level=self._cfg.consistency_level,
            timeout=self._cfg.timeout_seconds,
        )
        return True

    def count(self) -> int:
        self._client.flush(self._cfg.collection, timeout=self._cfg.timeout_seconds)
        stats = self._client.get_collection_stats(
            self._cfg.collection, timeout=self._cfg.timeout_seconds
        )
        return int(stats.get("row_count", 0))

    def insert_chunks(
        self,
        chunks: list[AuthoritativeChunk],
        vectors: np.ndarray,
        *,
        batch_size: int = 64,
    ) -> int:
        """Insert with UTF-8 byte cap validation before every insert (§7, A03-9)."""
        if vectors.shape != (len(chunks), DENSE_DIM):
            raise ValueError(f"vectors shape {vectors.shape} != ({len(chunks)}, {DENSE_DIM})")
        rows: list[dict[str, Any]] = []
        for chunk, vec in zip(chunks, vectors, strict=True):
            if len(chunk.text.encode("utf-8")) > TEXT_MAX_BYTES:
                raise ValueError(f"chunk {chunk.chunk_id} exceeds {TEXT_MAX_BYTES} UTF-8 bytes")
            rows.append(
                {
                    "vector_id": generation_vector_id(chunk.generation_id, chunk.chunk_id),
                    "chunk_id": str(chunk.chunk_id),
                    "index_generation_id": str(chunk.generation_id),
                    "document_id": str(chunk.document_id),
                    "version_id": str(chunk.version_id),
                    "text": chunk.text,
                    "dense": [float(x) for x in vec],
                }
            )
        total = 0
        for start in range(0, len(rows), batch_size):
            batch = rows[start : start + batch_size]
            # The constructor timeout bounds connection setup, not these RPCs.
            res = self._client.upsert(
                collection_name=self._cfg.collection,
                data=batch,
                timeout=self._cfg.timeout_seconds,
            )
            total += int(res.get("upsert_count", len(batch)))
        self._client.flush(self._cfg.collection, timeout=self._cfg.timeout_seconds)
        return total

    def delete_by_generation(self, generation_ids: list[UUID]) -> None:
        if not generation_ids:
            return
        self._client.delete(
            collection_name=self._cfg.collection,
            filter=f"index_generation_id in {_quote_uuid_list(generation_ids)}",
            timeout=self._cfg.timeout_seconds,
        )

    def load(self) -> None:
        self._client.load_collection(self._cfg.collection, timeout=self._cfg.timeout_seconds)

    def verify_collection_chunks(self, expected: list[AuthoritativeChunk]) -> dict[str, Any]:
        """Verify schema, analyzer, index types/metrics, chunk IDs, metadata, and hashes."""
        desc = self._client.describe_collection(self._cfg.collection)
        fields_by_name = {f["name"]: f for f in desc.get("fields", [])}
        required_fields = {
            "vector_id",
            "chunk_id",
            "index_generation_id",
            "document_id",
            "version_id",
            "text",
            "dense",
            "sparse",
        }
        if not required_fields.issubset(fields_by_name):
            missing_f = sorted(required_fields - set(fields_by_name))
            raise ValueError(
                f"Collection {self._cfg.collection} schema missing fields: {missing_f}"
            )
        dense_params = fields_by_name["dense"].get("params", {})
        if int(dense_params.get("dim", 0)) != DENSE_DIM:
            raise ValueError(
                f"Collection {self._cfg.collection} dense dim "
                f"{dense_params.get('dim')} != {DENSE_DIM}"
            )
        text_params = fields_by_name["text"].get("params", {})
        if str(text_params.get("enable_analyzer", "")).lower() != "true":
            raise ValueError(f"Collection {self._cfg.collection} text analyzer is not enabled")
        raw_analyzer = text_params.get("analyzer_params")
        actual_analyzer = (
            json.loads(raw_analyzer) if isinstance(raw_analyzer, str) else raw_analyzer
        )
        expected_analyzer = self._cfg.analyzer_params or ANALYZER_ASCIIFOLDING
        if actual_analyzer != expected_analyzer:
            raise ValueError(
                f"Collection {self._cfg.collection} analyzer mismatch: "
                f"actual={actual_analyzer} != expected={expected_analyzer}"
            )

        expected_indexes = {
            "dense": ("FLAT", "COSINE"),
            "sparse": ("SPARSE_INVERTED_INDEX", "BM25"),
            "index_generation_id": ("INVERTED", None),
            "version_id": ("INVERTED", None),
        }
        actual_indexes: dict[str, dict[str, Any]] = {}
        for idx_name, (exp_type, exp_metric) in expected_indexes.items():
            idx_desc = self._client.describe_index(self._cfg.collection, idx_name)
            act_type = idx_desc.get("index_type")
            act_metric = idx_desc.get("metric_type")
            if act_type != exp_type:
                raise ValueError(
                    f"Collection {self._cfg.collection} index {idx_name} type "
                    f"{act_type} != {exp_type}"
                )
            if exp_metric is not None and act_metric != exp_metric:
                raise ValueError(
                    f"Collection {self._cfg.collection} index {idx_name} metric "
                    f"{act_metric} != {exp_metric}"
                )
            actual_indexes[idx_name] = {"index_type": act_type, "metric_type": act_metric}

        actual_count = self.count()
        if actual_count != len(expected):
            raise ValueError(
                f"Collection {self._cfg.collection} count {actual_count} "
                f"!= expected {len(expected)}"
            )
        self.load()
        rows = self._client.query(
            collection_name=self._cfg.collection,
            filter="",
            output_fields=[
                "chunk_id",
                "version_id",
                "index_generation_id",
                "document_id",
                "text",
            ],
            limit=max(len(expected) + 10, 100),
        )
        expected_map = {
            str(ch.chunk_id): (
                str(ch.version_id),
                str(ch.generation_id),
                str(ch.document_id),
                hashlib.sha256(ch.text.encode("utf-8")).hexdigest(),
            )
            for ch in expected
        }
        actual_map = {
            str(r["chunk_id"]): (
                str(r["version_id"]),
                str(r["index_generation_id"]),
                str(r["document_id"]),
                hashlib.sha256(str(r["text"]).encode("utf-8")).hexdigest(),
            )
            for r in rows
        }
        if set(actual_map) != set(expected_map):
            missing = len(set(expected_map) - set(actual_map))
            extra = len(set(actual_map) - set(expected_map))
            raise ValueError(
                f"Collection {self._cfg.collection} chunk ID mismatch "
                f"(missing={missing}, extra={extra})"
            )
        mismatched = [cid for cid, exp in expected_map.items() if actual_map[cid] != exp]
        if mismatched:
            raise ValueError(
                f"Collection {self._cfg.collection} metadata/hash mismatch on {len(mismatched)} "
                f"chunks (first={mismatched[0]})"
            )
        return {
            "collection": self._cfg.collection,
            "requested_analyzer": expected_analyzer,
            "actual_analyzer": actual_analyzer,
            "indexes": actual_indexes,
            "verified_chunks": len(actual_map),
            "verified_versions": len({v[0] for v in actual_map.values()}),
            "verified_generations": len({v[1] for v in actual_map.values()}),
        }

    def _to_hits(self, raw: list[dict[str, Any]], channel: str) -> list[SearchHit]:
        hits: list[SearchHit] = []
        for rank, item in enumerate(raw, start=1):
            ent = item.get("entity", {})
            vid = item.get("id", item.get("vector_id", ent.get("chunk_id")))
            hits.append(
                SearchHit(
                    vector_id=str(vid),
                    chunk_id=UUID(str(ent["chunk_id"])),
                    version_id=UUID(str(ent["version_id"])),
                    generation_id=UUID(str(ent["index_generation_id"])),
                    rank=rank,
                    score=float(item["distance"]),
                    channel=channel,
                )
            )
        return hits

    def search_dense(
        self, query_vec: list[float], generation_ids: list[UUID], top_k: int
    ) -> list[SearchHit]:
        if not generation_ids:
            return []
        try:
            res = self._client.search(
                collection_name=self._cfg.collection,
                data=[query_vec],
                anns_field="dense",
                limit=top_k,
                filter=f"index_generation_id in {_quote_uuid_list(generation_ids)}",
                output_fields=["chunk_id", "version_id", "index_generation_id"],
                search_params={"metric_type": "COSINE"},
            )
        except Exception as exc:
            logger.error("milvus_dense_search_failed", extra={"error": type(exc).__name__})
            raise ServiceUnavailableError(
                "Dịch vụ truy xuất tạm thời không khả dụng.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc
        return self._to_hits(res[0], "dense")

    def search_bm25(
        self, query_text: str, generation_ids: list[UUID], top_k: int
    ) -> list[SearchHit]:
        if not generation_ids:
            return []
        try:
            res = self._client.search(
                collection_name=self._cfg.collection,
                data=[query_text],
                anns_field="sparse",
                limit=top_k,
                filter=f"index_generation_id in {_quote_uuid_list(generation_ids)}",
                output_fields=["chunk_id", "version_id", "index_generation_id"],
                search_params={"metric_type": "BM25"},
            )
        except Exception as exc:
            logger.error("milvus_bm25_search_failed", extra={"error": type(exc).__name__})
            raise ServiceUnavailableError(
                "Dịch vụ truy xuất tạm thời không khả dụng.",
                code=DomainErrorCode.RETRIEVAL_UNAVAILABLE,
            ) from exc
        return self._to_hits(res[0], "bm25")
