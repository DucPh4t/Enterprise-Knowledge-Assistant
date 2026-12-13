"""The official evaluator must use tracked captures, not local history or ignored runtime files."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_official_calibration_and_test_audit_work_without_archive_or_local_runs(
    standalone_root, monkeypatch
):
    from evaluation.ragas import history

    monkeypatch.setattr(history, "HISTORY", standalone_root / "absent-any-name.tar.gz")
    from evaluation.ragas.audit import audit_official
    from evaluation.ragas.protocol import build_protocol

    assert not (standalone_root / "runs").exists()
    assert not (standalone_root / ".local").exists()
    assert not list(standalone_root.rglob("*.tar.gz"))
    cases, protocol = build_protocol(standalone_root)
    assert len(cases) == 120 and protocol["inventory"]["initial_requests"] == 360
    result = audit_official(standalone_root)
    assert result["status"] == "PASS" and result["T8"] == "HUMAN_CONFIRMED"
    assert result["test"]["requests"] == 360
    assert not (standalone_root / "runs").exists(), (
        "Read-only audit cannot reconstruct ignored state"
    )
