"""Offline verification aggregator. It never runs a model benchmark or inference API."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def release_status(gates: list[dict[str, object]]) -> str:
    return "PASS" if gates and all(row.get("status") == "PASS" for row in gates) else "INCOMPLETE"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, default=ROOT / ".local/phase8/verify.json")
    parser.add_argument(
        "--full",
        action="store_true",
        help="Also run local infrastructure and browser regression",
    )
    args = parser.parse_args()
    env = {
        **os.environ,
        "ALLOW_EXTERNAL_LLM": "false",
        "ALLOW_EXTERNAL_JUDGE": "false",
        "RAGAS_DO_NOT_TRACK": "true",
    }
    commands = [
        ("lint", ["make", "lint"]),
        ("units", ["make", "test"]),
        ("build", ["npm", "--prefix", "frontend", "run", "build"]),
        ("captured-evaluation", ["make", "eval"]),
        (
            "captured-live-smoke",
            [sys.executable, str(ROOT / "scripts/phase8/audit_live_results.py")],
        ),
    ]
    if args.full:
        commands.extend(
            [
                ("integration", ["make", "test-integration"]),
                ("browser", ["make", "test-e2e"]),
            ]
        )
    logs = args.report.parent / "verify-logs"
    logs.mkdir(parents=True, exist_ok=True)
    checks = []
    for name, command in commands:
        with (logs / (name + ".log")).open("w") as log:
            result = subprocess.run(  # noqa: S603 - fixed internal command allowlist, no shell
                command,
                cwd=ROOT,
                env=env,
                stdout=log,
                stderr=subprocess.STDOUT,
                check=False,
            )
        checks.append(
            {
                "id": name,
                "status": "PASS" if result.returncode == 0 else "FAIL",
                "evidence": str(logs / (name + ".log")),
            }
        )
    data = {
        "status": release_status(checks),
        "scope": "offline regression, not full A08 release acceptance",
        "checked_at": datetime.now(UTC).isoformat(),
        "checks": checks,
        "paid_api_calls": 0,
        "benchmarks_rerun": False,
        "live_deepseek_execution": "NOT_RUN_BY_THIS_OFFLINE_COMMAND",
        "captured_live_deepseek_evidence": "VALIDATED"
        if any(
            check["id"] == "captured-live-smoke" and check["status"] == "PASS" for check in checks
        )
        else "NOT_VALIDATED",
        "v1_tag": "NOT_RUN: separate approval required",
    }
    args.report.write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data))
    return int(data["status"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
