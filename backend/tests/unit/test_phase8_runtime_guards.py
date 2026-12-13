import pytest

from app.core.config import Settings
from app.core.deploy_test import fake_deploy_models


def test_fake_models_require_explicit_isolated_fake_provider(monkeypatch):
    monkeypatch.setenv("EKA_DEPLOY_FAKE_MODELS", "true")
    with pytest.raises(ValueError):
        fake_deploy_models(Settings(_env_file=None, llm_provider="deepseek"))
    assert fake_deploy_models(
        Settings(
            _env_file=None,
            llm_provider="fake",
            allow_external_llm=False,
            allow_external_judge=False,
        )
    )


def test_seed_strict_manifest_stops_before_database_access(tmp_path, monkeypatch):
    from app.cli import seed

    monkeypatch.setattr(seed, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(
        seed, "get_session_factory", lambda: pytest.fail("No mutation before manifest")
    )
    assert seed.main(require_manifest=True) == 2


def test_release_model_and_thinking_are_explicit_without_rewriting_historical_defaults():
    from app.domain.rag import GenerationConfig, LLMMessage
    from app.providers.llm import DeepSeekLLMProvider

    old = Settings(_env_file=None)
    assert old.llm_model == "deepseek-chat"
    provider = DeepSeekLLMProvider(api_key="synthetic-test-only")
    assert "thinking" not in provider._build_payload(
        [LLMMessage(role="user", content="synthetic")], GenerationConfig()
    )
    settings = Settings(_env_file=None, llm_model="deepseek-flash", llm_thinking_mode="disabled")
    p = DeepSeekLLMProvider.from_settings(settings)
    payload = p._build_payload(
        [LLMMessage(role="user", content="synthetic")], GenerationConfig(model="deepseek-flash")
    )
    assert payload["model"] == "deepseek-flash" and payload["thinking"] == {"type": "disabled"}
    with pytest.raises(ValueError):
        Settings(_env_file=None, llm_thinking_mode="invalid")


def test_release_provider_payload_matches_all_three_captured_live_requests_offline():
    import json
    from pathlib import Path

    from app.domain.rag import GenerationConfig, LLMMessage
    from app.providers.llm import DeepSeekLLMProvider

    root = Path(__file__).resolve().parents[3]
    settings = Settings(_env_file=None, llm_model="deepseek-flash", llm_thinking_mode="disabled")
    provider = DeepSeekLLMProvider.from_settings(settings)
    for attempt in (2, 3, 4):
        captured = json.loads(
            (root / f"docs/results/phase8/live/evidence/state-attempt-{attempt}.json").read_text()
        )["request_payload"]
        cfg = GenerationConfig(
            model=captured["model"],
            temperature=captured["temperature"],
            max_tokens=captured["max_tokens"],
            seed=captured["seed"],
        )
        actual = provider._build_payload([LLMMessage(**m) for m in captured["messages"]], cfg)
        assert actual == captured


def test_deploy_release_model_requires_explicit_configuration_in_example_and_ci():
    from pathlib import Path

    root = Path(__file__).resolve().parents[3]
    compose = (root / "infra/compose/deploy.compose.yaml").read_text()
    assert "LLM_MODEL: ${EKA_DEPLOY_LLM_MODEL:?" in compose
    assert "LLM_THINKING_MODE: ${EKA_DEPLOY_LLM_THINKING_MODE:?" in compose
    for name in ["infra/compose/deploy.env.example", "scripts/phase8/ci_deployment.py"]:
        text = (root / name).read_text()
        assert "EKA_DEPLOY_LLM_MODEL" in text and "EKA_DEPLOY_LLM_THINKING_MODE" in text
