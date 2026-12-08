"""Unit tests for §3.0 normative startup configuration validation (A00-5, A00-7)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from pydantic import SecretStr, ValidationError

from app.core.config import REPO_ROOT, Settings


def _valid_production_kwargs(**overrides: Any) -> dict[str, Any]:
    base: dict[str, Any] = {
        "app_env": "production",
        "database_url": SecretStr("postgresql+psycopg://eka:s3cur3-db-pass-9876@postgres:5432/eka"),
        "jwt_secret": SecretStr("a" * 40),
        "deepseek_api_key": SecretStr("sk-test-valid-key-1234567890"),
        "refresh_cookie_secure": True,
        "allow_dev_auth_bypass": False,
        "allowed_auth_origins": "https://eka.example.com",
        "cors_origins": "https://eka.example.com",
        "allow_external_llm": True,
        "external_llm_synthetic_data_ack": True,
        "llm_base_url": "https://api.deepseek.com",
    }
    base.update(overrides)
    return base


def test_default_dev_settings_valid_and_host_storage_resolves_to_repo_root(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("APP_ENV", raising=False)
    monkeypatch.delenv("STORAGE_ROOT", raising=False)
    settings = Settings(_env_file=None)  # type: ignore[call-arg]
    assert settings.app_env == "development"
    assert settings.CHAT_MAX_INFLIGHT_PER_USER == 1
    assert settings.effective_chat_max_inflight_global == 1
    assert settings.resolved_storage_root == (REPO_ROOT / ".local/storage/documents").resolve()
    assert not str(settings.resolved_storage_root).startswith("/data")


def test_profile_drives_global_chat_inflight_unless_explicitly_overridden() -> None:
    low = Settings(_env_file=None, local_resource_profile="low_memory")  # type: ignore[call-arg]
    full = Settings(_env_file=None, local_resource_profile="full_stack")  # type: ignore[call-arg]
    override = Settings(
        _env_file=None,  # type: ignore[call-arg]
        local_resource_profile="low_memory",
        chat_max_inflight_global=3,
    )
    assert low.effective_chat_max_inflight_global == 1
    assert full.effective_chat_max_inflight_global == 2
    assert override.effective_chat_max_inflight_global == 3


@pytest.mark.parametrize(
    "kwargs",
    [
        {"chunk_overlap_tokens": 400, "chunk_size_tokens": 400},
        {"min_chunk_tokens": 400, "chunk_size_tokens": 400},
        {"context_top_k": 25, "fusion_top_k": 20},
        {"fusion_top_k": 70, "dense_top_k": 30, "sparse_top_k": 30},
        {"llm_timeout_seconds": 200, "chat_request_timeout_seconds": 180},
        {"upload_timeout_seconds": 600, "upload_lease_ttl_seconds": 600},
        {"orphan_grace_seconds": 600, "upload_lease_ttl_seconds": 600},
        {"max_http_upload_bytes": 20971520, "max_upload_bytes": 20971520},
        {"worker_heartbeat_seconds": 45, "worker_lease_seconds": 120},
        {"model_batch_size": 0},
        {"model_device": "cpu", "model_dtype": "float16"},
        {"llm_context_window": 3000, "context_token_budget": 3000, "max_output_tokens": 512},
    ],
)
def test_always_on_invariants_reject_invalid_values(kwargs: dict[str, Any]) -> None:
    with pytest.raises(ValidationError):
        Settings(_env_file=None, **kwargs)  # type: ignore[call-arg]


def test_valid_production_settings_pass() -> None:
    settings = Settings(_env_file=None, **_valid_production_kwargs())  # type: ignore[call-arg]
    assert settings.app_env == "production"
    assert settings.resolved_storage_root == Path(REPO_ROOT / ".local/storage/documents").resolve()


@pytest.mark.parametrize(
    ("override", "secret_must_not_leak"),
    [
        (
            {"jwt_secret": SecretStr("short-secret-value-leak-check")},
            "short-secret-value-leak-check",
        ),
        ({"jwt_secret": SecretStr("CHANGE_ME")}, "CHANGE_ME"),
        ({"refresh_cookie_secure": False}, None),
        ({"allow_dev_auth_bypass": True}, None),
        ({"allowed_auth_origins": ""}, None),
        ({"allowed_auth_origins": "http://insecure.example.com"}, None),
        ({"cors_origins": "*"}, None),
        ({"llm_base_url": "http://api.deepseek.com"}, None),
        ({"deepseek_api_key": SecretStr("CHANGE_ME")}, None),
        ({"external_llm_synthetic_data_ack": False}, None),
        (
            {"database_url": SecretStr("postgresql+psycopg://eka:CHANGE_ME@postgres:5432/eka")},
            "postgresql+psycopg://",
        ),
    ],
)
def test_production_rejects_insecure_defaults_without_leaking_secrets(
    override: dict[str, Any],
    secret_must_not_leak: str | None,
) -> None:
    with pytest.raises(ValidationError) as exc_info:
        Settings(_env_file=None, **_valid_production_kwargs(**override))  # type: ignore[call-arg]

    if secret_must_not_leak:
        assert secret_must_not_leak not in str(exc_info.value)
