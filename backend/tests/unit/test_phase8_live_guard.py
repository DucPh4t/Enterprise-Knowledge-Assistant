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


def test_compressed_provider_response_is_decoded_once_and_usage_recorded(tmp_path):
    import asyncio
    import gzip

    async def check():
        g = ledger(tmp_path)
        body = {
            "model": "deepseek-flash",
            "usage": usage(),
            "choices": [{"message": {"content": "synthetic"}}],
        }
        compressed = gzip.compress(json.dumps(body).encode())

        class CompressedTransport(httpx.AsyncBaseTransport):
            async def handle_async_request(self, request):
                return httpx.Response(
                    200, headers={"content-encoding": "gzip"}, stream=httpx.ByteStream(compressed)
                )

        async with httpx.AsyncClient(
            transport=module().GuardTransport(g, inner=CompressedTransport())
        ) as client:
            response = await client.post(
                "https://api.deepseek.com/chat/completions", json=payload()
            )
            assert response.json() == body
        assert g.read()["attempts"][-1]["status"] == "completed"

    asyncio.run(check())


@pytest.mark.parametrize(
    "mutation", ["message_extra", "bad_role", "response_schema", "nan_temperature", "bad_seed"]
)
def test_nested_payload_scope_is_strict_before_any_reservation(tmp_path, mutation):
    g = ledger(tmp_path)
    p = payload()
    if mutation == "message_extra":
        p["messages"][0]["tool_calls"] = []
    if mutation == "bad_role":
        p["messages"][0]["role"] = "tool"
    if mutation == "response_schema":
        p["response_format"] = {"type": "other"}
    if mutation == "nan_temperature":
        p["temperature"] = float("nan")
    if mutation == "bad_seed":
        p["seed"] = True
    with pytest.raises(ServiceUnavailableError):
        g.reserve(p)
    assert len(g.read()["attempts"]) == 1


def test_duplicate_json_keys_rejected_before_network_and_original_byte_hash_reserved(tmp_path):
    import asyncio
    import hashlib

    async def check():
        g = ledger(tmp_path)
        seen = []

        def handler(request):
            row = g.read()["attempts"][-1]
            assert row["payload_sha256"] == hashlib.sha256(request.content).hexdigest()
            seen.append(True)
            return httpx.Response(200, json={"model": "deepseek-flash", "usage": usage()})

        async with httpx.AsyncClient(
            transport=module().GuardTransport(g, inner=httpx.MockTransport(handler))
        ) as c:
            with pytest.raises(ServiceUnavailableError):
                await c.post(
                    "https://api.deepseek.com/chat/completions",
                    content=b'{"model":"other","model":"deepseek-flash"}',
                )
            assert not seen and len(g.read()["attempts"]) == 1
            raw = json.dumps(payload(), indent=4).encode()
            r = await c.post("https://api.deepseek.com/chat/completions", content=raw)
            assert r.status_code == 200 and len(seen) == 1

    asyncio.run(check())


def test_trace_is_durable_before_ledger_completion_and_failure_preserves_reservation(
    tmp_path, monkeypatch
):
    import asyncio

    async def check():
        g = ledger(tmp_path)
        original = g.complete

        def completed(attempt_id, response, **kwargs):
            trace = json.loads(g.path.with_name("attempt-" + str(attempt_id) + ".json").read_text())
            assert trace["response_text"]
            return original(attempt_id, response, **kwargs)

        monkeypatch.setattr(g, "complete", completed)
        inner = httpx.MockTransport(
            lambda request: httpx.Response(200, json={"model": "deepseek-flash", "usage": usage()})
        )
        mod = module()
        async with httpx.AsyncClient(transport=mod.GuardTransport(g, inner=inner)) as c:
            assert (
                await c.post("https://api.deepseek.com/chat/completions", json=payload())
            ).status_code == 200

        def fail_write(*args):
            raise OSError("synthetic disk full")

        monkeypatch.setattr(mod, "write_trace", fail_write)
        async with httpx.AsyncClient(transport=mod.GuardTransport(g, inner=inner)) as c:
            with pytest.raises(OSError):
                await c.post("https://api.deepseek.com/chat/completions", json=payload())
        assert g.read()["attempts"][-1]["status"] == "unknown"
        with pytest.raises(ServiceUnavailableError, match="unresolved"):
            g.reserve(payload())

    asyncio.run(check())
