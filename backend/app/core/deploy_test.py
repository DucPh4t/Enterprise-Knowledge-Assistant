"""Explicit model-free deployment test mode; never an automatic provider fallback."""

import os

from app.core.config import Settings


def fake_deploy_models(settings: Settings) -> bool:
    enabled = os.environ.get("EKA_DEPLOY_FAKE_MODELS", "").lower() == "true"
    if enabled and (
        settings.app_env not in {"development", "test"}
        or settings.llm_provider != "fake"
        or settings.allow_external_llm
        or settings.allow_external_judge
    ):
        raise ValueError(
            "Deployment fake models require an isolated development/test fake-provider profile"
        )
    return enabled
