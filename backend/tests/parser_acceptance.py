"""Repeatable OS-level parser probes; no production resource-limit or parser patches.

Run from backend with ``.venv/bin/python -m tests.parser_acceptance --output /tmp/probe.json``.
The timeout probe injects a hang at real parser entry. The memory probe only observes
entry: ordinary many-block text drives the unmodified parser into Linux RLIMIT_AS.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import json
import os
import platform
import signal
import subprocess
import sys
import tempfile
import time
from collections.abc import Iterator
from dataclasses import asdict
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from typing import Any

from app.ingestion.models import IngestionError, IngestionErrorCode
from app.ingestion.parsers.base import ParseLimits
from app.ingestion.subprocess_runner import _minimal_subprocess_env, parse_file_isolated

_BACKEND = Path(__file__).resolve().parents[1]


def _pid_exists(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


@contextlib.contextmanager
def observe_parser_child(root: Path, *, hang: bool = False, crash: bool = False) -> Iterator[Path]:
    """Observe the real child via Python's test-only startup path, then restore env.

    The profile callback runs after production _apply_resource_limits and MIME
    validation, on entry to the real TextDocumentParser.parse function. It does
    not replace any callable, subprocess primitive, or resource-limit operation.
    """
    hook_dir = root / "hook"
    hook_dir.mkdir(parents=True)
    observation = root / "child.json"
    (hook_dir / "sitecustomize.py").write_text(
        "import json, os, resource, signal, sys\n"
        "def observe(frame, event, arg):\n"
        "    if (event == 'call' and frame.f_code.co_name == 'parse'\n"
        "        and frame.f_code.co_filename.endswith('/app/ingestion/parsers/text.py')):\n"
        "        sys.setprofile(None)\n"
        "        evidence = {'pid': os.getpid(), 'platform': sys.platform,\n"
        "            'parser_file': frame.f_code.co_filename,\n"
        "            'rlimit_as': list(resource.getrlimit(resource.RLIMIT_AS)),\n"
        "            'rlimit_cpu': list(resource.getrlimit(resource.RLIMIT_CPU))}\n"
        f"        with open({str(observation)!r}, 'w') as out:\n"
        "            json.dump(evidence, out)\n"
        + ("        os.kill(os.getpid(), signal.SIGSTOP)\n" if hang else "")
        + ("        os.kill(os.getpid(), signal.SIGKILL)\n" if crash else "")
        + "sys.setprofile(observe)\n",
        encoding="utf-8",
    )
    previous = os.environ.get("PYTHONPATH")
    os.environ["PYTHONPATH"] = str(hook_dir)
    try:
        yield observation
    finally:
        if previous is None:
            os.environ.pop("PYTHONPATH", None)
        else:
            os.environ["PYTHONPATH"] = previous
        # Cleanup also runs if a containment assertion fails, so probes cannot
        # leave stopped children behind. Successful probes assert absence first.
        if observation.exists():
            pid = int(json.loads(observation.read_text())["pid"])
            if _pid_exists(pid):
                os.kill(pid, signal.SIGKILL)
                with contextlib.suppress(ChildProcessError):
                    os.waitpid(pid, 0)


def _assert_child_gone(observation: Path) -> dict[str, Any]:
    assert observation.is_file(), "Real parser entry was never observed"
    child: dict[str, Any] = json.loads(observation.read_text())
    assert child["pid"] != os.getpid()
    assert not _pid_exists(child["pid"]), "Parser child remains alive or unreaped"
    child["absent_after_runner_return"] = True
    return child


def _assert_recovery(root: Path) -> None:
    healthy = root / "recovery.txt"
    healthy.write_text("parent and next parser remain usable", encoding="utf-8")
    parsed = parse_file_isolated(healthy, timeout_seconds=10, max_memory_mb=512)
    assert parsed.blocks[0].text == "parent and next parser remain usable"


def probe_timeout(root: Path) -> dict[str, Any]:
    """Catch removal/breakage of the runner's timeout and child kill/reap behavior."""
    sample = root / "timeout.txt"
    sample.write_text("valid UTF-8 parser timeout fixture", encoding="utf-8")
    start = time.monotonic()
    with observe_parser_child(root, hang=True) as observation:
        try:
            parse_file_isolated(sample, timeout_seconds=2, max_memory_mb=128)
        except IngestionError as exc:
            assert exc.ingestion_code == IngestionErrorCode.PARSE_TIMEOUT
            assert exc.status_code == 422
            assert exc.is_retriable is False
            assert isinstance(exc.__cause__, subprocess.TimeoutExpired)
            error = exc.ingestion_code.value
        else:
            raise AssertionError("Stopped parser must time out")
        elapsed = time.monotonic() - start
        assert 1.5 <= elapsed < 10
        child = _assert_child_gone(observation)
    _assert_recovery(root)
    return {
        "status": "PASS",
        "error_code": error,
        "http_status": 422,
        "is_retriable": False,
        "elapsed_seconds": round(elapsed, 3),
        "timeout_seconds": 2,
        "child": child,
        "mechanism": "test-only SIGSTOP at real parser entry; real OS kill and reap",
        "recovery_parse": "PASS",
    }


