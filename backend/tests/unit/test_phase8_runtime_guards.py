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
