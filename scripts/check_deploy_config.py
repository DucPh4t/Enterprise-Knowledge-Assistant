"""Validate resolved deploy Compose; errors name fields, never values."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from urllib.parse import urlparse

INTERNAL = {
    "api",
    "postgres",
    "redis",
    "milvus",
    "etcd",
    "minio",
    "model-service",
    "worker",
    "reconciler",
    "prometheus",
    "grafana",
}


def check_deploy_config(config: dict[str, object], *, nonlocal_mode: bool) -> list[str]:
    services = config.get("services", {})
    errors = []
    for name, service in services.items():
        if name in INTERNAL and service.get("ports"):
            errors.append("INTERNAL_PORT_PUBLISHED:" + name)
    api = services.get("api", {}).get("environment", {})
    if nonlocal_mode:
        if str(api.get("REFRESH_COOKIE_SECURE", "")).lower() != "true":
            errors.append("INSECURE_REFRESH_COOKIE")
        origins = str(api.get("ALLOWED_AUTH_ORIGINS", "")).split(",")
        if not all(urlparse(x).scheme == "https" and urlparse(x).netloc for x in origins):
            errors.append("INVALID_AUTH_ORIGINS")
        if not api.get("TRUSTED_PROXIES") or "*" in str(api.get("TRUSTED_PROXIES")):
            errors.append("INVALID_TRUSTED_PROXIES")
        secret = str(api.get("JWT_SECRET", ""))
        if len(secret.encode()) < 32 or secret.upper().startswith(("CHANGE_ME", "SET_")):
            errors.append("INVALID_JWT_SECRET")
        if str(api.get("ALLOW_DEV_AUTH_BYPASS", "false")).lower() != "false":
            errors.append("DEV_AUTH_BYPASS_FORBIDDEN")
        if (
            api.get("LLM_PROVIDER") == "deepseek"
            and urlparse(str(api.get("LLM_BASE_URL", ""))).scheme != "https"
        ):
            errors.append("INSECURE_LLM_URL")
        web = services.get("web", {})
        ports = web.get("ports", [])
        tls_port = any(
            (isinstance(port, dict) and str(port.get("target")) == "8443")
            or (isinstance(port, str) and port.rsplit(":", 1)[-1].split("/")[0] == "8443")
            for port in ports
        )
        mounts = str(web.get("volumes", []))
        if not tls_port or "tls.conf.template" not in mounts or "/run/tls" not in mounts:
            errors.append("TLS_REQUIRED")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path, help="Resolved Compose JSON (keep private)")
    parser.add_argument("--nonlocal", dest="nonlocal_mode", action="store_true")
    args = parser.parse_args()
    errors = check_deploy_config(
        json.loads(args.config.read_text()), nonlocal_mode=args.nonlocal_mode
    )
    print(json.dumps({"status": "FAIL" if errors else "PASS", "errors": errors}))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
