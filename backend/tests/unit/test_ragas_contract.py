"""No network: dev-only calibration, abstention denominators and quota safety."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


def contract():
    assert importlib.util.find_spec("evaluation.ragas.data"), "Ragas contract missing"
    return importlib.import_module("evaluation.ragas.data")


def test_quota_reserves_unknown_calls_and_stops_before_next_dispatch(tmp_path):
    assert importlib.util.find_spec("evaluation.ragas.gateway"), "Gateway quota guard missing"
    mod = importlib.import_module("evaluation.ragas.gateway")
    path = tmp_path / "ledger.json"
    quota = mod.QuotaLedger(path, max_requests=1, max_input_units=10000, max_output_tokens=2048)
    quota.begin({"model": "ag/gpt-6-luna-medium", "messages": [], "max_tokens": 2048})
    saved = json.loads(path.read_text())
    assert saved["attempts"][0]["status"] == "in_flight"
    with pytest.raises(RuntimeError):
        quota.begin({"model": "ag/gpt-6-luna-medium", "messages": [], "max_tokens": 2048})
    quota.finish(None)
    assert json.loads(path.read_text())["attempts"][0]["status"] == "unknown_usage"
    assert quota.output_units == 2048


def test_gateway_model_mismatch_is_fatal_and_credentials_never_enter_trace(tmp_path):
    import asyncio

    import httpx

    mod = importlib.import_module("evaluation.ragas.gateway")
    ledger = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=4096
    )
    trace = tmp_path / "trace.jsonl"
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(
            200,
            json={"model": "deepseek-chat", "usage": {"prompt_tokens": 10, "completion_tokens": 2}},
        )

    async def check():
        transport = mod.GuardedTransport(
            httpx.MockTransport(handler), ledger, trace, confirmed=True, allowed=True
        )
        async with httpx.AsyncClient(transport=transport) as client:
            for _ in range(2):
                with pytest.raises(RuntimeError):
                    await client.post(
                        mod.BASE_URL + "/chat/completions",
                        headers={"Authorization": "Bearer secret-test-key"},
                        json={"model": mod.MODEL, "max_tokens": 100, "messages": []},
                    )

    asyncio.run(check())
    assert len(calls) == 1
    assert "secret-test-key" not in trace.read_text()


def test_gateway_counts_separately_reported_reasoning_before_next_dispatch(tmp_path):
    mod = importlib.import_module("evaluation.ragas.gateway")
    quota = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=800
    )
    quota.begin({"messages": [], "max_tokens": 800})
    quota.finish(
        {
            "model": mod.MODEL,
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 134,
                "completion_tokens_details": {"reasoning_tokens": 611},
            },
        }
    )
    assert quota.output_units == 745
    assert json.loads(quota.path.read_text())["output_units"] == 745
    with pytest.raises(RuntimeError, match="Quota exhausted"):
        quota.begin({"messages": [], "max_tokens": 100})
    assert len(quota.attempts) == 1


@pytest.mark.parametrize("reasoning", [-1, "611", True])
def test_gateway_malformed_reasoning_usage_is_unknown_and_blocks(tmp_path, reasoning):
    mod = importlib.import_module("evaluation.ragas.gateway")
    quota = mod.QuotaLedger(
        tmp_path / "quota.json", max_requests=3, max_input_units=10000, max_output_tokens=4096
    )
    quota.begin({"messages": [], "max_tokens": 2048})
    quota.finish(
        {
            "model": mod.MODEL,
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 134,
                "completion_tokens_details": {"reasoning_tokens": reasoning},
            },
        }
    )
    assert quota.attempts[0]["status"] == "unknown_usage"
    assert quota.output_units == 2048
    with pytest.raises(RuntimeError, match="unresolved previous usage"):
        quota.begin({"messages": [], "max_tokens": 100})


def test_judge_never_dispatches_when_external_judge_disabled(tmp_path):
    import asyncio

    import httpx

    mod = importlib.import_module("evaluation.ragas.gateway")
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={})

    async def check():
        quota = mod.QuotaLedger(
            tmp_path / "q.json", max_requests=10, max_input_units=10000, max_output_tokens=2048
        )
        transport = mod.GuardedTransport(
            httpx.MockTransport(handler), quota, tmp_path / "trace", confirmed=True, allowed=False
        )
        async with httpx.AsyncClient(transport=transport) as client:
            with pytest.raises(RuntimeError, match="ALLOW_EXTERNAL_JUDGE"):
                await client.post(
                    mod.BASE_URL + "/chat/completions",
                    json={"model": mod.MODEL, "messages": [], "max_tokens": 2048},
                )

    asyncio.run(check())
    assert not calls and (not (tmp_path / "q.json").exists())


def test_judge_context_matches_production_evidence_metadata():
    from datetime import date
    from types import SimpleNamespace

    from app.generation.context import _format_evidence_block
    from app.ingestion.models import Locator

    mod = contract()
    assert hasattr(mod, "render_evidence"), "Generator-visible metadata must not be discarded"
    entry = dict(
        title="Policy",
        fixture_id="HR-001",
        version_number=2,
        effective_from="2026-01-01",
        text="12 days",
        locator=dict(
            page=2, line_start=3, line_end=5, paragraph_start=2, paragraph_end=2, section="Leave"
        ),
    )
    chunk = SimpleNamespace(
        **{**entry, "effective_from": date(2026, 1, 1), "locator": Locator(**entry["locator"])}
    )
    assert mod.render_evidence(entry, "S1") == _format_evidence_block("S1", chunk)


@pytest.mark.parametrize(
    "status,policy,expected",
    [
        ("answered", "answer", "eligible"),
        ("insufficient_evidence", "abstain", "correct_abstention_na"),
        ("insufficient_evidence", "answer", "incorrect_abstention"),
        ("error", "answer", "infra_failure"),
        ("answered", "abstain", "false_answer_no_reference"),
    ],
)
def test_native_metrics_do_not_turn_abstention_or_errors_into_zero(status, policy, expected):
    assert contract().disposition({"answer_status": status, "expected_policy": policy}) == expected
