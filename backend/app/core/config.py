"""Typed application settings and §3.0 normative startup configuration validation."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import ClassVar, Literal
from urllib.parse import urlparse

from pydantic import Field, SecretStr, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]

_PLACEHOLDER_PREFIXES: tuple[str, ...] = ("CHANGE_ME", "SET_")

_DEVICE_SUPPORTED_DTYPES: dict[str, frozenset[str]] = {
    "cpu": frozenset({"float32", "bfloat16"}),
    "mps": frozenset({"float32", "float16"}),
    "cuda": frozenset({"float32", "float16", "bfloat16"}),
}


def _is_placeholder_secret(value: str) -> bool:
    stripped = value.strip()
    if not stripped:
        return True
    upper = stripped.upper()
    return any(upper.startswith(prefix) for prefix in _PLACEHOLDER_PREFIXES)


def _split_csv(value: str) -> list[str]:
    return [item.strip() for item in value.split(",") if item.strip()]


class Settings(BaseSettings):
    """Runtime settings loaded from repo-root .env and process environment."""

    model_config = SettingsConfigDict(
        env_file=REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # Fixed MVP invariant (§3.0)
    CHAT_MAX_INFLIGHT_PER_USER: ClassVar[int] = 1

    # Environment & logging
    app_env: Literal["development", "test", "staging", "production"] = "development"
    log_level: str = "INFO"

    # Infrastructure connections
    database_url: SecretStr = SecretStr("postgresql+psycopg://eka:CHANGE_ME@127.0.0.1:5432/eka")
    milvus_uri: str = "http://127.0.0.1:19530"
    milvus_collection: str = "eka_chunks_v1"
    milvus_index_type: Literal["FLAT", "HNSW"] = "FLAT"
    milvus_consistency_level: Literal["Strong", "Bounded", "Session", "Eventually"] = "Strong"
    milvus_text_max_bytes: int = Field(default=16384, gt=0)
    milvus_write_timeout_seconds: int = Field(default=30, gt=0)
    redis_url: str = "redis://127.0.0.1:6379/0"
    storage_root: str = "./.local/storage/documents"

    # Shared local model-service sidecar (Phase 4+)
    model_service_url: str = "http://127.0.0.1:8001"
    model_service_timeout_seconds: int = Field(default=60, gt=0)
    model_service_max_queue_size: int = Field(default=16, gt=0)
    model_service_max_queue_wait_seconds: int = Field(default=30, gt=0)
    model_service_max_body_bytes: int = Field(default=1048576, gt=0)

    # Auth, CORS & proxy security
    jwt_secret: SecretStr = SecretStr("CHANGE_ME")
    jwt_issuer: str = "eka"
    jwt_audience: str = "eka-web"
    access_token_ttl_min: int = Field(default=15, gt=0)
    refresh_token_ttl_days: int = Field(default=7, gt=0)
    cors_origins: str = "http://localhost:5173"
    allowed_auth_origins: str = "http://localhost:5173,http://localhost:8000"
    refresh_cookie_secure: bool = False
    trusted_proxies: str = ""
    allow_dev_auth_bypass: bool = False

    # LLM provider (DeepSeek API primary; optional offline Ollama adapter)
    llm_provider: Literal["deepseek", "ollama", "fake"] = "deepseek"
    llm_base_url: str = "https://api.deepseek.com"
    llm_model: str = "deepseek-chat"
    # Explicit deployment choice; None preserves historical request payloads.
    llm_thinking_mode: Literal["enabled", "disabled"] | None = None
    deepseek_api_key: SecretStr = SecretStr("CHANGE_ME")
    llm_context_window: int = Field(default=65536, gt=0)
    allow_external_llm: bool = True
    external_llm_synthetic_data_ack: bool = False
    llm_max_cost_usd_per_run: float = Field(default=5.0, gt=0.0)
    llm_temperature: float = Field(default=0.0, ge=0.0, le=2.0)
    llm_seed: int = Field(default=42, ge=0)
    llm_timeout_seconds: int = Field(default=120, gt=0)

    # Local retrieval & reranking models
    embedding_model: str = "BAAI/bge-m3"
    reranker_model: str = "BAAI/bge-reranker-v2-m3"
    rerank_max_length: int = Field(default=1024, gt=0)
    model_device: Literal["cpu", "mps", "cuda"] = "cpu"
    model_dtype: Literal["float32", "float16", "bfloat16"] = "float32"
    model_batch_size: int = Field(default=8, ge=1)
    model_inference_concurrency: int = Field(default=1, ge=1)

    # Resource profile & workers
    local_resource_profile: Literal["low_memory", "full_stack"] = "low_memory"
    api_workers: int = Field(default=1, ge=1)
    worker_poll_seconds: int = Field(default=2, gt=0)
    worker_heartbeat_seconds: int = Field(default=15, gt=0)
    worker_lease_seconds: int = Field(default=120, gt=0)
    parse_timeout_seconds: int = Field(default=30, gt=0)
    parse_max_memory_mb: int = Field(default=512, gt=0)

    # Evaluation
    generation_eval_sample_size: int = Field(default=60, gt=0)
    judge_max_invalid_rate: float = Field(default=0.10, gt=0.0, le=1.0)
    allow_external_judge: bool = False
    eval_seed: int = Field(default=42, ge=0)
    eval_bootstrap_iterations: int = Field(default=1000, gt=0)

    # Chunking & retrieval
    chunk_size_tokens: int = Field(default=400, gt=0)
    chunk_overlap_tokens: int = Field(default=60, ge=0)
    min_chunk_tokens: int = Field(default=50, gt=0)
    dense_top_k: int = Field(default=30, gt=0)
    sparse_top_k: int = Field(default=30, gt=0)
    rrf_k: int = Field(default=60, gt=0)
    fusion_top_k: int = Field(default=20, gt=0)
    context_top_k: int = Field(default=5, gt=0)
    context_token_budget: int = Field(default=3000, gt=0)
    max_output_tokens: int = Field(default=512, gt=0)

    # Upload, parsing & query limits
    max_upload_bytes: int = Field(default=20971520, gt=0)
    max_http_upload_bytes: int = Field(default=22020096, gt=0)
    max_document_pages: int = Field(default=200, gt=0)
    max_docx_uncompressed_bytes: int = Field(default=104857600, gt=0)
    max_docx_zip_entries: int = Field(default=2000, gt=0)
    max_extracted_text_bytes: int = Field(default=10485760, gt=0)
    max_chunks_per_version: int = Field(default=5000, gt=0)
    max_question_chars: int = Field(default=2000, gt=0)

    # Password & rate limits
    password_min_length: int = Field(default=12, ge=12)
    password_max_length: int = Field(default=128, le=128)
    login_rate_per_min: int = Field(default=5, gt=0)
    chat_rate_per_min: int = Field(default=10, gt=0)
    chat_max_inflight_global: int | None = None
    upload_rate_per_min: int = Field(default=3, gt=0)
    refresh_rate_per_min: int = Field(default=10, gt=0)

    # Chat & lifecycle timing
    max_chat_history_turns: int = Field(default=4, gt=0)
    history_chunk_reuse_max: int = Field(default=5, ge=0)
    chat_request_timeout_seconds: int = Field(default=180, gt=0)
    chat_pending_grace_seconds: int = Field(default=30, gt=0)
    ingestion_max_attempts: int = Field(default=3, gt=0)
    reconcile_interval_seconds: int = Field(default=60, gt=0)
    upload_timeout_seconds: int = Field(default=300, gt=0)
    upload_lease_ttl_seconds: int = Field(default=600, gt=0)
    orphan_grace_seconds: int = Field(default=900, gt=0)
    deleted_binary_grace_seconds: int = Field(default=86400, gt=0)
    generation_final_sweep_margin_seconds: int = Field(default=120, gt=0)
    readiness_timeout_seconds: int = Field(default=3, gt=0)
    db_lock_timeout_seconds: int = Field(default=5, gt=0)
    db_statement_timeout_seconds: int = Field(default=15, gt=0)

    @field_validator("chat_max_inflight_global", mode="before")
    @classmethod
    def _parse_optional_global_inflight(cls, value: object) -> object:
        if value is None or (isinstance(value, str) and not value.strip()):
            return None
        return value

    @property
    def effective_chat_max_inflight_global(self) -> int:
        if self.chat_max_inflight_global is not None:
            return self.chat_max_inflight_global
        return 1 if self.local_resource_profile == "low_memory" else 2

    @property
    def cors_origins_list(self) -> list[str]:
        return _split_csv(self.cors_origins)

    @property
    def allowed_auth_origins_list(self) -> list[str]:
        return _split_csv(self.allowed_auth_origins)

    @property
    def trusted_proxies_list(self) -> list[str]:
        return _split_csv(self.trusted_proxies)

    @property
    def resolved_storage_root(self) -> Path:
        raw = Path(self.storage_root)
        if raw.is_absolute():
            return raw
        return (REPO_ROOT / raw).resolve()

    @model_validator(mode="after")
    def _validate_invariants(self) -> Settings:
        errors: list[str] = []

        # Always-on structural & timing invariants (§3.0)
        if self.chunk_overlap_tokens >= self.chunk_size_tokens:
            errors.append("CHUNK_OVERLAP_TOKENS must be strictly less than CHUNK_SIZE_TOKENS.")
        if self.min_chunk_tokens >= self.chunk_size_tokens:
            errors.append("MIN_CHUNK_TOKENS must be strictly less than CHUNK_SIZE_TOKENS.")
        if self.context_top_k > self.fusion_top_k:
            errors.append("CONTEXT_TOP_K must be <= FUSION_TOP_K.")
        if self.fusion_top_k > self.dense_top_k + self.sparse_top_k:
            errors.append("FUSION_TOP_K must be <= DENSE_TOP_K + SPARSE_TOP_K.")
        if self.llm_timeout_seconds > self.chat_request_timeout_seconds:
            errors.append("LLM_TIMEOUT_SECONDS must be <= CHAT_REQUEST_TIMEOUT_SECONDS.")
        if self.upload_timeout_seconds >= self.upload_lease_ttl_seconds:
            errors.append(
                "UPLOAD_TIMEOUT_SECONDS must be strictly less than UPLOAD_LEASE_TTL_SECONDS."
            )
        if self.orphan_grace_seconds <= self.upload_lease_ttl_seconds:
            errors.append(
                "ORPHAN_GRACE_SECONDS must be strictly greater than UPLOAD_LEASE_TTL_SECONDS."
            )
        if self.max_http_upload_bytes <= self.max_upload_bytes:
            errors.append("MAX_HTTP_UPLOAD_BYTES must be strictly greater than MAX_UPLOAD_BYTES.")
        if self.worker_heartbeat_seconds * 3 > self.worker_lease_seconds:
            errors.append("WORKER_HEARTBEAT_SECONDS * 3 must be <= WORKER_LEASE_SECONDS.")
        if self.chat_max_inflight_global is not None and self.chat_max_inflight_global < 1:
            errors.append("CHAT_MAX_INFLIGHT_GLOBAL must be a positive integer when set.")
        if self.password_min_length > self.password_max_length:
            errors.append("PASSWORD_MIN_LENGTH must be <= PASSWORD_MAX_LENGTH.")
        if self.llm_context_window <= self.context_token_budget + self.max_output_tokens:
            errors.append(
                "LLM_CONTEXT_WINDOW must exceed CONTEXT_TOKEN_BUDGET + MAX_OUTPUT_TOKENS."
            )

        supported_dtypes = _DEVICE_SUPPORTED_DTYPES[self.model_device]
        if self.model_dtype not in supported_dtypes:
            errors.append(
                f"MODEL_DTYPE '{self.model_dtype}' is not supported on "
                f"MODEL_DEVICE '{self.model_device}'."
            )

        # Strict non-development safety checks (§3.0; never include secret values in messages)
        if self.app_env not in {"development", "test"}:
            jwt_secret_raw = self.jwt_secret.get_secret_value()
            if _is_placeholder_secret(jwt_secret_raw):
                errors.append(
                    "JWT_SECRET must not use a default or placeholder value outside development."
                )
            elif len(jwt_secret_raw.encode("utf-8")) < 32:
                errors.append("JWT_SECRET must be at least 32 UTF-8 bytes outside development.")

            db_url_raw = self.database_url.get_secret_value()
            if "CHANGE_ME" in db_url_raw or "SET_" in db_url_raw:
                errors.append(
                    "DATABASE_URL must not contain placeholder credentials outside development."
                )

            if not self.refresh_cookie_secure:
                errors.append("REFRESH_COOKIE_SECURE must be true outside development.")
            if self.allow_dev_auth_bypass:
                errors.append("ALLOW_DEV_AUTH_BYPASS must be false outside development.")

            auth_origins = self.allowed_auth_origins_list
            if not auth_origins:
                errors.append("ALLOWED_AUTH_ORIGINS must not be empty outside development.")
            else:
                for origin in auth_origins:
                    parsed = urlparse(origin)
                    if parsed.scheme != "https" or not parsed.netloc:
                        errors.append(
                            "ALLOWED_AUTH_ORIGINS entries must use valid HTTPS origins "
                            "outside development."
                        )
                        break

            cors_list = self.cors_origins_list
            if any(origin == "*" for origin in cors_list):
                errors.append("CORS_ORIGINS must not contain wildcard '*' outside development.")

            if self.llm_provider == "deepseek":
                parsed_llm = urlparse(self.llm_base_url)
                if parsed_llm.scheme != "https" or not parsed_llm.netloc:
                    errors.append("LLM_BASE_URL must use HTTPS for DeepSeek outside development.")
                if _is_placeholder_secret(self.deepseek_api_key.get_secret_value()):
                    errors.append(
                        "DEEPSEEK_API_KEY must be a non-placeholder key outside development."
                    )

            if (self.allow_external_llm or self.allow_external_judge) and (
                not self.external_llm_synthetic_data_ack
            ):
                errors.append(
                    "EXTERNAL_LLM_SYNTHETIC_DATA_ACK must be true when external LLM/judge "
                    "is enabled outside development."
                )

        if errors:
            raise ValueError("; ".join(errors))
        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Cached Settings provider (override via FastAPI dependency_overrides in tests)."""
    return Settings()
