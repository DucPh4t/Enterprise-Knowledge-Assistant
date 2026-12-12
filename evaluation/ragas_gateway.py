"""Explicit-quota OpenAI-compatible transport; no silent retries, redirects or fallback."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

import httpx

MODEL = "ag/gemini-4-hydrogen-medium"
BASE_URL = "http://127.0.0.1:20128/v1"
JUDGE_MODEL_IDENTITIES = {
    MODEL: {MODEL, "gemini-4-hydrogen-medium", "gemini-4-hydrogen"},
    "cx/gpt-6-luna": {"cx/gpt-6-luna", "gpt-6-luna"},
}
RETURNED_MODELS = {MODEL, "gemini-4-hydrogen-medium", "gemini-4-hydrogen"}


class QuotaLedger:
    def __init__(
        self,
        path: Path,
        *,
        max_requests: int,
        max_input_units: int,
        max_output_tokens: int,
    ):
        if min(max_requests, max_input_units, max_output_tokens) <= 0 or path.exists():
            raise ValueError("Positive quota caps and a new ledger path are required")
        self.path = path
        self.max_requests = max_requests
        self.max_input_units = max_input_units
        self.max_output_tokens = max_output_tokens
        self.input_units = 0
        self.output_units = 0
        self.attempts: list[dict[str, Any]] = []

    def save(self) -> None:
        temp = self.path.with_suffix(".tmp")
        temp.write_text(
            json.dumps(
                dict(
                    max_requests=self.max_requests,
                    max_input_units=self.max_input_units,
                    max_output_tokens=self.max_output_tokens,
                    input_units=self.input_units,
                    output_units=self.output_units,
                    cost_usd=None,
                    billing="Unknown Antigravity OAuth plan/quota; not direct API billing",
                    input_unit_note=(
                        "Conservative max(serialized UTF-8 request bytes, reported input tokens); "
                        "not an exact tokenizer or a provider quota unit"
                    ),
                    output_unit_note=(
                        "Completion tokens plus separately reported reasoning tokens, or the "
                        "in-flight/unknown reservation. Conservative: may double-count reasoning "
                        "when an upstream includes it in completion_tokens. Not OAuth credits."
                    ),
                    attempts=self.attempts,
                ),
                indent=2,
            )
        )
        os.replace(temp, self.path)

    def begin(self, payload: dict[str, Any]) -> None:
        size = len(json.dumps(payload, ensure_ascii=False).encode())
        limit = payload.get("max_tokens", payload.get("max_completion_tokens", 0))
        if type(limit) is not int or limit <= 0:
            raise RuntimeError("Every request needs an explicit completion token limit")
        if (
            len(self.attempts) >= self.max_requests
            or self.input_units + size > self.max_input_units
            or self.output_units + limit > self.max_output_tokens
            or any(a["status"] != "recorded" for a in self.attempts)
        ):
            raise RuntimeError("Quota exhausted or unresolved previous usage; no new dispatch")
        self.input_units += size
        self.output_units += limit
        self.attempts.append(
            dict(
                seq=len(self.attempts) + 1,
                status="in_flight",
                reserved_input=size,
                reserved_output=limit,
                request_sha256=hashlib.sha256(
                    json.dumps(payload, sort_keys=True).encode()
                ).hexdigest(),
            )
        )
        self.save()

    def finish(self, response: dict[str, Any] | None) -> None:
        item = self.attempts[-1]
        usage = (response or {}).get("usage", {})
        if not isinstance(usage, dict):
            usage = {}
        details = usage.get("completion_tokens_details")
        if details is None:
            details = {}
        reasoning = details.get("reasoning_tokens", 0) if isinstance(details, dict) else None
        if (
            any(
                type(usage.get(k)) is not int or usage[k] < 0
                for k in ("prompt_tokens", "completion_tokens")
            )
            or type(reasoning) is not int
            or reasoning < 0
        ):
            item["status"] = "unknown_usage"
        else:
            self.input_units += max(usage["prompt_tokens"] - item["reserved_input"], 0)
            output_units = usage["completion_tokens"] + reasoning
            self.output_units += output_units - item["reserved_output"]
            item.update(
                status="recorded",
                usage=usage,
                observed_output_units=output_units,
                returned_model=response.get("model"),
            )
        self.save()


class GuardedTransport(httpx.AsyncBaseTransport):
    def __init__(
        self,
        inner: httpx.AsyncBaseTransport,
        quota: QuotaLedger,
        trace: Path,
        *,
        confirmed: bool,
        allowed: bool,
        model: str = MODEL,
    ):
        if model not in JUDGE_MODEL_IDENTITIES:
            raise RuntimeError("Unsupported explicit judge model")
        self.model = model
        self.returned_models = JUDGE_MODEL_IDENTITIES[model]
        self.inner, self.quota, self.trace = inner, quota, trace
        self.enabled = confirmed and allowed

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if not self.enabled:
            raise RuntimeError("Explicit quota confirmation and ALLOW_EXTERNAL_JUDGE=true required")
        if str(request.url) != BASE_URL + "/chat/completions" or request.method != "POST":
            raise RuntimeError("Only the declared local gateway completion endpoint is allowed")
        payload = json.loads(request.content)
        if payload.get("model") != self.model or payload.get("stream"):
            raise RuntimeError("Judge identity/transport changed; refusing fallback")
        self.quota.begin(payload)
        data = None
        try:
            response = await self.inner.handle_async_request(request)
            await response.aread()
            if response.status_code == 200:
                data = response.json()
                if not isinstance(data, dict):
                    data = None
                    raise RuntimeError("Malformed gateway response")
            with self.trace.open("a") as fh:
                fh.write(
                    json.dumps(
                        dict(
                            attempt=len(self.quota.attempts),
                            request=payload,
                            http_status=response.status_code,
                            response=data,
                        )
                    )
                    + "\n"
                )
            if data and data.get("model") not in self.returned_models:
                raise RuntimeError("Gateway returned a different/unknown model identity")
            return response
        finally:
            self.quota.finish(data)
            if data and data.get("model") not in self.returned_models:
                self.quota.attempts[-1]["status"] = "identity_mismatch"
                self.quota.save()

    async def aclose(self) -> None:
        await self.inner.aclose()
