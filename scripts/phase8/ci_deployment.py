"""Disposable packaged acceptance entrypoint; no real providers, credentials never logged."""

from __future__ import annotations

import json
import os
import secrets
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from stack_backup import Stack, backup_stack, restore_stack  # noqa: E402 - script import root


def main() -> int:
    private = ROOT / ".local/phase8"
    private.mkdir(parents=True, exist_ok=True)
    envfile = private / "deploy.env"
    if envfile.exists():
        raise RuntimeError("CI helper refuses an existing private deploy env")
    private.chmod(0o700)
    values = {
        "EKA_PROJECT_NAME": "eka-p8-ci",
        "EKA_IMAGE_TAG": "p8-ci",
        "EKA_POSTGRES_PASSWORD": secrets.token_hex(24),
        "EKA_MINIO_USER": "eka-minio",
        "EKA_MINIO_PASSWORD": secrets.token_hex(24),
        "JWT_SECRET": secrets.token_hex(32),
        "EKA_WEB_PORT": "18080",
        "ALLOWED_AUTH_ORIGINS": "http://localhost:18080",
        "LLM_PROVIDER": "fake",
        "EKA_DEPLOY_LLM_MODEL": "deepseek-flash",
        "EKA_DEPLOY_LLM_THINKING_MODE": "disabled",
        "ALLOW_EXTERNAL_LLM": "false",
        "ALLOW_EXTERNAL_JUDGE": "false",
        "BOOTSTRAP_ADMIN_EMAIL": "ci-admin@example.test",
        "BOOTSTRAP_ADMIN_NAME": "CI fixture",
        "BOOTSTRAP_ADMIN_PASSWORD": secrets.token_urlsafe(24),
    }
    envfile.write_text("\n".join(key + "=" + value for key, value in values.items()) + "\n")
    envfile.chmod(0o600)
    stack = Stack("eka-p8-ci", envfile, test_profile=True)
    try:
        stack.run(["build", "api", "web"], timeout=1800)
        stack.run(
            [
                "up",
                "-d",
                "--wait",
                "--wait-timeout",
                "180",
                "postgres",
                "redis",
                "milvus",
                "model-service",
            ]
        )
        stack.run(["run", "--rm", "-T", "migrate"])
        stack.run(["run", "--rm", "-T", "bootstrap-admin"])
        stack.run(
            ["up", "-d", "--wait", "--wait-timeout", "180", "api", "worker", "reconciler", "web"]
        )
        os.environ.update(ALLOW_EXTERNAL_LLM="false", ALLOW_EXTERNAL_JUDGE="false")
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from smoke_proxy import main as proxy_smoke

        proxy_smoke()
        browser_env = {
            **os.environ,
            "EKA_DEPLOY_BASE_URL": "http://localhost:18080",
            "EKA_DEPLOY_EMAIL": values["BOOTSTRAP_ADMIN_EMAIL"],
            "EKA_DEPLOY_PASSWORD": values["BOOTSTRAP_ADMIN_PASSWORD"],
        }
        subprocess.run(  # noqa: S603 - fixed npm subcommand; fixture secrets passed only in env
            [shutil.which("npm") or "/missing/npm", "--prefix", "frontend", "run", "e2e:deploy"],
            cwd=ROOT,
            env=browser_env,
            check=True,
        )
        backup = private / "ci-backup"
        backup_stack(project="eka-p8-ci", destination=backup, env_file=envfile, test_profile=True)
        restored = restore_stack(
            backup=backup, target_project="eka-restore-ci", env_file=envfile, test_profile=True
        )
        receipt = {
            "status": "PASS",
            "paid_api_calls": 0,
            "benchmark_run": False,
            "restore": restored,
            "checked_at_epoch": time.time(),
        }
        out = ROOT / "docs/results/phase8/ci"
        out.mkdir(parents=True, exist_ok=True)
        (out / "packaged-runtime-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
        return 0
    finally:
        stack.run(["down"])
        Stack("eka-restore-ci", envfile, test_profile=True, restore=True).run(["down"])
        # Volumes deliberately preserved; disposable GitHub runner owns final disposal.


if __name__ == "__main__":
    raise SystemExit(main())
