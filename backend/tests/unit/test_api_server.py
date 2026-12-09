"""The API launch boundary alone decides which forwarded headers to trust."""

import logging

import pytest
from fastapi import Request
from fastapi.testclient import TestClient

from app.core.config import Settings


@pytest.mark.parametrize(
    ("trusted", "peer", "forwarded", "expected_ip", "expected_scheme"),
    [
        ("", "127.0.0.1", "198.51.100.1", "127.0.0.1", "http"),
        ("10.0.0.1", "127.0.0.1", "198.51.100.1", "127.0.0.1", "http"),
        ("127.0.0.1", "127.0.0.1", "198.51.100.1", "198.51.100.1", "https"),
        (
            "127.0.0.1,10.0.0.0/24",
            "127.0.0.1",
            "198.51.100.1,10.0.0.2",
            "198.51.100.1",
            "https",
        ),
    ],
)
def test_api_server_applies_only_explicit_proxy_trust(
    trusted, peer, forwarded, expected_ip, expected_scheme, monkeypatch
):
    from app.cli.serve import create_server

    # The server environment must not silently widen the application's allowlist.
    monkeypatch.setenv("FORWARDED_ALLOW_IPS", "*")
    settings = Settings(trusted_proxies=trusted, allow_external_llm=False)
    server = create_server(settings)

    @server.config.app.get("/_test/client")
    def client_identity(request: Request):
        return {"ip": request.client.host, "scheme": request.url.scheme}

    server.config.load()
    client = TestClient(server.config.loaded_app, client=(peer, 50000))
    response = client.get(
        "/_test/client", headers={"X-Forwarded-For": forwarded, "X-Forwarded-Proto": "https"}
    )
    assert response.json() == {"ip": expected_ip, "scheme": expected_scheme}


def test_api_server_does_not_log_query_credentials():
    from app.cli.serve import create_server

    server = create_server(Settings(allow_external_llm=False))
    server.config.load()
    # EKA emits a redacted route-template access record. Uvicorn's default
    # access handler independently records raw paths and query strings.
    assert not logging.getLogger("uvicorn.access").handlers


def test_api_server_errors_use_redacted_formatter(capsys):
    from app.cli.serve import create_server

    create_server(Settings(allow_external_llm=False))
    try:
        raise RuntimeError("private-input-canary")
    except RuntimeError:
        logging.getLogger("uvicorn.error").exception("Exception in ASGI application")
    output = capsys.readouterr().err
    assert "private-input-canary" not in output
    assert '"exception_type": "RuntimeError"' in output
