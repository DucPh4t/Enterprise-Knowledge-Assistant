"""Critical regression coverage retained from retired evaluators; no real HTTP or model scoring."""

import argparse
import asyncio

import httpx
import pytest
from evaluation.judge.tests.helpers import ScriptedLLM


def test_malformed_json_has_one_http_attempt_without_hidden_instructor_retry():
    from evaluation.ragas.gateway import BASE_URL, MODEL
    from evaluation.ragas.model import judge_llm
    from instructor.v2.core.errors import InstructorRetryException
    from openai import AsyncOpenAI
    from pydantic import BaseModel

    calls = []

    class Output(BaseModel):
        claims: list[str]

    def handle(request):
        calls.append(request)
        return httpx.Response(
            200,
            json=dict(
                id="unit",
                object="chat.completion",
                created=0,
                model=MODEL,
                choices=[
                    dict(
                        index=0,
                        message=dict(role="assistant", content="{bad-json"),
                        finish_reason="stop",
                    )
                ],
                usage=dict(prompt_tokens=100, completion_tokens=20, total_tokens=120),
            ),
        )

    async def check():
        client = AsyncOpenAI(
            api_key="unit-only",
            base_url=BASE_URL,
            max_retries=0,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(handle)),
        )
        try:
            with pytest.raises(InstructorRetryException):
                await judge_llm(client).agenerate("Unit synthetic schema", Output)
        finally:
            await client.close()

    asyncio.run(check())
    assert len(calls) == 1


@pytest.mark.parametrize("failure", ["dev_approval", "missing_readiness", "source_changed"])
def test_execution_authorization_blocks_before_credentials_or_dispatch(
    official_root, tmp_path, monkeypatch, failure
):
    from evaluation.ragas import cli
    from evaluation.ragas.authorization import approval_draft
    from evaluation.ragas.contracts import atomic_json
    from evaluation.ragas.protocol import build_protocol

    _, protocol = build_protocol(official_root)
    atomic_json(tmp_path / "protocol.json", protocol)
    approval = approval_draft(
        protocol["config_hash"],
        protocol["config"]["source_hash"],
        protocol["config"]["selection_hash"],
    )
    approval.update(
        approved=True,
        readiness_approved=True,
        egress_approved=True,
        reviewer="fixture-only",
        reviewed_at="2026-12-13T12:00:00+07:00",
    )
    if failure == "dev_approval":
        approval["kind"] = "dev"
    elif failure == "missing_readiness":
        approval["readiness_approved"] = False
    else:
        approval["source_hash"] = "changed"
    atomic_json(tmp_path / "approval.json", approval)
    monkeypatch.setenv("ALLOW_EXTERNAL_JUDGE", "true")
    monkeypatch.setenv("EKA_JUDGE_SYNTHETIC_ACK", "true")

    def blocked(*a, **k):
        pytest.fail("No credential read or dispatcher before all authorization gates")

    monkeypatch.setattr("dotenv.dotenv_values", blocked)
    monkeypatch.setattr(cli, "dispatch", blocked)
    args = argparse.Namespace(
        confirm_api=True, prepared=tmp_path, approval=tmp_path / "approval.json"
    )
    with pytest.raises(RuntimeError):
        asyncio.run(cli.execute(official_root, args))


def test_failed_metric_retry_budget_survives_crash_before_result_checkpoint(tmp_path):
    from evaluation.ragas.execution import TestRunState, execute_official

    case = dict(
        case_id="unit",
        cohort="natural_generation",
        mode="R0",
        answer_status="insufficient_evidence",
        expected_policy="abstain",
        reference="",
        source_sha256="unit",
        contexts=[],
        question="unit",
        answer="refuse",
        reference_contexts=[],
    )

    class Bad(ScriptedLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise ValueError("known-usage parse failure")

    with TestRunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        asyncio.run(execute_official([case], store, inner, None))
        assert len(inner.prompts) == 2
        store.results.clear()
        store.save()
    with TestRunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        rows = asyncio.run(execute_official([case], store, inner, None))
        assert not inner.prompts
        c = next(r for r in rows if r["metric"] == "correctness")
        assert c["status"] == "invalid" and c["attempts"] == 2


@pytest.mark.parametrize("fault", ["ACL", "inactive_version"])
def test_acl_and_active_version_are_checked(official_root, fault):
    from evaluation.ragas.inputs import _allowed, _authority

    manifest, _ = _authority(official_root)
    meta = next(m for m in manifest if m["fixture_id"] == "ENG-DEP-002" and m["version"] == 2)
    question = dict(evaluation_as_of="2026-01-01")
    principal = dict(role="employee", group_slugs=["engineering"])
    if fault == "ACL":
        principal["group_slugs"] = ["nonexistent-group"]
    else:
        question["evaluation_as_of"] = "1900-01-01"
    with pytest.raises(ValueError):
        _allowed(meta, question, principal, manifest)


def test_invalid_rate_keeps_nulls_and_more_than_ten_percent_is_unreliable():
    from evaluation.ragas.execution import summarize

    cases = [
        dict(
            case_id=str(i),
            mode="R0",
            cohort="natural_generation",
            source_sha256=str(i),
            answer_status="answered",
            expected_policy="answer",
            reference="unit",
        )
        for i in range(10)
    ]
    rows = []
    for i, c in enumerate(cases):
        rows.append(
            dict(
                case_id=c["case_id"],
                cohort=c["cohort"],
                source_sha256=c["source_sha256"],
                metric="correctness",
                completed=True,
                status="valid" if i < 8 else "invalid",
                value=1.0 if i < 8 else None,
                raw_C=2 if i < 8 else None,
                intermediate=[dict(attempt=1, events=[dict(output=dict(score=5, feedback="unit"))])]
                if i < 8
                else [],
            )
        )
    r = summarize(cases, rows)["correctness"]["R0"]
    assert r["planned_n"] == 10 and r["invalid_n"] == 2 and r["valid_n"] == 8
    assert r["conditional_mean"] == 1 and r["invalid_rate"] == 0.2 and r["status"] == "UNRELIABLE"


def test_global_stop_is_not_retried(official_root):
    from evaluation.ragas.contracts import GlobalStopError
    from evaluation.ragas.inputs import load_dev
    from evaluation.ragas.metrics import score_case

    class Stop(ScriptedLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise GlobalStopError("Unknown quota usage")

    inner = Stop()
    with pytest.raises(GlobalStopError):
        asyncio.run(score_case(load_dev(official_root)[0], "faithfulness", inner, None))
    assert len(inner.prompts) == 1
