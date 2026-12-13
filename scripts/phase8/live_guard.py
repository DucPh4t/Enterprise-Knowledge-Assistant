"""Smoke-only audited DeepSeek HTTP boundary; never used by the production factory.

Mount this operator harness read-only, bind the approval/fingerprint, and retain the
ledger. There is no reset command and no unguarded/fallback route.
"""

from __future__ import annotations

import fcntl
import hashlib
import json
import math
import os
import time
from contextlib import contextmanager
from decimal import Decimal
from pathlib import Path

import httpx

from app.core.errors import ServiceUnavailableError

INPUT_RATE = Decimal("1.32")  # Conservative maximum current listed DeepSeek input rate.
OUTPUT_RATE = Decimal("3.96")
MODEL = "deepseek-flash"
MAX_INPUT_RESERVATION = 12000
MAX_OUTPUT = 512


def reject(reason: str):
    return ServiceUnavailableError("Phase8 smoke guard: " + reason)


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise reject("ambiguous duplicate JSON key")
            result[key] = value
        return result

    def invalid(value):
        raise reject("non-finite JSON value")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=invalid)


def write_trace(path: Path, trace: dict):
    tmp = path.with_suffix(".tmp")
    with tmp.open("w") as out:
        out.write(json.dumps(trace, ensure_ascii=False, indent=2) + "\n")
        out.flush()
        os.fsync(out.fileno())
    tmp.chmod(0o600)
    os.replace(tmp, path)
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


