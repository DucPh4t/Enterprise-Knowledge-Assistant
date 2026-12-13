import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def module():
    spec = importlib.util.spec_from_file_location(
        "audit_live", ROOT / "scripts/phase8/audit_live_results.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_full_stack_windows_reject_partial_cohorts_and_unaligned_peak_sums():
    mod = module()
    names = {"a", "b"}
    rows = [
        {
            "sample": 1,
            "name": "a",
            "epoch": 1,
            "sampling_seconds": 0.1,
            "memory_bytes": 100,
            "cpu_percent": 1,
        },
        {
            "sample": 1,
            "name": "b",
            "epoch": 1,
            "sampling_seconds": 0.1,
            "memory_bytes": 200,
            "cpu_percent": 2,
        },
        {
            "sample": 2,
            "name": "a",
            "epoch": 2,
            "sampling_seconds": 0.1,
            "memory_bytes": 200,
            "cpu_percent": 3,
        },
        {
            "sample": 2,
            "name": "b",
            "epoch": 2,
            "sampling_seconds": 0.1,
            "memory_bytes": 50,
            "cpu_percent": 4,
        },
        {
            "sample": 3,
            "name": "a",
            "epoch": 3,
            "sampling_seconds": 0.1,
            "memory_bytes": 9999,
            "cpu_percent": 99,
        },
    ]
    result = mod.window(rows, names, start=0, end=4)
    assert result["full_cohort_samples"] == 2
    assert result["excluded_partial_samples"] == 1
    assert result["sampled_stack_peak_memory_bytes"] == 300
    assert result["cpu_mean_percent_one_core_100"] == 5
    with pytest.raises(ValueError):
        mod.window(rows, names, start=20, end=30)


def test_captured_artifact_tampering_and_replaced_manifest_fail(tmp_path):
    import hashlib
    import json

    p = tmp_path / "evidence"
    p.mkdir()
    (p / "probe.json").write_text("{}")
    manifest = {"files": {"probe.json": {"sha256": hashlib.sha256(b"{}").hexdigest(), "bytes": 2}}}
    (tmp_path / "evidence-manifest.json").write_text(json.dumps(manifest))
    assert module().verify_manifest(tmp_path) == 1
    (p / "probe.json").write_text('{"tampered":true}')
    with pytest.raises(ValueError):
        module().verify_manifest(tmp_path)
    manifest["files"]["../outside"] = {"sha256": "a" * 64, "bytes": 1}
    (tmp_path / "evidence-manifest.json").write_text(json.dumps(manifest))
    with pytest.raises(ValueError):
        module().verify_manifest(tmp_path)


@pytest.mark.parametrize("mutation", ["citation", "scope", "closed", "model"])
def test_hash_inventory_alone_cannot_make_semantically_wrong_capture_pass(tmp_path, mutation):
    import hashlib
    import json
    import shutil

    source = ROOT / "docs/results/phase8/live"
    shutil.copytree(source / "evidence", tmp_path / "evidence")
    shutil.copy2(source / "evidence-manifest.json", tmp_path / "evidence-manifest.json")
    name = {
        "citation": "answerable.json",
        "scope": "state-ledger.json",
        "closed": "closed-egress.json",
        "model": "state-attempt-2.json",
    }[mutation]
    path = tmp_path / "evidence" / name
    data = json.loads(path.read_text())
    if mutation == "citation":
        data["citations"][0]["document_id"] = "unauthorized-document"
    if mutation == "scope":
        data["approved_max_all_deepseek_http_attempts"] = 999
    if mutation == "closed":
        data["after_ledger"]["attempts"].append({"operation": "POST"})
    if mutation == "model":
        data["request_payload"]["model"] = "unapproved-model"
    path.write_text(json.dumps(data))
    manifest = json.loads((tmp_path / "evidence-manifest.json").read_text())
    manifest["files"][name] = {
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "bytes": path.stat().st_size,
    }
    (tmp_path / "evidence-manifest.json").write_text(json.dumps(manifest))
    assert module().verify_manifest(tmp_path) > 0
    with pytest.raises(ValueError):
        module().audit(tmp_path)
