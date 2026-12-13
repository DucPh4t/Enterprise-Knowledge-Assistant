"""Offline evidence that the approved five-attempt live scope cannot be exceeded."""

import importlib.util
import json
from pathlib import Path

import httpx
import pytest

from app.core.errors import ServiceUnavailableError

ROOT = Path(__file__).resolve().parents[3]


def module():
    spec = importlib.util.spec_from_file_location(
        "live_guard", ROOT / "scripts/phase8/live_guard.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def payload():
    return {
        "model": "deepseek-flash",
        "max_tokens": 512,
        "stream": False,
        "thinking": {"type": "disabled"},
        "messages": [{"role": "user", "content": "Synthetic question"}],
    }


def ledger(tmp_path):
    p = tmp_path / "ledger.json"
    p.write_text(
        json.dumps(
            {
                "schema": 1,
                "approved_max_all_deepseek_http_attempts": 5,
                "approved_max_usd": "0.10",
                "attempts": [
                    {
                        "id": 1,
                        "operation": "GET /models",
                        "status": "completed",
                        "upper_cost_usd": "0",
                    }
                ],
            }
        )
    )
    return module().Ledger(p, "fixed-fingerprint")


def usage():
    return {
        "prompt_tokens": 100,
        "completion_tokens": 20,
        "total_tokens": 120,
        "prompt_cache_hit_tokens": 0,
        "prompt_cache_miss_tokens": 100,
    }


def test_reservation_is_durable_before_transport_and_success_preserves_metadata_attempt(tmp_path):
    g = ledger(tmp_path)
    a = g.reserve(payload())
    snapshot = json.loads(g.path.read_text())
    assert len(snapshot["attempts"]) == 2 and snapshot["attempts"][-1]["status"] == "reserved"
    assert snapshot["attempts"][-1]["input_reservation"] >= len(json.dumps(payload()).encode())
    g.complete(a, {"model": "deepseek-flash", "usage": usage()}, http_status=200, latency_ms=2)
    assert g.read()["attempts"][-1]["status"] == "completed"
    assert g.read()["attempts"][0]["operation"] == "GET /models"


def test_fifth_total_attempt_is_final_and_restarts_do_not_reset_budget(tmp_path):
    g = ledger(tmp_path)
    for _ in range(4):
        a = g.reserve(payload())
        g.complete(a, {"model": "deepseek-flash", "usage": usage()}, http_status=200, latency_ms=1)
    with pytest.raises(ServiceUnavailableError, match="attempt"):
        module().Ledger(g.path, "fixed-fingerprint").reserve(payload())
    assert len(g.read()["attempts"]) == 5


def test_different_fingerprint_and_unresolved_inflight_stop_resume(tmp_path):
    g = ledger(tmp_path)
    g.reserve(payload())
    with pytest.raises(ServiceUnavailableError, match="fingerprint"):
        module().Ledger(g.path, "other-fingerprint")
    with pytest.raises(ServiceUnavailableError, match="unresolved"):
        module().Ledger(g.path, "fixed-fingerprint").reserve(payload())


@pytest.mark.parametrize(
    "field,value",
    [
        ("model", "other"),
        ("max_tokens", 513),
        ("max_tokens", True),
        ("stream", True),
        ("thinking", {"type": "enabled"}),
    ],
)
def test_wrong_scope_is_rejected_before_reservation(tmp_path, field, value):
    g = ledger(tmp_path)
    p = payload()
    p[field] = value
    with pytest.raises(ServiceUnavailableError):
        g.reserve(p)
    assert len(g.read()["attempts"]) == 1


def test_large_input_and_cost_cap_fail_before_egress(tmp_path):
    g = ledger(tmp_path)
    p = payload()
    p["messages"][0]["content"] = "x" * 13000
    with pytest.raises(ServiceUnavailableError, match="input"):
        g.reserve(p)
    data = g.read()
    data["attempts"][0]["upper_cost_usd"] = "0.099"
    g.path.write_text(json.dumps(data))
    with pytest.raises(ServiceUnavailableError, match="budget"):
        g.reserve(payload())


@pytest.mark.parametrize("kind", ["missing", "invalid", "exceeds", "wrong_model"])
def test_unknown_usage_or_response_model_stops_future_calls(tmp_path, kind):
    g = ledger(tmp_path)
    a = g.reserve(payload())
    response = {"model": "deepseek-flash", "usage": usage()}
    if kind == "missing":
        response.pop("usage")
    if kind == "invalid":
        response["usage"]["prompt_tokens"] = True
    if kind == "exceeds":
        response["usage"]["completion_tokens"] = 99999
    if kind == "wrong_model":
        response["model"] = "unexpected"
    with pytest.raises(ServiceUnavailableError):
        g.complete(a, response, http_status=200, latency_ms=1)
    with pytest.raises(ServiceUnavailableError, match="unresolved"):
        g.reserve(payload())
    assert g.read()["attempts"][-1]["upper_cost_usd"] != "0"


def test_actual_http_boundary_counts_429_and_denies_other_host_before_transport(tmp_path):
    import asyncio

    async def check():
        g = ledger(tmp_path)
        seen = []

        def handler(request):
            assert g.read()["attempts"][-1]["status"] == "reserved"
            seen.append(request.url.host)
            return httpx.Response(429, json={"error": "synthetic control"})

        tr = module().GuardTransport(g, inner=httpx.MockTransport(handler))
        async with httpx.AsyncClient(transport=tr) as client:
            with pytest.raises(ServiceUnavailableError):
                await client.post("https://example.invalid/chat/completions", json=payload())
            assert seen == []
            response = await client.post(
                "https://api.deepseek.com/chat/completions", json=payload()
            )
            assert response.status_code == 429 and len(seen) == 1
            with pytest.raises(ServiceUnavailableError, match="unresolved"):
                await client.post("https://api.deepseek.com/chat/completions", json=payload())
        assert len(g.read()["attempts"]) == 2

    asyncio.run(check())


def test_operator_egress_closure_is_durable_and_never_resets_attempts(tmp_path):
    g = ledger(tmp_path)
    g.path.with_name("egress-closed").write_text("closed after authorized smoke")
    with pytest.raises(ServiceUnavailableError, match="closed"):
        g.reserve(payload())
    assert len(g.read()["attempts"]) == 1
