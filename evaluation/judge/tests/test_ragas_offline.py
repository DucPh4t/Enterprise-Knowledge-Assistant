"""Exercise shipped Ragas pipelines and OpenAI serialization without network/model calls."""

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import get_args

os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from ragas.llms.base import InstructorBaseRagasLLM

from evaluation.run_ragas import config_and_hash, dry_estimate, judge_llm, metrics_for


class ScriptedLLM(InstructorBaseRagasLLM):
    def generate(self, prompt, response_model):
        raise AssertionError("sync dispatch not expected")

    async def agenerate(self, prompt, response_model):
        fields = response_model.model_fields
        if "claims" in fields:
            return response_model(claims=["The policy allows 12 days."])
        if get_args(fields["statements"].annotation) == (str,):
            return response_model(statements=["The policy allows 12 days."])
        return response_model(
            statements=[
                dict(
                    statement="The policy allows 12 days.",
                    reason="source supports it",
                    verdict=1,
                )
            ]
        )


def test_real_ragas_metrics_have_expected_scores_and_config_hash():
    async def check():
        metrics = metrics_for(ScriptedLLM())
        f = await metrics["faithfulness"].ascore(
            user_input="How many days?",
            response="12 days.",
            retrieved_contexts=["12 days."],
        )
        c = await metrics["factual_correctness"].ascore(response="12 days.", reference="12 days.")
        assert f.value == 1.0 and c.value == 1.0
        config, digest = config_and_hash()
        assert config["ragas_version"] == "0.4.4" and len(digest) == 64

    asyncio.run(check())


def test_dry_estimate_never_creates_network_client(monkeypatch):
    import httpx

    def blocked(*args, **kwargs):
        raise AssertionError("Dry run must not instantiate HTTP client")

    monkeypatch.setattr(httpx, "AsyncClient", blocked)
    samples = [
        dict(
            question="How many?",
            answer="12 days.",
            reference="12 days.",
            contexts=["12 days."],
            answer_status="answered",
            expected_policy="answer",
        )
    ]
    report = asyncio.run(dry_estimate(samples))
    assert report["traced_prompt_count"] == 6
    assert report["maximum_requests_one_metric_retry"] == 12


def test_openai_instructor_pipeline_is_guarded_and_has_no_hidden_sdk_retry(tmp_path):
    import httpx
    from openai import AsyncOpenAI

    from evaluation.ragas_gateway import BASE_URL, MODEL, GuardedTransport, QuotaLedger

    calls = []
    bodies = [
        {"statements": ["The policy allows 12 days."]},
        {
            "statements": [
                {
                    "statement": "The policy allows 12 days.",
                    "reason": "Supported",
                    "verdict": 1,
                }
            ]
        },
    ]

    def handle(request):
        calls.append(json.loads(request.content))
        body = bodies[len(calls) - 1]
        return httpx.Response(
            200,
            json=dict(
                id="mock",
                object="chat.completion",
                created=0,
                model=MODEL,
                choices=[
                    dict(
                        index=0,
                        message=dict(role="assistant", content=json.dumps(body)),
                        finish_reason="stop",
                    )
                ],
                usage=dict(prompt_tokens=100, completion_tokens=20, total_tokens=120),
            ),
        )

    async def check():
        quota = QuotaLedger(
            tmp_path / "quota.json",
            max_requests=2,
            max_input_units=100000,
            max_output_tokens=4096,
        )
        http = httpx.AsyncClient(
            transport=GuardedTransport(
                httpx.MockTransport(handle),
                quota,
                tmp_path / "traces.jsonl",
                confirmed=True,
                allowed=True,
            ),
            trust_env=False,
        )
        client = AsyncOpenAI(
            api_key="local-test-secret",
            base_url=BASE_URL,
            max_retries=0,
            http_client=http,
        )
        try:
            llm = judge_llm(client)
            score = await metrics_for(llm)["faithfulness"].ascore(
                user_input="How many?",
                response="12 days.",
                retrieved_contexts=["12 days."],
            )
            assert score.value == 1
        finally:
            await client.close()
        assert len(calls) == 2 and all(c["model"] == MODEL for c in calls)
        assert "local-test-secret" not in (tmp_path / "traces.jsonl").read_text()

    asyncio.run(check())


def test_malformed_json_has_one_http_attempt_without_hidden_instructor_retry():
    import httpx
    import pytest
    from instructor.v2.core.errors import InstructorRetryException
    from openai import AsyncOpenAI
    from pydantic import BaseModel

    from evaluation.ragas_gateway import BASE_URL, MODEL

    calls = []

    class Output(BaseModel):
        claims: list[str]

    def handle(request):
        calls.append(request)
        return httpx.Response(
            200,
            json=dict(
                id="mock",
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
            api_key="local-test-secret",
            base_url=BASE_URL,
            max_retries=0,
            http_client=httpx.AsyncClient(transport=httpx.MockTransport(handle)),
        )
        try:
            with pytest.raises(InstructorRetryException):
                await judge_llm(client).agenerate("Return claims.", Output)
        finally:
            await client.close()

    asyncio.run(check())
    assert len(calls) == 1, "Only the outer metric loop may retry; Instructor must not retry HTTP"
