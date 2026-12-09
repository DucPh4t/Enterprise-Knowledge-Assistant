"""Real process acceptance for A04-10; no mocked subprocess or resource calls."""

import sys
from pathlib import Path

import pytest

from tests.parser_acceptance import probe_memory, probe_timeout


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX child signal probe")
def test_real_parser_timeout_kills_and_reaps_child_then_recovers(tmp_path: Path) -> None:
    assert probe_timeout(tmp_path)["status"] == "PASS"


@pytest.mark.skipif(not sys.platform.startswith("linux"), reason="Linux RLIMIT_AS required")
def test_real_parser_memory_exhaustion_is_contained_then_recovers(tmp_path: Path) -> None:
    assert probe_memory(tmp_path)["status"] == "PASS"
