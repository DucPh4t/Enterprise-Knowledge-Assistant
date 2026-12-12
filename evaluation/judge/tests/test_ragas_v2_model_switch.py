import asyncio
import json

import httpx
import pytest


def test_explicit_luna_transport_rejects_other_model_without_dispatch(tmp_path):
    from evaluation.ragas_gateway import GuardedTransport, QuotaLedger

    sent = []

    async def respond(request):
        sent.append(json.loads(request.content))
        return httpx.Response(
            200, json=dict(model="gpt-6-luna", usage=dict(prompt_tokens=2, completion_tokens=3))
        )

    quota = QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=4096
    )
    transport = GuardedTransport(
        httpx.MockTransport(respond),
        quota,
        tmp_path / "trace.jsonl",
        confirmed=True,
        allowed=True,
        model="cx/gpt-6-luna",
    )

    async def exercise():
        async with httpx.AsyncClient(
            transport=transport, base_url="http://127.0.0.1:20128/v1"
        ) as client:
            result = await client.post(
                "/chat/completions", json=dict(model="cx/gpt-6-luna", max_tokens=2048, messages=[])
            )
            assert result.status_code == 200
            with pytest.raises(RuntimeError, match="identity"):
                await client.post(
                    "/chat/completions",
                    json=dict(model="ag/gemini-4-hydrogen-medium", max_tokens=2048, messages=[]),
                )

    asyncio.run(exercise())
    assert len(sent) == 1 and len(quota.attempts) == 1
    assert quota.attempts[0]["returned_model"] == "gpt-6-luna"


def test_protocol_hash_binds_judge_choice(v2_root):
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.run_ragas_v2 import protocol

    cases = load_dev(v2_root)
    smoke = dict(fingerprint=dict(model="BAAI/bge-m3", revision="unit", dimension=1024))
    old, old_hash = protocol(cases, smoke)
    new, new_hash = protocol(cases, smoke, judge_model="cx/gpt-6-luna")
    assert old["model"] == "ag/gemini-4-hydrogen-medium"
    assert new["model"] == "cx/gpt-6-luna" and new_hash != old_hash
    with pytest.raises(RuntimeError, match="model"):
        protocol(cases, smoke, judge_model="paid-provider/other")


def test_luna_transport_stops_on_hydrogen_response(tmp_path):
    from evaluation.ragas_gateway import GuardedTransport, QuotaLedger

    async def wrong_model(request):
        return httpx.Response(
            200,
            json=dict(model="gemini-4-hydrogen", usage=dict(prompt_tokens=2, completion_tokens=3)),
        )

    quota = QuotaLedger(
        tmp_path / "quota.json", max_requests=2, max_input_units=10000, max_output_tokens=4096
    )
    transport = GuardedTransport(
        httpx.MockTransport(wrong_model),
        quota,
        tmp_path / "trace.jsonl",
        confirmed=True,
        allowed=True,
        model="cx/gpt-6-luna",
    )

    async def exercise():
        async with httpx.AsyncClient(transport=transport) as client:
            with pytest.raises(RuntimeError, match="different/unknown"):
                await client.post(
                    "http://127.0.0.1:20128/v1/chat/completions",
                    json=dict(model="cx/gpt-6-luna", max_tokens=2048, messages=[]),
                )

    asyncio.run(exercise())
    assert quota.attempts[0]["status"] == "identity_mismatch"


def test_factory_receives_explicit_model(monkeypatch):
    import ragas.llms

    from evaluation.run_ragas import judge_llm

    captured = {}

    def factory(model, **kwargs):
        captured.update(model=model, **kwargs)
        return "unit-factory"

    monkeypatch.setattr(ragas.llms, "llm_factory", factory)
    assert judge_llm(object(), model="cx/gpt-6-luna") == "unit-factory"
    assert captured["model"] == "cx/gpt-6-luna" and captured["max_retries"] == 0
