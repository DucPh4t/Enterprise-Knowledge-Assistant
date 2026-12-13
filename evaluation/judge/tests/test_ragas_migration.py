"""No API or scoring experiment: migration/integrity and canonical records only."""

import importlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def test_pinned_history_inventory_records_every_original_protected_hash():
    mod = importlib.import_module("evaluation.ragas.history")
    verified = mod.history_manifest(ROOT)
    assert len(verified["protected282"]) == 282
    assert len(verified["files"]) == 627


def test_captured_official_test_recomputes_without_api(official_root):
    mod = importlib.import_module("evaluation.ragas.audit")
    result = mod.audit_official(official_root)
    assert result["status"] == "PASS"
    assert result["test"]["observations"] == 360
    assert result["test"]["valid"] == 284
    assert result["test"]["noncomparable"] == 76
    assert result["test"]["requests"] == 360
    assert result["test"]["retries"] == 0
    assert result["T8"] == "HUMAN_CONFIRMED"


def test_canonical_runtime_rejects_any_other_judge(tmp_path):
    mod = importlib.import_module("evaluation.ragas.gateway")
    quota = mod.QuotaLedger(
        tmp_path / "q.json",
        max_requests=1,
        max_input_units=10000,
        max_output_tokens=2048,
    )
    import httpx

    with pytest.raises(RuntimeError):
        mod.GuardedTransport(
            httpx.MockTransport(lambda request: pytest.fail("no dispatch")),
            quota,
            tmp_path / "trace",
            confirmed=True,
            allowed=True,
            model="unsupported-provider/model",
        )


def test_retired_entrypoints_and_packages_are_absent():
    assert not (ROOT / "evaluation/run_ragas_v2.py").exists()
    assert not (ROOT / "evaluation/run_ragas_test.py").exists()
    assert not (ROOT / "evaluation/ragas_v2").exists()
    assert not (ROOT / "evaluation/ragas_test").exists()
    assert not (ROOT / "evaluation/research_ragas_v2.py").exists()


def test_bad_migration_manifest_cannot_authorize_changed_frozen_data(tmp_path):
    mod = importlib.import_module("evaluation.ragas.history")
    with pytest.raises(RuntimeError):
        mod.verify_history(tmp_path)


@pytest.mark.parametrize(
    "relative",
    [
        "docs/results/ragas/dev/selection.json",
        "docs/results/ragas/dev/calibration-report.json",
        "docs/results/ragas/dev/labels.json",
        "docs/results/ragas/acceptance.json",
        "docs/results/ragas/sources/dev-annotations.jsonl.gz",
        "docs/results/ragas/sources/official-test-checkpoint.json.gz",
        "docs/results/ragas/sources/official-test-quota.json.gz",
        "data/benchmark/test/questions.jsonl",
    ],
)
def test_final_acceptance_audit_rejects_tampered_sources(official_root, relative):
    from evaluation.ragas.audit import audit_official

    path = official_root / relative
    original = path.read_bytes()
    try:
        path.write_bytes(original + b"\nCHANGED\n")
        with pytest.raises((RuntimeError, ValueError)):
            audit_official(official_root)
    finally:
        path.write_bytes(original)


def test_raw_provenance_cannot_be_changed_with_a_resealed_sibling_manifest(
    official_root,
):
    import gzip

    from evaluation.ragas.audit import audit_official
    from evaluation.ragas.contracts import sha

    run = official_root / "docs/results/ragas/sources"
    protocol = run / "official-test-protocol.json.gz"
    manifest = run / "official-test-raw-manifest.json.gz"
    before_protocol = protocol.read_bytes()
    before_manifest = manifest.read_bytes()
    try:
        value = json.loads(gzip.decompress(before_protocol))
        value["provenance"]["code_commit"] = "changed-but-self-consistent"
        protocol.write_bytes(gzip.compress(json.dumps(value).encode(), mtime=0))
        value = json.loads(gzip.decompress(before_manifest))
        value["files"]["protocol.json"] = sha(protocol)
        manifest.write_bytes(gzip.compress(json.dumps(value).encode(), mtime=0))
        with pytest.raises(RuntimeError, match=r"integrity|source"):
            audit_official(official_root)
    finally:
        protocol.write_bytes(before_protocol)
        manifest.write_bytes(before_manifest)


def test_llm_factory_rejects_nonofficial_model_before_client_access():
    from evaluation.ragas.contracts import GlobalStopError
    from evaluation.ragas.model import judge_llm

    class NotAClient:
        pass

    with pytest.raises(GlobalStopError):
        judge_llm(NotAClient(), model="unsupported-provider/model")


def test_historical_audit_missing_external_archive_is_explicit(tmp_path, monkeypatch):
    import shutil

    from evaluation.ragas import history

    path = tmp_path / history.MANIFEST
    path.parent.mkdir(parents=True)
    shutil.copy2(ROOT / history.MANIFEST, path)
    monkeypatch.setattr(history, "HISTORY", tmp_path / "absent-external-history.tar.gz")
    with pytest.raises(RuntimeError):
        history.verify_history(tmp_path)


def test_single_script_entrypoint_does_not_shadow_installed_ragas():
    import os
    import subprocess
    import sys

    result = subprocess.run(  # noqa: S603 - fixed local interpreter/script and --help only
        [sys.executable, str(ROOT / "evaluation/run_ragas.py"), "--help"],
        cwd=ROOT,
        env={**os.environ, "ALLOW_EXTERNAL_JUDGE": "false", "ALLOW_EXTERNAL_LLM": "false"},
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "audit-history" in result.stdout
    assert "--mode" in result.stdout
