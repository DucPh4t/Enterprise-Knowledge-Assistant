"""Synthetic-only HTTP E2E. No frozen TEST output is scored by these tests."""

import asyncio
import json

import httpx
import pytest


def unit_approval():
    from evaluation.ragas.authorization import approval_draft

    a = approval_draft("unit-execution", "unit-sources", "unit-selection")
    a.update(
        approved=True,
        readiness_approved=True,
        egress_approved=True,
        reviewer="fixture-only-not-real-API-consent",
        reviewed_at="2026-12-13T12:00:00+07:00",
    )
    return a


def unit_cases():
    base = {
        "case_id": "UNIT-1",
        "question_id": "unit-q",
        "family": "unit-family",
        "cohort": "natural_generation",
        "mode": "R0",
        "split": "test",
        "question": "Synthetic fixture: which number?",
        "answer": "probe",
        "reference": "probe",
        "answer_status": "answered",
        "expected_policy": "answer",
        "contexts": ["probe"],
        "reference_contexts": ["probe"],
        "source_sha256": "unit-source-1",
    }
    return [
        base,
        {
            **base,
            "case_id": "UNIT-2",
            "source_sha256": "unit-source-2",
            "mode": "R3",
            "answer_status": "insufficient_evidence",
            "expected_policy": "abstain",
            "reference": "",
        },
        {
            **base,
            "case_id": "UNIT-3",
            "source_sha256": "unit-source-3",
            "mode": "R3",
            "answer_status": "insufficient_evidence",
        },
    ]


def completion(body, model="gpt-6-luna"):
    return httpx.Response(
        200,
        json={
            "id": "unit",
            "object": "chat.completion",
            "created": 0,
            "model": model,
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": json.dumps(body)},
                    "finish_reason": "stop",
                }
            ],
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 20,
                "total_tokens": 120,
            },
        },
    )


def test_synthetic_http_e2e_authorized_three_metrics_resume_and_ledger(tmp_path, monkeypatch):
    from evaluation.ragas.cli import dispatch

    monkeypatch.setattr("evaluation.ragas.cli.load_test_human", lambda root: {})
    monkeypatch.setattr(
        "evaluation.ragas.cli.code_provenance",
        lambda: {"code_commit": "synthetic-fixture", "git_dirty": False},
    )
    from evaluation.ragas.contracts import atomic_json

    protocol = {
        "config_hash": "unit-execution",
        "config": {"source_hash": "unit-sources", "selection_hash": "unit-selection"},
    }
    approval = unit_approval()
    # Explicit synthetic fixture DEV ledger stubs; not copied into real accounting.
    for name in ("ragas-dev-v2-001", "ragas-dev-v2-luna-001"):
        atomic_json(
            tmp_path / "runs/phase7_ragas_v2/scopes" / (name + ".json"),
            {"attempts": [], "input_units": 0, "output_units": 0},
        )
    bodies = [
        {"statements": ["probe"]},
        {"statements": [{"statement": "probe", "reason": "unit", "verdict": 1}]},
        {"classifications": [{"statement": "probe", "reason": "unit", "attributed": 1}]},
        {"score": 5, "feedback": "unit"},
        {"score": 5, "feedback": "unit"},
        {"classifications": [{"statement": "probe", "reason": "unit", "attributed": 0}]},
        {"score": 1, "feedback": "unit"},
    ]
    seen = []

    def handle(request):
        assert str(request.url) == "http://127.0.0.1:20128/v1/chat/completions"
        payload = json.loads(request.content)
        assert payload["model"] == "cx/gpt-6-luna" and payload["temperature"] == 0
        assert payload["top_p"] == 0.1 and payload["seed"] == 42 and payload["max_tokens"] == 2048
        body = bodies[len(seen)]
        seen.append(payload)
        return completion(body)

    monkeypatch.setattr(httpx, "AsyncHTTPTransport", lambda **k: httpx.MockTransport(handle))
    for _ in range(2):
        asyncio.run(
            dispatch(
                tmp_path,
                unit_cases(),
                protocol,
                approval,
                "unit-credential-never-logged",
            )
        )
    directory = tmp_path / "runs/phase7_ragas_test/phase7_ragas_test_luna_001"
    rows = json.loads((directory / "results.json").read_text())
    assert len(seen) == 7 and len(rows) == 9
    assert {r["metric"] for r in rows} == {
        "faithfulness",
        "context_recall",
        "correctness",
    }
    summary = json.loads((directory / "metrics.json").read_text())
    assert summary["faithfulness"]["R3"]["noncomparable_n"] == 2
    assert summary["correctness"]["R3"]["conditional_mean"] == 0.5
    ledger = json.loads((directory / "quota_snapshot.json").read_text())
    assert len(ledger["attempts"]) == 7 and ledger["output_units"] == 140
    assert "unit-credential-never-logged" not in (directory / "judge_traces.jsonl").read_text()
    assert ledger["max_requests"] == 720
    scope = tmp_path / "runs/phase7_ragas_test/scopes/ragas-test-luna-001.json"
    original_scope = scope.read_bytes()
    changed_scope = json.loads(original_scope)
    changed_scope["output_units"] = 0
    scope.write_text(json.dumps(changed_scope))
    with pytest.raises(RuntimeError, match="accounting"):
        asyncio.run(dispatch(tmp_path, unit_cases(), protocol, approval, "unit"))
    scope.write_bytes(original_scope)
    # Corrupting a raw trace cannot be hidden by the completed-result cache.
    with (directory / "judge_traces.jsonl").open("a") as f:
        f.write("{}\n")
    with pytest.raises(RuntimeError, match="integrity"):
        asyncio.run(dispatch(tmp_path, unit_cases(), protocol, approval, "unit"))


