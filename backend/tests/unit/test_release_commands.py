import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_release_commands_preserve_data_and_eval_is_report_only():
    content = (ROOT / "Makefile").read_text()
    for target in ("demo-up:", "demo-down:", "verify:", "eval:", "test-security:", "web:"):
        assert target in content
    assert "scripts/deploy_stack.py down" in content
    assert "--mode audit" in content.split("\neval:\n", 1)[1].split("\n\n", 1)[0]


def test_verify_report_does_not_silently_pass_blocked_or_skipped_gates():
    spec = importlib.util.spec_from_file_location(
        "verify_release", ROOT / "scripts/verify_release.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.release_status([{"id": "A08-1", "status": "PASS"}]) == "PASS"
    for status in ("BLOCKED", "NOT_RUN", "FAIL", "SKIPPED"):
        assert mod.release_status([{"id": "A08-1", "status": status}]) != "PASS"


def test_core_workflow_does_not_start_milvus_and_full_has_readiness_wait():
    core = (ROOT / ".github/workflows/ci.yml").read_text()
    full = (ROOT / ".github/workflows/full-integration.yml").read_text()
    assert "test-integration-core" in core
    assert "milvus.compose.yaml" not in core
    assert "workflow_dispatch" in full and "full-integration" in full
    assert "--wait-timeout 180" in full
    assert "pull_request_target" not in full
