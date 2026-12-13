from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_proxy_stream_body_limits_and_private_routes():
    cfg = (ROOT / "infra/nginx/nginx.conf").read_text()
    for directive in (
        "proxy_buffering off",
        "proxy_cache off",
        "client_max_body_size 22020096",
        "proxy_read_timeout 310s",
        "X-Content-Type-Options",
        "Content-Security-Policy",
        "location /internal/",
        "location = /metrics",
        "proxy_pass http://api:8000",
        "access_log off",
    ):
        assert directive in cfg
    assert "Authorization" not in cfg
    assert "try_files $uri $uri/ /index.html" in cfg


def test_nonlocal_tls_template_is_not_a_plain_http_deploy():
    cfg = (ROOT / "infra/nginx/tls.conf.template").read_text()
    assert "listen 8443 ssl" in cfg
    assert "ssl_protocols TLSv1.2 TLSv1.3" in cfg
    assert "ssl_certificate_key /run/tls/key.pem" in cfg