class Ledger:
    def __init__(self, path: Path, fingerprint: str):
        self.path = path
        self.fingerprint = fingerprint
        with self.locked() as data:
            if data.get("fingerprint") not in {None, fingerprint}:
                raise reject("fingerprint mismatch")
            if data.get("fingerprint") is None:
                if len(data["attempts"]) != 1 or data["attempts"][0]["operation"] != "GET /models":
                    raise reject("unbound existing ledger")
                data["fingerprint"] = fingerprint

    @contextmanager
    def locked(self):
        with self.path.with_suffix(".lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            data = json.loads(self.path.read_text())
            if (
                data.get("schema") != 1
                or data.get("approved_max_all_deepseek_http_attempts") != 5
                or data.get("approved_max_usd") != "0.10"
                or not isinstance(data.get("attempts"), list)
            ):
                raise reject("invalid approval ledger")
            yield data
            tmp = self.path.with_suffix(".tmp")
            with tmp.open("w") as out:
                out.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
                out.flush()
                os.fsync(out.fileno())
            tmp.chmod(0o600)
            os.replace(tmp, self.path)
            directory = os.open(self.path.parent, os.O_RDONLY)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
            fcntl.flock(lock, fcntl.LOCK_UN)

    def read(self):
        return json.loads(self.path.read_text())

    def reserve(self, payload: dict, *, raw: bytes | None = None) -> int:
        if self.path.with_name("egress-closed").exists():
            raise reject("operator closed smoke egress")
        if (
            payload.get("model") != MODEL
            or type(payload.get("max_tokens")) is not int
            or not 1 <= payload["max_tokens"] <= MAX_OUTPUT
            or payload.get("stream") is not False
            or payload.get("thinking") != {"type": "disabled"}
            or not isinstance(payload.get("messages"), list)
            or not payload["messages"]
            or any(
                not isinstance(m, dict)
                or set(m) != {"role", "content"}
                or m["role"] not in {"system", "user", "assistant"}
                or not isinstance(m["content"], str)
                for m in payload["messages"]
            )
            or (
                "response_format" in payload
                and payload["response_format"] != {"type": "json_object"}
            )
            or (
                "temperature" in payload
                and (
                    type(payload["temperature"]) not in {int, float}
                    or not math.isfinite(payload["temperature"])
                    or not 0 <= payload["temperature"] <= 2
                )
            )
            or ("seed" in payload and type(payload["seed"]) is not int)
            or set(payload)
            - {
                "model",
                "messages",
                "temperature",
                "max_tokens",
                "stream",
                "seed",
                "response_format",
                "thinking",
            }
        ):
            raise reject("request outside approved scope")
        serialized = (
            raw
            if raw is not None
            else json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
        )
        if raw is not None and strict_json(raw) != payload:
            raise reject("raw request mismatch")
        # Byte-level conservative proxy plus framing margin; never BGE-token count.
        reservation = len(serialized) + 1024 + 64 * len(payload["messages"])
        if reservation > MAX_INPUT_RESERVATION:
            raise reject("input reservation cap")
        cost = (
            Decimal(reservation) * INPUT_RATE + Decimal(payload["max_tokens"]) * OUTPUT_RATE
        ) / 1000000
        with self.locked() as data:
            if data["fingerprint"] != self.fingerprint:
                raise reject("fingerprint mismatch")
            if any(a["status"] != "completed" for a in data["attempts"]):
                raise reject("unresolved previous attempt; preserve reservation")
            if len(data["attempts"]) >= 5:
                raise reject("attempt cap reached")
            exposure = sum(Decimal(a["upper_cost_usd"]) for a in data["attempts"])
            if exposure + cost > Decimal("0.10"):
                raise reject("budget reservation cap")
            attempt_id = len(data["attempts"]) + 1
            data["attempts"].append(
                {
                    "id": attempt_id,
                    "operation": "POST /chat/completions",
                    "status": "reserved",
                    "reserved_at_epoch": time.time(),
                    "input_reservation": reservation,
                    "output_reservation": payload["max_tokens"],
                    "upper_cost_usd": str(cost),
                    "payload_sha256": hashlib.sha256(serialized).hexdigest(),
                }
            )
        return attempt_id

    def complete(self, attempt_id: int, response: dict, *, http_status: int, latency_ms: float):
        try:
            usage = response["usage"]
            fields = ["prompt_tokens", "completion_tokens", "total_tokens"]
            if any(type(usage.get(k)) is not int or usage[k] < 0 for k in fields):
                raise ValueError("invalid counters")
            prompt, completion = usage["prompt_tokens"], usage["completion_tokens"]
            if prompt <= 0 or usage["total_tokens"] != prompt + completion:
                raise ValueError("invalid total")
            hit = usage.get("prompt_cache_hit_tokens", 0)
            miss = usage.get("prompt_cache_miss_tokens", prompt - hit)
            if (
                type(hit) is not int
                or type(miss) is not int
                or min(hit, miss) < 0
                or hit + miss != prompt
            ):
                raise ValueError("invalid cache counters")
            if http_status != 200 or response.get("model") != MODEL:
                raise ValueError("wrong status/model")
            reasoning = usage.get("completion_tokens_details", {}).get("reasoning_tokens", 0)
            if type(reasoning) is not int or not 0 <= reasoning <= completion:
                raise ValueError("invalid reasoning usage")
            with self.locked() as data:
                row = data["attempts"][attempt_id - 1]
                if row["status"] != "reserved":
                    raise ValueError("attempt already finalized")
                if prompt > row["input_reservation"] or completion > row["output_reservation"]:
                    raise ValueError("usage exceeds reservation")
                # Keep full original upper reservation, even after known usage; no budget recycling.
                row.update(
                    status="completed",
                    http_status=http_status,
                    latency_ms=latency_ms,
                    usage=usage,
                    response_model=response["model"],
                    conservative_usage_cost_usd=str(
                        (prompt * INPUT_RATE + completion * OUTPUT_RATE) / 1000000
                    ),
                    flash_peak_estimated_usd=str(
                        (
                            Decimal(hit) * Decimal("0.006")
                            + Decimal(miss) * Decimal("0.30")
                            + Decimal(completion) * Decimal("1.20")
                        )
                        / 1000000
                    ),
                    flash_offpeak_estimated_usd=str(
                        (
                            Decimal(hit) * Decimal("0.003")
                            + Decimal(miss) * Decimal("0.15")
                            + Decimal(completion) * Decimal("0.60")
                        )
                        / 1000000
                    ),
                )
        except (KeyError, TypeError, ValueError) as exc:
            self.unknown(attempt_id, "unusable_usage_or_model", http_status=http_status)
            raise reject("unresolved usage/model; stop") from exc

    def unknown(self, attempt_id: int, reason: str, **extra):
        with self.locked() as data:
            row = data["attempts"][attempt_id - 1]
            if row["status"] == "reserved":
                row.update(status="unknown", reason=reason, **extra)


class GuardTransport(httpx.AsyncBaseTransport):
    def __init__(self, ledger: Ledger, *, inner=None):
        self.ledger = ledger
        self.inner = inner if inner is not None else httpx.AsyncHTTPTransport(retries=0)

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        if (
            request.method != "POST"
            or str(request.url) != "https://api.deepseek.com/chat/completions"
        ):
            raise reject("route is not approved")
        raw = await request.aread()
        payload = strict_json(raw)
        attempt = self.ledger.reserve(payload, raw=raw)
        started = time.perf_counter()
        trace = {
            "attempt_id": attempt,
            "request_payload": payload,
            "endpoint": str(request.url),
            "headers_recorded": False,
        }
        response = None
        trace_path = self.ledger.path.parent / f"attempt-{attempt}.json"
        try:
            write_trace(trace_path, trace)  # A write failure cannot spend a request.
            response = await self.inner.handle_async_request(request)
            body = await response.aread()
            trace.update(
                http_status=response.status_code,
                latency_ms=(time.perf_counter() - started) * 1000,
                response_text=body.decode("utf-8", errors="replace"),
            )
            write_trace(trace_path, trace)  # Durable context/response precede completion.
            if response.status_code == 200:
                self.ledger.complete(
                    attempt, json.loads(body), http_status=200, latency_ms=trace["latency_ms"]
                )
            else:
                self.ledger.unknown(
                    attempt, "provider_error_no_usage", http_status=response.status_code
                )
            await response.aclose()
            # aread() already decodes content encoding and caches bytes. Returning a
            # reconstructed response with the original gzip header would decode twice.
            return response
        except BaseException:
            self.ledger.unknown(attempt, "interrupted_or_transport_or_invalid_response")
            raise
        finally:
            if response is not None:
                await response.aclose()

    async def aclose(self):
        await self.inner.aclose()


def app_factory():
    """Operator-only factory: real application + real providers with a guarded HTTP transport."""
    from app.core.config import Settings
    from app.main import create_app
    from app.providers.llm import CostTracker, DeepSeekLLMProvider

    settings = Settings()
    if (
        settings.llm_model != MODEL
        or settings.llm_provider != "deepseek"
        or not settings.allow_external_llm
        or settings.allow_external_judge
        or os.environ.get("PHASE8_LIVE_APPROVED") != "synthetic-five-attempts-usd010"
    ):
        raise reject("missing live smoke approval/configuration")
    proof_path = Path("/smoke-state/execution.json")
    proof = json.loads(proof_path.read_text())
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    if proof["guard_sha256"] != source_hash:
        raise reject("harness source hash mismatch")
    actual_contract = {
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
        "llm_base_url": settings.llm_base_url,
        "max_output_tokens": settings.max_output_tokens,
        "dense_top_k": settings.dense_top_k,
        "sparse_top_k": settings.sparse_top_k,
        "fusion_top_k": settings.fusion_top_k,
        "rrf_k": settings.rrf_k,
        "context_top_k": settings.context_top_k,
        "context_token_budget": settings.context_token_budget,
        "model_service_url": settings.model_service_url,
    }
    if proof["runtime_contract"] != actual_contract:
        raise reject("execution configuration mismatch")
    fingerprint = hashlib.sha256(json.dumps(proof, sort_keys=True).encode()).hexdigest()
    ledger = Ledger(Path("/smoke-state/ledger.json"), fingerprint)

    class SmokeProvider(DeepSeekLLMProvider):
        def _build_payload(self, messages, config):
            payload = super()._build_payload(messages, config)
            payload["thinking"] = {"type": "disabled"}
            return payload

    provider = SmokeProvider(
        api_key=settings.deepseek_api_key.get_secret_value(),
        base_url=settings.llm_base_url,
        model_name=MODEL,
        allow_external_llm=True,
        max_retries=0,
        transport=GuardTransport(ledger),
        cost_tracker=CostTracker(
            max_cost_usd=0.10,
            cache_hit_usd_per_1m=0.044,
            cache_miss_usd_per_1m=1.32,
            output_usd_per_1m=3.96,
        ),
    )
    app = create_app(settings)
    app.state.llm_provider = provider
    return app
