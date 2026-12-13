"""Complete advisory coverage, including a source-bound official CPU wheel lookup.

This changes advisory lookup versions only, never installation or the lockfile.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import tomllib
from pathlib import Path

from packaging.markers import default_environment
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name
from packaging.version import Version

CPU_INDEX = "https://download.pytorch.org/whl/cpu"
REVIEWED_CPU_BUILD = "2.15.0+cpu"


def prepare(text: str, lock: dict, *, environment: dict | None = None) -> tuple[str, dict]:
    env = {**default_environment(), **(environment or {})}
    selected = {}
    mappings = []
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        req = Requirement(line)
        if req.marker and not req.marker.evaluate(env):
            continue
        specs = list(req.specifier)
        if req.url or req.extras or len(specs) != 1 or specs[0].operator != "==":
            raise ValueError("Advisory input must contain exact locked package versions")
        name, version = canonicalize_name(req.name), str(Version(specs[0].version))
        if "+" in version:
            if name != "torch" or version != REVIEWED_CPU_BUILD:
                raise ValueError("Unreviewed local build cannot be silently normalized")
            packages = lock.get("package", [])
            candidates = [p for p in packages if p["name"] == name and p["version"] == version]
            public = version.split("+", 1)[0]
            if len(candidates) != 1:
                raise ValueError("CPU build is not uniquely bound to lock")
            candidate = candidates[0]
            wheels = candidate.get("wheels", [])
            if (
                candidate.get("source", {}).get("registry") != CPU_INDEX
                or not wheels
                or any(
                    not w["url"].startswith(
                        (CPU_INDEX + "/", "https://download-r2.pytorch.org/whl/cpu/")
                    )
                    or not re.fullmatch(r"sha256:[0-9a-f]{64}", w.get("hash", ""))
                    for w in wheels
                )
                or not any(
                    p["name"] == name
                    and p["version"] == public
                    and p.get("source", {}).get("registry") == "https://pypi.org/simple"
                    for p in packages
                )
            ):
                raise ValueError("CPU/public advisory identity is not verified")
            mappings.append(
                {
                    "name": name,
                    "installed_version": version,
                    "advisory_version": public,
                    "registry": CPU_INDEX,
                }
            )
            version = public
        if name in selected and selected[name] != version:
            raise ValueError("Conflicting versions in selected target closure")
        selected[name] = version
    if not selected:
        raise ValueError("Empty advisory input")
    output = "".join(f"{name}=={version}\n" for name, version in sorted(selected.items()))
    proof = {
        "installation_changed": False,
        "normalizations": mappings,
        "target_environment": env,
        "source_requirements_sha256": hashlib.sha256(text.encode()).hexdigest(),
        "lookup_requirements_sha256": hashlib.sha256(output.encode()).hexdigest(),
        "expected_packages": len(selected),
    }
    return output, proof


def verify(report: dict, requirements: str) -> dict:
    expected = {}
    for line in requirements.splitlines():
        req = Requirement(line)
        specs = list(req.specifier)
        if req.url or req.marker or len(specs) != 1 or specs[0].operator != "==":
            raise ValueError("Verification requires prepared exact target closure")
        expected[canonicalize_name(req.name)] = specs[0].version
    dependencies = report.get("dependencies")
    if not expected or not isinstance(dependencies, list) or not dependencies:
        raise ValueError("Empty or invalid audit schema")
    observed = {}
    for row in dependencies:
        name = canonicalize_name(row["name"])
        if (
            name in observed
            or row.get("skip_reason")
            or row.get("vulns") != []
            or row.get("ignored_vulns")
            or not isinstance(row.get("version"), str)
        ):
            raise ValueError("Skipped, vulnerable, ignored or malformed audit record")
        observed[name] = row["version"]
    if observed != expected:
        raise ValueError("Audit inventory/version coverage is incomplete")
    return {
        "status": "PASS",
        "audited_packages": len(observed),
        "vulnerabilities": 0,
        "skipped_packages": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["prepare", "verify"])
    parser.add_argument("--requirements", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--lock", type=Path, default=Path("backend/uv.lock"))
    parser.add_argument("--proof", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--sys-platform", choices=["linux", "darwin"])
    args = parser.parse_args()
    if args.mode == "prepare":
        overrides = None
        if args.sys_platform:
            overrides = {
                "sys_platform": args.sys_platform,
                "os_name": "posix",
                "platform_system": "Linux" if args.sys_platform == "linux" else "Darwin",
            }
            if (
                args.sys_platform == "linux"
                and default_environment()["platform_machine"] == "arm64"
            ):
                overrides["platform_machine"] = "aarch64"
        output, proof = prepare(
            args.requirements.read_text(),
            tomllib.loads(args.lock.read_text()),
            environment=overrides,
        )
        proof["lock_sha256"] = hashlib.sha256(args.lock.read_bytes()).hexdigest()
        if not args.proof:
            parser.error("prepare requires --proof")
        args.output.write_text(output)
        args.proof.write_text(json.dumps(proof, indent=2) + "\n")
    else:
        if not args.report:
            parser.error("verify requires --report")
        result = verify(json.loads(args.report.read_text()), args.requirements.read_text())
        args.output.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
