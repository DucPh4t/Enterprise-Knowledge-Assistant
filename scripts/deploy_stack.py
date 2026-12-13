"""Explicit safe deployment commands; preserve volumes and disable automatic live inference."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from stack_backup import ROOT, Stack


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["up", "down", "config"])
    parser.add_argument("--env-file", type=Path, default=ROOT / ".local/deploy.env")
    parser.add_argument("--project", default="eka-deploy")
    parser.add_argument("--test-profile", action="store_true")
    args = parser.parse_args()
    if not args.env_file.is_file():
        print(
            "Private deployment env file required; see deployment runbook",
            file=sys.stderr,
        )
        return 2
    from check_deploy_config import check_deploy_config

    stack = Stack(args.project, args.env_file, test_profile=args.test_profile)
    # Normal demo commands are offline by default regardless of the host .env.
    stack.env.update(ALLOW_EXTERNAL_LLM="false", ALLOW_EXTERNAL_JUDGE="false")
    try:
        config = json.loads(stack.run(["config", "--format", "json"]))
        nonlocal_mode = config["services"]["api"]["environment"].get("APP_ENV") not in (
            "development",
            "test",
        )
        errors = check_deploy_config(config, nonlocal_mode=nonlocal_mode)
        if errors:
            print(json.dumps({"status": "FAIL", "errors": errors}))
            return 2
        if args.operation == "config":
            print(json.dumps({"status": "PASS", "services": sorted(config["services"])}))
            return 0
        if args.operation == "down":
            stack.run(["down"])
            return 0  # Never remove volumes.
        stack.run(["build", "api", "worker", "model-service", "web"], timeout=1800)
        stack.run(
            [
                "run",
                "--rm",
                "--no-deps",
                "-T",
                "--entrypoint",
                "python",
                "api",
                "-c",
                "import meteorjson,orjson; assert orjson is meteorjson; "
                "import importlib.metadata as m; "
                "assert not any(d.metadata['Name']=='orjson' for d in m.distributions())",
            ]
        )
        if not args.test_profile:
            cache_check = (
                "from pathlib import Path; import sys; "
                "root=Path('/models/hub'); "
                "names=['models--BAAI--bge-m3','models--BAAI--bge-reranker-v2-m3']; "
                "valid=all(any((p/'config.json').is_file() and "
                "(list(p.glob('*.safetensors')) or list(p.glob('*.bin'))) "
                "for p in (root/n/'snapshots').glob('*')) for n in names); "
                "sys.exit(0 if valid else 'Prepared offline BGE cache missing')"
            )
            stack.run(
                [
                    "run",
                    "--rm",
                    "--no-deps",
                    "-T",
                    "--entrypoint",
                    "python",
                    "model-service",
                    "-c",
                    cache_check,
                ]
            )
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
        stack.run(
            [
                "up",
                "-d",
                "--wait",
                "--wait-timeout",
                "180",
                "api",
                "worker",
                "reconciler",
                "web",
            ]
        )
        print(
            "Deployment is healthy; bootstrap admin and optional corpus seed "
            "are explicit runbook steps."
        )
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
        print("Deployment operation failed; inspect private diagnostics", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
