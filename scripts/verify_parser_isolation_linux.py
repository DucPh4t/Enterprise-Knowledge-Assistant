#!/usr/bin/env python3
"""Run A04-10 Linux probes in disposable Docker without mounting host data.

Usage: python3 scripts/verify_parser_isolation_linux.py --output /tmp/parser-linux.json
Requires Docker access. Installs only pinned parser/test packages, never models.
"""

from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import tarfile
import tempfile
from pathlib import Path
from uuid import uuid4

IMAGE = (
    "python:3.12.12-slim-bookworm@"
    "sha256:593bd06efe90efa80dc4eee3948be7c0fde4134606dd40d8dd8dbcade98e669c"
)
DEPENDENCIES = (
    "pydantic==2.14.4",
    "python-docx==1.2.0",
    "pypdf==6.21.4",
    "lxml==6.2.1",
    "pytest==9.2.0",
)


def run(*command: str, capture: bool = False) -> str:
    print(shlex.join(command), flush=True)
    # Commands are fixed Docker argument arrays built below; no shell or user code.
    result = subprocess.run(command, check=True, text=True, capture_output=capture)  # noqa: S603
    return result.stdout if capture else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    backend = Path(__file__).resolve().parents[1] / "backend"
    container = f"eka-parser-acceptance-{uuid4().hex[:12]}"
    with tempfile.TemporaryDirectory(prefix="eka_parser_linux_") as temporary:
        directory = Path(temporary)
        archive = directory / "source.tar"
        with tarfile.open(archive, "w") as bundle:
            for path in sorted((backend / "app").rglob("*.py")):
                bundle.add(path, arcname=str(path.relative_to(backend)))
            for name in (
                "tests/__init__.py",
                "tests/parser_acceptance.py",
                "tests/unit/__init__.py",
                "tests/unit/test_parser_isolation_acceptance.py",
            ):
                bundle.add(backend / name, arcname=name)
        started = False
        try:
            run(
                "docker",
                "run",
                "--detach",
                "--rm",
                "--name",
                container,
                "--memory",
                "512m",
                "--cpus",
                "1",
                IMAGE,
                "sleep",
                "1800",
            )
            started = True
            run("docker", "cp", str(archive), f"{container}:/tmp/source.tar")
            run(
                "docker",
                "exec",
                container,
                "sh",
                "-c",
                "mkdir /work && tar -xf /tmp/source.tar -C /work",
            )
            run(
                "docker",
                "exec",
                container,
                "python",
                "-m",
                "pip",
                "install",
                "--disable-pip-version-check",
                "--root-user-action=ignore",
                *DEPENDENCIES,
            )
            run(
                "docker",
                "exec",
                "--env",
                "EKA_PARSER_MEMORY_PROBE=1",
                "--workdir",
                "/work",
                container,
                "python",
                "-m",
                "pytest",
                "tests/unit/test_parser_isolation_acceptance.py",
                "-vv",
            )
            run(
                "docker",
                "exec",
                "--env",
                "EKA_PARSER_MEMORY_PROBE=1",
                "--workdir",
                "/work",
                container,
                "python",
                "-m",
                "tests.parser_acceptance",
                "--output",
                "/work/result.json",
            )
            run("docker", "cp", f"{container}:/work/result.json", str(directory / "result.json"))
            report = json.loads((directory / "result.json").read_text())
            configuration = json.loads(run("docker", "inspect", container, capture=True))[0]
            assert configuration["Mounts"] == []
            assert configuration["HostConfig"]["Memory"] == 536_870_912
            assert configuration["State"]["OOMKilled"] is False
            report["container"] = {
                "image": IMAGE,
                "mounts": [],
                "memory_bytes": 536_870_912,
                "nano_cpus": configuration["HostConfig"]["NanoCpus"],
                "cgroup_oom_killed": False,
            }
        finally:
            if started:
                run("docker", "rm", "--force", container)
        report["container"]["removed"] = True
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
