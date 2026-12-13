"""Deployment must preserve host security and exclude local/private build inputs."""

import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]


def checker():
    spec = importlib.util.spec_from_file_location(
        "deploy_check", ROOT / "scripts/check_deploy_config.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.check_deploy_config


def test_deploy_has_no_internal_published_ports():
    cfg = yaml.safe_load((ROOT / "infra/compose/deploy.compose.yaml").read_text())
    services = cfg["services"]
    assert set(
        (
            "api",
            "worker",
            "reconciler",
            "model-service",
            "postgres",
            "redis",
            "milvus",
            "etcd",
            "minio",
            "web",
        )
    ) <= set(services)
    assert not checker()(cfg, nonlocal_mode=False)
    services["postgres"]["ports"] = ["5432:5432"]
    assert "INTERNAL_PORT_PUBLISHED:postgres" in checker()(cfg, nonlocal_mode=False)


def test_deploy_rejects_insecure_nonlocal_config():
    cfg = {
        "services": {
            "api": {
                "environment": {
                    "APP_ENV": "production",
                    "JWT_SECRET": "CHANGE_ME",
                    "REFRESH_COOKIE_SECURE": "false",
                    "ALLOWED_AUTH_ORIGINS": "http://example.com",
                    "TRUSTED_PROXIES": "",
                }
            },
            "web": {"ports": ["80:8080"]},
        }
    }
    errors = checker()(cfg, nonlocal_mode=True)
    assert {
        "INSECURE_REFRESH_COOKIE",
        "INVALID_AUTH_ORIGINS",
        "INVALID_TRUSTED_PROXIES",
        "INVALID_JWT_SECRET",
        "TLS_REQUIRED",
    } <= set(errors)
    assert not any("CHANGE_ME" in error for error in errors)


def test_host_and_container_server_bind_keep_proxy_security():
    from app.cli.serve import create_server
    from app.core.config import Settings

    cfg = Settings(_env_file=None)
    assert create_server(cfg).config.host == "127.0.0.1"
    server = create_server(cfg, host="0.0.0.0", port=8000)  # noqa: S104 - private container bind
    assert server.config.host == "0.0.0.0"  # noqa: S104 - private container bind
    assert server.config.access_log is False
    assert server.config.forwarded_allow_ips == []


def test_docker_context_excludes_secrets_weights_and_history():
    excluded = (ROOT / ".dockerignore").read_text()
    for token in (
        ".env",
        ".git",
        ".venv",
        "node_modules",
        ".local",
        "runs",
        "*.safetensors",
        "docs/archive",
        ".superpowers",
    ):
        assert token in excluded
    for file in ("backend/Dockerfile", "frontend/Dockerfile"):
        content = (ROOT / file).read_text()
        assert "USER " in content
        assert " AS " in content
        assert "COPY . ." not in content


def test_nonlocal_published_port_number_is_not_proof_of_tls():
    cfg = {"services": {"api": {"environment": {}}, "web": {"ports": ["8443:8080"]}}}
    assert "TLS_REQUIRED" in checker()(cfg, nonlocal_mode=True)
