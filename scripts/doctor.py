#!/usr/bin/env python3
"""Read-only environment & configuration doctor for EKA (`make doctor`)."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _cmd_version(cmd: list[str]) -> str:
    binary = shutil.which(cmd[0])
    if not binary:
        return "MISSING"
    try:
        proc = subprocess.run(  # noqa: S603
            cmd,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        output = (proc.stdout or proc.stderr).strip().splitlines()
        return output[0] if output else f"exit={proc.returncode}"
    except Exception as exc:
        return f"ERROR({type(exc).__name__})"


def main() -> int:
    print("=== EKA Environment Doctor (read-only) ===")
    print(f"Repo root : {REPO_ROOT}")
    print(f"OS / Arch : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python    : {sys.version.split()[0]} ({sys.executable})")
    print(f"uv        : {_cmd_version(['uv', '--version'])}")
    print(f"Node      : {_cmd_version(['node', '--version'])}")
    print(f"Docker    : {_cmd_version(['docker', '--version'])}")

    disk = shutil.disk_usage(REPO_ROOT)
    print(f"Disk free : {disk.free / (1024**3):.1f} GiB")

    env_path = REPO_ROOT / ".env"
    env_state = "present" if env_path.exists() else "missing (using defaults / .env.example)"
    print(f".env file : {env_state}")

    raw_storage = os.environ.get("STORAGE_ROOT", "./.local/storage/documents")
    storage_path = Path(raw_storage)
    if not storage_path.is_absolute():
        storage_path = (REPO_ROOT / storage_path).resolve()

    if str(storage_path).startswith("/data"):
        print(
            f"WARNING   : STORAGE_ROOT points to container path {storage_path}; "
            "host should use ./.local/storage/documents"
        )
    else:
        probe_dir = storage_path
        while not probe_dir.exists() and probe_dir != probe_dir.parent:
            probe_dir = probe_dir.parent
        writable = os.access(probe_dir, os.W_OK)
        print(f"Storage   : {storage_path} (parent writable={writable})")

    spec_path = REPO_ROOT / "ENTERPRISE_RAG_IMPLEMENTATION_SPEC_V1_6.md"
    print(f"Active spec: {'OK' if spec_path.exists() else 'MISSING'} ({spec_path.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