def test_test_scope_quota_cap_cannot_reset_with_resume_or_new_run(tmp_path):
    from evaluation.ragas.budget import ScopeQuota

    a = unit_approval()
    with ScopeQuota(tmp_path / "scope.json", a, "unit-execution", kind="test") as q:
        q.bind_run("original")
        for _ in range(720):
            q.begin({"max_tokens": 2048, "messages": []})
            q.finish({"usage": {"prompt_tokens": 0, "completion_tokens": 0}})
    with ScopeQuota(tmp_path / "scope.json", a, "unit-execution", kind="test") as q:
        with pytest.raises(RuntimeError):
            q.bind_run("new-run")
        with pytest.raises(RuntimeError):
            q.begin({"max_tokens": 2048, "messages": []})
    with pytest.raises(RuntimeError):
        ScopeQuota(
            tmp_path / "scope.json",
            {**a, "caps": {**a["caps"], "requests": 721}},
            "unit-execution",
            kind="test",
        )


@pytest.mark.parametrize("dimension", ["input", "output", "unknown"])
def test_test_scope_reservations_stop_before_next_request(tmp_path, dimension):
    from evaluation.ragas.budget import ScopeQuota

    a = unit_approval()
    with ScopeQuota(tmp_path / "scope.json", a, "unit-execution", kind="test") as q:
        if dimension == "input":
            with pytest.raises(RuntimeError):
                q.begin({"max_tokens": 2048, "messages": [{"content": "x" * 8900001}]})
            assert not q.attempts
        elif dimension == "output":
            q.begin({"max_tokens": 1474560, "messages": []})
            q.finish(None)
            with pytest.raises(RuntimeError):
                q.begin({"max_tokens": 2048, "messages": []})
            assert q.output_units == 1474560
        else:
            q.begin({"max_tokens": 2048, "messages": []})
            q.finish(None)
            with pytest.raises(RuntimeError):
                q.assert_safe()
    with pytest.raises(RuntimeError):
        ScopeQuota(tmp_path / "scope.json", a, "unit-execution", kind="test")


def test_schema_retry_budget_and_failed_attempts_survive_resume(tmp_path):
    from evaluation.judge.tests.helpers import ScriptedLLM
    from evaluation.ragas.execution import TestRunState, execute_official

    class Bad(ScriptedLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise ValueError("known-usage unit malformed schema")

    case = unit_cases()[1]  # Only correctness eligible; exactly two whole-metric attempts.
    with TestRunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        rows = asyncio.run(execute_official([case], store, inner, None))
        assert len(inner.prompts) == 2
        assert next(r for r in rows if r["metric"] == "correctness")["status"] == "invalid"
    with TestRunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        asyncio.run(execute_official([case], store, inner, None))
        assert not inner.prompts


def test_test_cancelled_request_leaves_pending_and_blocks_resume(tmp_path):
    from evaluation.judge.tests.helpers import ScriptedLLM
    from evaluation.ragas.execution import TestRunState, execute_official

    class Cancelled(ScriptedLLM):
        async def agenerate(self, *a, **k):
            raise asyncio.CancelledError()

    with (
        TestRunState(tmp_path / "run", "cfg") as store,
        pytest.raises(asyncio.CancelledError),
    ):
        asyncio.run(execute_official(unit_cases()[:1], store, Cancelled(), None))
    with pytest.raises(RuntimeError, match="unresolved"):
        TestRunState(tmp_path / "run", "cfg")