def probe_memory(root: Path) -> dict[str, Any]:
    """Catch an absent/ineffective Linux RLIMIT_AS or unsafe MemoryError handling."""
    if not sys.platform.startswith("linux"):
        return {"status": "SKIP", "reason": "Production RLIMIT_AS is Linux-only"}
    sample = root / "many-blocks.txt"
    # 2.4 MB, valid UTF-8, under both production upload and extracted-text caps.
    # The object overhead of 200k ParsedBlock/Locator pairs exceeds 128 MiB.
    content = b"acceptance\n\n" * 200_000
    sample.write_bytes(content)
    start = time.monotonic()
    with observe_parser_child(root) as observation:
        try:
            parse_file_isolated(sample, timeout_seconds=30, max_memory_mb=128)
        except IngestionError as exc:
            assert exc.ingestion_code == IngestionErrorCode.PARSE_FAILED
            assert exc.status_code == 422
            assert exc.is_retriable is False
            message = exc.message
        else:
            raise AssertionError("Many-block parser must exhaust its 128 MiB address space")
        elapsed = time.monotonic() - start
        child = _assert_child_gone(observation)
        assert child["platform"].startswith("linux")
        assert child["rlimit_as"] == [134_217_728, 134_217_728]
        assert child["rlimit_cpu"] == [30, 30]

    # Under severe pressure even the child's error envelope may fail allocation;
    # production correctly maps its empty output to safe PARSE_FAILED. Repeat
    # the exact child entry point to preserve its stderr as independent evidence
    # of actual exhaustion, rather than inferring OOM from PARSE_FAILED alone.
    payload = {
        **asdict(ParseLimits()),
        "path": str(sample.resolve()),
        "original_filename": sample.name,
        "max_memory_mb": 128,
        "timeout_seconds": 30,
    }
    raw_root = root / "raw-child"
    with observe_parser_child(raw_root) as raw_observation:
        raw = subprocess.run(
            [sys.executable, "-m", "app.ingestion.subprocess_runner"],
            input=json.dumps(payload).encode(),
            capture_output=True,
            timeout=30,
            env=_minimal_subprocess_env(),
            check=False,
        )
        assert raw.returncode != 0
        assert b"MemoryError" in raw.stderr + raw.stdout
        raw_child = _assert_child_gone(raw_observation)
        assert raw_child["rlimit_as"] == [134_217_728, 134_217_728]
    _assert_recovery(root)
    return {
        "status": "PASS",
        "error_code": "PARSE_FAILED",
        "http_status": 422,
        "is_retriable": False,
        "error_message": message,
        "elapsed_seconds": round(elapsed, 3),
        "child": child,
        "independent_child_diagnostic": {
            "returncode": raw.returncode,
            "stdout_bytes": len(raw.stdout),
            "stderr": raw.stderr.decode(errors="replace"),
            "child": raw_child,
        },
        "fixture_bytes": len(content),
        "fixture_sha256": hashlib.sha256(content).hexdigest(),
        "mechanism": "unmodified text parser; natural block allocation; Linux RLIMIT_AS",
        "allocation_fault_injection": False,
        "recovery_parse": "PASS",
    }


def run_probes() -> dict[str, Any]:
    results: dict[str, Any] = {
        "measured_at_utc": datetime.now(UTC).isoformat(),
        "platform": platform.platform(),
        "sys_platform": sys.platform,
        "python": sys.version,
        "dependencies": {p: version(p) for p in ("pydantic", "python-docx", "pypdf", "lxml")},
        "production_sha256": {
            str(path.relative_to(_BACKEND)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (
                _BACKEND / "app/ingestion/subprocess_runner.py",
                _BACKEND / "app/ingestion/parsers/text.py",
                _BACKEND / "app/ingestion/validation.py",
            )
        },
        "probes": {},
    }
    with tempfile.TemporaryDirectory(prefix="eka_parser_acceptance_") as temporary:
        for name, probe in (("timeout", probe_timeout), ("memory", probe_memory)):
            root = Path(temporary) / name
            root.mkdir()
            results["probes"][name] = probe(root)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = run_probes()
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(report, indent=2, ensure_ascii=False))
