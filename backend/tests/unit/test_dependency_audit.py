"""Fail closed on incomplete audit coverage; CPU normalization changes lookup only."""

import copy
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def module():
    spec = importlib.util.spec_from_file_location(
        "dependency_audit", ROOT / "scripts/phase8/dependency_audit.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lock():
    return {
        "package": [
            {
                "name": "torch",
                "version": "2.15.0+cpu",
                "source": {"registry": "https://download.pytorch.org/whl/cpu"},
                "wheels": [
                    {
                        "url": "https://download.pytorch.org/whl/cpu/torch-test.whl",
                        "hash": "sha256:" + "a" * 64,
                    }
                ],
            },
            {
                "name": "torch",
                "version": "2.15.0",
                "source": {"registry": "https://pypi.org/simple"},
            },
        ]
    }


@pytest.mark.parametrize(
    "host", ["https://download.pytorch.org", "https://download-r2.pytorch.org"]
)
def test_cpu_advisory_lookup_binds_official_locked_build_and_preserves_all_packages(host):
    raw = (
        'torch==2.15.0+cpu ; sys_platform == "linux"\n'
        'torch==2.15.0 ; sys_platform != "linux"\n'
        "httpx==0.29.0\n"
    )
    data = lock()
    data["package"][0]["wheels"][0]["url"] = host + "/whl/cpu/torch-test.whl"
    prepared, proof = module().prepare(raw, data, environment={"sys_platform": "linux"})
    assert set(prepared.splitlines()) == {"torch==2.15.0", "httpx==0.29.0"}
    assert proof["normalizations"] == [
        {
            "name": "torch",
            "installed_version": "2.15.0+cpu",
            "advisory_version": "2.15.0",
            "registry": "https://download.pytorch.org/whl/cpu",
        }
    ]
    assert proof["installation_changed"] is False


@pytest.mark.parametrize("mutation", ["registry", "wheel", "hash", "public_version"])
def test_cpu_lookup_refuses_unverified_source_or_unbound_public_version(mutation):
    data = lock()
    if mutation == "registry":
        data["package"][0]["source"]["registry"] = "https://example.invalid"
    if mutation == "wheel":
        data["package"][0]["wheels"][0]["url"] = "https://example.invalid/torch.whl"
    if mutation == "hash":
        data["package"][0]["wheels"][0]["hash"] = "missing"
    if mutation == "public_version":
        data["package"].pop()
    with pytest.raises(ValueError):
        module().prepare("torch==2.15.0+cpu\n", data)


@pytest.mark.parametrize(
    "raw",
    [
        "torch==2.15.0+unreviewed",
        "other==1.0+cpu",
        "torch>=2.15.0",
        "torch==2.*",
        "other @ https://example.invalid/file.whl",
    ],
)
def test_unreviewed_builds_unpinned_or_direct_urls_cannot_silently_pass(raw):
    with pytest.raises(ValueError):
        module().prepare(raw, lock())


def test_complete_report_requires_all_exact_expected_packages_and_zero_vulnerabilities():
    report = {
        "dependencies": [
            {"name": "torch", "version": "2.15.0", "vulns": []},
            {"name": "httpx", "version": "0.29.0", "vulns": []},
        ]
    }
    result = module().verify(report, "torch==2.15.0\nhttpx==0.29.0\n")
    assert result == {
        "status": "PASS",
        "audited_packages": 2,
        "vulnerabilities": 0,
        "skipped_packages": 0,
    }
    for change in (
        "skip",
        "missing",
        "vulnerability",
        "ignored",
        "wrong_version",
        "duplicate",
        "schema",
    ):
        bad = copy.deepcopy(report)
        if change == "skip":
            bad["dependencies"][0] = {"name": "torch", "skip_reason": "not found"}
        if change == "missing":
            bad["dependencies"].pop()
        if change == "vulnerability":
            bad["dependencies"][0]["vulns"] = [{"id": "TEST-CVE"}]
        if change == "ignored":
            bad["dependencies"][0]["ignored_vulns"] = [{"id": "TEST-CVE"}]
        if change == "wrong_version":
            bad["dependencies"][0]["version"] = "1.0"
        if change == "duplicate":
            bad["dependencies"].append(bad["dependencies"][0])
        if change == "schema":
            del bad["dependencies"][0]["vulns"]
        with pytest.raises(ValueError):
            module().verify(bad, "torch==2.15.0\nhttpx==0.29.0\n")


def test_cli_rejects_skipped_report_without_writing_acceptance(tmp_path):
    import json
    import subprocess
    import sys

    requirements = tmp_path / "requirements.txt"
    requirements.write_text("torch==2.15.0\n")
    report = tmp_path / "audit.json"
    report.write_text(
        json.dumps({"dependencies": [{"name": "torch", "skip_reason": "not audited"}]})
    )
    output = tmp_path / "acceptance.json"
    result = subprocess.run(  # noqa: S603 - fixed script/interpreter, test-owned paths
        [
            sys.executable,
            str(ROOT / "scripts/phase8/dependency_audit.py"),
            "verify",
            "--requirements",
            str(requirements),
            "--report",
            str(report),
            "--output",
            str(output),
        ],
        capture_output=True,
        check=False,
    )
    assert result.returncode != 0 and not output.exists()
