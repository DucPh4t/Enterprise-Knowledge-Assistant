"""Sample only a named Compose project's cgroup working set/CPU; never inference."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import statistics
import subprocess
import time
from pathlib import Path


def memory_bytes(value: str) -> int:
    match = re.fullmatch(r"([\d.]+)(B|KiB|MiB|GiB|TiB|kB|MB|GB)\s*/.*", value)
    if not match:
        raise ValueError("Unknown Docker memory format")
    unit = {
        "B": 1,
        "KiB": 1024,
        "MiB": 1024**2,
        "GiB": 1024**3,
        "TiB": 1024**4,
        "kB": 1000,
        "MB": 1000000,
        "GB": 1000000000,
    }[match[2]]
    return int(float(match[1]) * unit)


def summarize(rows: list[dict]) -> dict:
    phases = {}
    for phase in sorted({row["phase"] for row in rows}):
        selected = [r for r in rows if r["phase"] == phase]
        batches = {}
        for row in selected:
            group = batches.setdefault(row["sample"], {"memory": 0, "cpu": 0})
            group["memory"] += row["memory_bytes"]
            group["cpu"] += row["cpu_percent"]
        phases[phase] = {
            "sample_count": len(batches),
            "sampled_stack_peak_memory_bytes": max(b["memory"] for b in batches.values()),
            "stack_memory_mean_bytes": statistics.mean(b["memory"] for b in batches.values()),
            "stack_cpu_mean_percent_one_core_100": statistics.mean(
                b["cpu"] for b in batches.values()
            ),
            "stack_cpu_max_percent_one_core_100": max(b["cpu"] for b in batches.values()),
            "containers": {
                name: {
                    "sampled_peak_memory_bytes": max(
                        r["memory_bytes"] for r in selected if r["name"] == name
                    ),
                    "mean_cpu_percent": statistics.mean(
                        r["cpu_percent"] for r in selected if r["name"] == name
                    ),
                }
                for name in sorted({r["name"] for r in selected})
            },
        }
    return phases


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True)
    parser.add_argument("--directory", required=True, type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"eka-p8-live[a-z0-9-]*", args.project):
        parser.error("Sampler restricted to disposable live-smoke namespace")
    docker = shutil.which("docker")
    if not docker:
        parser.error("Docker required")
    journal = args.directory / "resource-samples.jsonl"
    if journal.exists():
        raise ValueError("Preserve existing measurement; never overwrite")
    rows = []
    sample = 0
    try:
        with journal.open("x") as out:
            while not (args.directory / "stop-sampler").exists():
                phase = (args.directory / "phase.txt").read_text().strip()
                listing = subprocess.run(  # noqa: S603 - validated project, fixed docker argv
                    [
                        docker,
                        "ps",
                        "--filter",
                        "label=com.docker.compose.project=" + args.project,
                        "--format",
                        "{{.ID}}",
                    ],
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=15,
                ).stdout.split()
                if not listing:
                    time.sleep(1)
                    continue
                started = time.time()
                stats = subprocess.run(  # noqa: S603 - IDs supplied by local Docker only
                    [docker, "stats", "--no-stream", "--format", "{{json .}}", *listing],
                    capture_output=True,
                    text=True,
                    check=True,
                    timeout=20,
                )
                sample += 1
                ended_phase = (args.directory / "phase.txt").read_text().strip()
                for line in stats.stdout.splitlines():
                    raw = json.loads(line)
                    row = {
                        "sample": sample,
                        "epoch": started,
                        "sampling_seconds": time.time() - started,
                        "phase": phase
                        if phase == ended_phase
                        else "boundary_" + phase + "_to_" + ended_phase,
                        "name": raw["Name"],
                        "memory_bytes": memory_bytes(raw["MemUsage"]),
                        "cpu_percent": float(raw["CPUPerc"].rstrip("%")),
                        "raw": raw,
                    }
                    rows.append(row)
                    out.write(json.dumps(row) + "\n")
                out.flush()
                time.sleep(0.2)
    finally:
        result = {
            "scope": (
                "Docker stats working set (cache excluded), sampled peaks; "
                "not guaranteed instantaneous peak"
            ),
            "cpu_definition": "100 percent is one virtual CPU; 200 percent is two",
            "samples": len(rows),
            "phases": summarize(rows) if rows else {},
        }
        (args.directory / "resource-summary.json").write_text(json.dumps(result, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
