import shutil
import sys
import tarfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))


@pytest.fixture(scope="session")
def v2_root(tmp_path_factory):
    root = Path(__file__).resolve().parents[3]
    target = tmp_path_factory.mktemp("v2-frozen")
    for name in [
        "docs/results/phase7-review-bundle.tar.gz",
        "docs/results/phase7-a07-supplement-bundle.tar.gz",
        "docs/results/ragas/dev-calibration-bundle.tar.gz",
    ]:
        with tarfile.open(root / name) as archive:
            archive.extractall(target, filter="data")
    shutil.copytree(root / "data/benchmark", target / "data/benchmark", dirs_exist_ok=True)
    (target / "data/synthetic").mkdir(exist_ok=True)
    shutil.copy2(
        root / "data/synthetic/corpus.lock.json", target / "data/synthetic/corpus.lock.json"
    )
    (target / "docs/results/ragas/v2").mkdir(parents=True, exist_ok=True)
    shutil.copy2(
        root / "docs/results/ragas/v2/controls.proposed.jsonl",
        target / "docs/results/ragas/v2/controls.proposed.jsonl",
    )
    shutil.copy2(
        root / "docs/results/ragas/dev-calibration-manifest.json",
        target / "docs/results/ragas/dev-calibration-manifest.json",
    )
    return target
