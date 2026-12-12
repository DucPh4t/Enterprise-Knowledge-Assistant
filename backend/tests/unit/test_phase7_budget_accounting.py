"""Real provider accounting across caught request failures; all transport is in memory."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

import httpx
import pytest

from app.core.errors import DomainError
from app.domain.rag import GenerationConfig, LLMMessage, LLMUsage
from app.providers.llm import CostTracker, DeepSeekLLMProvider

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evaluation.phase7_lib import (  # noqa: E402
    BudgetGuardedLLM,
    BudgetLedger,
    finalize_paid_attempt,
)


@pytest.mark.parametrize("recover", [False, True])
@pytest.mark.parametrize("failure", ["timeout", "cancel"])
def test_caught_request_failure_survives_run_completion(
    tmp_path: Path, recover: bool, failure: str
) -> None:
    """Completing a runner or a later request cannot erase an earlier unknown charge."""
    ledger = BudgetLedger(tmp_path / "ledger.json")
    aid = ledger.start_attempt(run_id="caught_failure", scope="unit")
    tracker = CostTracker(max_cost_usd=1.0)
    tracker.record(LLMUsage(estimated_cost_usd=0.60))
    ledger.update_attempt(attempt_id=aid, estimated_cost_usd=0.60, calls=1)
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            if failure == "cancel":
                raise asyncio.CancelledError("cancelled in transport")
            raise httpx.ReadTimeout("usage unknown", request=request)
        return httpx.Response(
            200,
            json={
                "choices": [{"message": {"content": "ok"}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 1000, "completion_tokens": 100},
            },
        )

    provider = DeepSeekLLMProvider(
        api_key="sk-unit-not-a-real-key",
        allow_external_llm=True,
        cost_tracker=tracker,
        transport=httpx.MockTransport(handler),
        max_retries=0,
    )
    guarded = BudgetGuardedLLM(provider)
    config = GenerationConfig(model="deepseek-chat")
    messages = [LLMMessage(role="user", content="test")]
    with pytest.raises(asyncio.CancelledError if failure == "cancel" else DomainError):
        asyncio.run(guarded.generate(messages, config))
    if recover:
        asyncio.run(guarded.generate(messages, config))
    finalize_paid_attempt(
        ledger=ledger,
        attempt_id=aid,
        run_id="caught_failure",
        scope="unit",
        trackers=[tracker],
        in_flight=guarded.in_flight,
        completed=True,
    )
    # List rates: 1000 uncached input + 100 output tokens = $0.00038.
    expected_known = 0.60038 if recover else 0.60
    data = json.loads((tmp_path / "ledger.json").read_text())
    assert data["total_estimated_usd"] == pytest.approx(expected_known)
    assert data["total_unknown_reserve_usd"] == pytest.approx(0.01)
    assert ledger.load_prior_spend_usd() == pytest.approx(expected_known + 0.01)
    assert data["entries"][0]["status"] == "unknown_usage"


def test_missing_usage_and_retries_remain_reserved_after_known_response(tmp_path: Path) -> None:
    """Provider-internal retries and a successful response without usage remain auditable."""
    ledger = BudgetLedger(tmp_path / "ledger.json")
    aid = ledger.start_attempt(run_id="partial_usage", scope="unit")

    def flush(tracker: CostTracker) -> None:
        ledger.update_attempt(
            attempt_id=aid,
            estimated_cost_usd=tracker.total_cost_usd,
            calls=tracker.call_count,
            unknown_usage_calls=tracker.unaccounted_call_count,
        )

    tracker = CostTracker(max_cost_usd=1.0, on_state_change=flush)
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            raise httpx.ReadError("connection lost after dispatch", request=request)
        payload: dict[str, object] = {"choices": [{"message": {"content": "ok"}}]}
        if attempts == 3:
            payload["usage"] = {"prompt_tokens": 1000, "completion_tokens": 100}
        return httpx.Response(200, json=payload)

    provider = DeepSeekLLMProvider(
        api_key="sk-unit-not-a-real-key",
        allow_external_llm=True,
        cost_tracker=tracker,
        transport=httpx.MockTransport(handler),
        max_retries=1,
        backoff_base_seconds=0,
    )
    config = GenerationConfig(model="deepseek-chat")
    asyncio.run(provider.generate([LLMMessage(role="user", content="first")], config))
    assert ledger.load_prior_spend_usd() == pytest.approx(0.02)
    asyncio.run(provider.generate([LLMMessage(role="user", content="second")], config))
    assert tracker.call_count == 1
    assert tracker.unaccounted_call_count == 2
    assert ledger.load_prior_spend_usd() == pytest.approx(0.02038)
    # A later ordinary update must not accidentally clear existing unresolved usage.
    ledger.update_attempt(attempt_id=aid, estimated_cost_usd=0.00038, calls=1)
    assert ledger.load_prior_spend_usd() == pytest.approx(0.02038)


def test_preflight_rejection_does_not_reserve_an_outbound_request(tmp_path: Path) -> None:
    ledger = BudgetLedger(tmp_path / "ledger.json")
    aid = ledger.start_attempt(run_id="disabled", scope="unit")
    tracker = CostTracker(max_cost_usd=1.0)
    provider = DeepSeekLLMProvider(
        api_key="sk-unit-not-a-real-key", allow_external_llm=False, cost_tracker=tracker
    )
    guarded = BudgetGuardedLLM(provider)
    with pytest.raises(DomainError):
        asyncio.run(guarded.generate([], GenerationConfig(model="deepseek-chat")))
    finalize_paid_attempt(
        ledger=ledger,
        attempt_id=aid,
        run_id="disabled",
        scope="unit",
        trackers=[tracker],
        in_flight=guarded.in_flight,
        completed=False,
    )
    assert ledger.load_prior_spend_usd() == 0
    assert json.loads((tmp_path / "ledger.json").read_text())["entries"][0]["status"] == (
        "cancelled_before_call"
    )


@pytest.mark.parametrize(
    "usage",
    [
        {"prompt_tokens": 1000},
        {"completion_tokens": 100},
        {"prompt_tokens": 1000, "completion_tokens": -1},
        {"prompt_tokens": 1000, "completion_tokens": 100, "prompt_cache_hit_tokens": -1},
        {"prompt_tokens": 1000, "completion_tokens": 100, "prompt_cache_hit_tokens": 2000},
        {"prompt_tokens": 1000, "completion_tokens": 100, "total_tokens": 100},
    ],
)
def test_incomplete_or_invalid_usage_does_not_clear_unknown_charge(usage: dict[str, int]) -> None:
    tracker = CostTracker()
    provider = DeepSeekLLMProvider(
        api_key="sk-unit-not-a-real-key",
        allow_external_llm=True,
        cost_tracker=tracker,
        transport=httpx.MockTransport(
            lambda _r: httpx.Response(
                200, json={"choices": [{"message": {"content": "ok"}}], "usage": usage}
            )
        ),
    )
    asyncio.run(provider.generate([], GenerationConfig(model="deepseek-chat")))
    assert tracker.total_cost_usd == 0
    assert tracker.call_count == 0
    assert tracker.unaccounted_call_count == 1


def test_legacy_unknown_charge_survives_ordinary_ledger_update(tmp_path: Path) -> None:
    path = tmp_path / "ledger.json"
    path.write_text(
        json.dumps(
            {
                "entries": [
                    {
                        "attempt_id": "old",
                        "status": "unknown_usage",
                        "calls": 2,
                        "estimated_cost_usd": 0.60,
                        "unknown_reserve_usd": 0.01,
                    }
                ]
            }
        )
    )
    ledger = BudgetLedger(path)
    ledger.update_attempt(attempt_id="old", estimated_cost_usd=0.60, calls=2)
    assert ledger.load_prior_spend_usd() == pytest.approx(0.61)
