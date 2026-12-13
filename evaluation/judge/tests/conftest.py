import shutil
import socket
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def blocked(*a, **k):
        raise AssertionError("Offline regression: real model/network dispatch forbidden")

    monkeypatch.setattr(socket.socket, "connect", blocked)
    monkeypatch.setattr(socket, "create_connection", blocked)


@pytest.fixture(scope="session")
def standalone_root(tmp_path_factory):
    root = tmp_path_factory.mktemp("tracked-official-only")
    for rel in ("docs/results/ragas", "data/benchmark"):
        shutil.copytree(ROOT / rel, root / rel)
    for rel in (
        "data/synthetic/corpus.lock.json",
        "docs/results/phase7-artifacts-manifest.json",
        "docs/archive/phase7-history-manifest.json",
    ):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, root / rel)
    return root


@pytest.fixture(scope="session")
def official_root(standalone_root):
    return standalone_root
