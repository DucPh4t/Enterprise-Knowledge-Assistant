"""LLMProvider protocol, DeepSeek API httpx client (SEC30), cost tracker, and offline fake."""

from __future__ import annotations

import asyncio
import json
import logging
import re
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from typing import Any, Literal, Protocol
from urllib.parse import urlparse

import httpx

from app.core.config import Settings
from app.core.errors import DomainError, DomainErrorCode, ServiceUnavailableError
from app.domain.rag import GenerationConfig, LLMMessage, LLMResult, LLMUsage

logger = logging.getLogger("eka.providers.llm")

_PLACEHOLDER_PREFIXES: tuple[str, ...] = ("CHANGE_ME", "SET_")

# DeepSeek-V3 (deepseek-chat) list rates in USD per 1M tokens (documented estimate; actual
# billing comes from DeepSeek dashboard; configurable via CostTracker).
DEFAULT_DEEPSEEK_CACHE_HIT_USD_PER_1M = 0.07
DEFAULT_DEEPSEEK_CACHE_MISS_USD_PER_1M = 0.27
DEFAULT_DEEPSEEK_OUTPUT_USD_PER_1M = 1.10


class LLMProvider(Protocol):
    """Normative asynchronous LLM provider contract (§8.1)."""

    provider_name: str
    model_name: str

    async def generate(
        self,
        messages: list[LLMMessage],
        config: GenerationConfig,
    ) -> LLMResult: ...


@dataclass
class CostTracker:
    """Tracks token usage and enforces LLM_MAX_COST_USD_PER_RUN (§8.2.9)."""

    max_cost_usd: float = 5.0
    cache_hit_usd_per_1m: float = DEFAULT_DEEPSEEK_CACHE_HIT_USD_PER_1M
    cache_miss_usd_per_1m: float = DEFAULT_DEEPSEEK_CACHE_MISS_USD_PER_1M
    output_usd_per_1m: float = DEFAULT_DEEPSEEK_OUTPUT_USD_PER_1M
    total_prompt_tokens: int = 0
    total_completion_tokens: int = 0
    total_cache_hit_tokens: int = 0
    total_cache_miss_tokens: int = 0
    total_cost_usd: float = 0.0
    call_count: int = 0
    history: list[LLMUsage] = field(default_factory=list)
    min_call_headroom_usd: float = 0.0
    on_record: Callable[[CostTracker, LLMUsage], None] | None = None
    on_state_change: Callable[[CostTracker], None] | None = None
    outbound_call_count: int = 0
    unaccounted_call_count: int = 0
    unknown_call_reserve_usd: float = 0.01

    def check_budget_before_call(self) -> None:
        conservative_cost = (
            self.total_cost_usd + self.unaccounted_call_count * self.unknown_call_reserve_usd
        )
        projected = conservative_cost + max(self.min_call_headroom_usd, 0.0)
        if conservative_cost >= self.max_cost_usd or (
            self.min_call_headroom_usd > 0 and projected > self.max_cost_usd
        ):
            raise ServiceUnavailableError(
                "Đã vượt trần chi phí tối đa cho phiên chạy LLM.",
                code=DomainErrorCode.SERVICE_UNAVAILABLE,
                details={
                    "total_cost_usd": round(self.total_cost_usd, 6),
                    "projected_cost_usd": round(projected, 6),
                    "max_cost_usd": self.max_cost_usd,
                },
            )

    def estimate_usage_cost(
        self,
        *,
        prompt_tokens: int,
        completion_tokens: int,
        cache_hit_tokens: int,
        cache_miss_tokens: int,
    ) -> float:
        effective_miss = cache_miss_tokens
        if cache_hit_tokens == 0 and cache_miss_tokens == 0 and prompt_tokens > 0:
            effective_miss = prompt_tokens
        cost = (
            (cache_hit_tokens / 1_000_000.0) * self.cache_hit_usd_per_1m
            + (effective_miss / 1_000_000.0) * self.cache_miss_usd_per_1m
            + (completion_tokens / 1_000_000.0) * self.output_usd_per_1m
        )
        return round(cost, 8)

    def begin_request(self) -> None:
        """Persist uncertain exposure before each HTTP attempt, including provider retries."""
        self.outbound_call_count += 1
        self.unaccounted_call_count += 1
        if self.on_state_change is not None:
            self.on_state_change(self)

    def record(self, usage: LLMUsage) -> None:
        self.call_count += 1
        self.total_prompt_tokens += usage.prompt_tokens
        self.total_completion_tokens += usage.completion_tokens
        self.total_cache_hit_tokens += usage.prompt_cache_hit_tokens
        self.total_cache_miss_tokens += usage.prompt_cache_miss_tokens
        self.total_cost_usd = round(self.total_cost_usd + usage.estimated_cost_usd, 8)
        self.history.append(usage)
        if self.unaccounted_call_count:
            self.unaccounted_call_count -= 1
        if self.on_record is not None:
            self.on_record(self, usage)
        if self.on_state_change is not None:
            self.on_state_change(self)


class DeepSeekLLMProvider:
    """Direct httpx DeepSeek OpenAI-compatible chat/completions provider (ADR-003, SEC30)."""

    provider_name = "deepseek"

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str = "https://api.deepseek.com",
        model_name: str = "deepseek-chat",
        allow_external_llm: bool = False,
        cost_tracker: CostTracker | None = None,
        max_retries: int = 2,
        backoff_base_seconds: float = 0.5,
        transport: httpx.AsyncBaseTransport | None = None,
        thinking_mode: Literal["enabled", "disabled"] | None = None,
    ) -> None:
        self._api_key = api_key.strip()
        self._base_url = base_url.rstrip("/")
        self.model_name = model_name
        self._allow_external_llm = allow_external_llm
        self._cost_tracker = cost_tracker or CostTracker()
        self._max_retries = max(max_retries, 0)
        self._backoff_base_seconds = max(backoff_base_seconds, 0.0)
        self._transport = transport
        self._thinking_mode = thinking_mode

    @property
    def cost_tracker(self) -> CostTracker:
        return self._cost_tracker

    @classmethod
    def from_settings(
        cls,
        settings: Settings,
        *,
        cost_tracker: CostTracker | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> DeepSeekLLMProvider:
        # Release estimates use current peak list rates (2026-12-13), not the
        # historical V3 constants. Preserve explicitly supplied experimental trackers.
        # https://api-docs.deepseek.com/quick_start/pricing/
        release_peak_rates = {
            "deepseek-flash": (0.006, 0.30, 1.20),
            "deepseek-v4-pro": (0.044, 1.32, 3.96),
        }
        if cost_tracker is not None:
            tracker = cost_tracker
        elif settings.llm_model in release_peak_rates:
            hit, miss, output = release_peak_rates[settings.llm_model]
            tracker = CostTracker(
                max_cost_usd=settings.llm_max_cost_usd_per_run,
                cache_hit_usd_per_1m=hit,
                cache_miss_usd_per_1m=miss,
                output_usd_per_1m=output,
            )
        else:
            tracker = CostTracker(max_cost_usd=settings.llm_max_cost_usd_per_run)
        return cls(
            api_key=settings.deepseek_api_key.get_secret_value(),
            base_url=settings.llm_base_url,
            model_name=settings.llm_model,
            allow_external_llm=settings.allow_external_llm,
            cost_tracker=tracker,
            transport=transport,
            thinking_mode=settings.llm_thinking_mode,
        )

    def _validate_ready_for_call(self) -> None:
        # SEC30: hard kill-switch evaluated before any outbound network activity
        if not self._allow_external_llm:
            raise ServiceUnavailableError(
                "Đã tắt kết nối LLM bên ngoài (ALLOW_EXTERNAL_LLM=false).",
                code=DomainErrorCode.EXTERNAL_LLM_DISABLED,
            )
        upper_key = self._api_key.upper()
        if not self._api_key or any(upper_key.startswith(p) for p in _PLACEHOLDER_PREFIXES):
            raise ServiceUnavailableError(
                "Thiếu khóa cấu hình DEEPSEEK_API_KEY hợp lệ.",
                code=DomainErrorCode.SERVICE_UNAVAILABLE,
            )
        parsed = urlparse(self._base_url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ServiceUnavailableError(
                "LLM_BASE_URL cho DeepSeek phải sử dụng HTTPS hợp lệ.",
                code=DomainErrorCode.SERVICE_UNAVAILABLE,
            )
        self._cost_tracker.check_budget_before_call()

    def _build_payload(
        self,
        messages: list[LLMMessage],
        config: GenerationConfig,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": config.model or self.model_name,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "temperature": config.temperature,
            "max_tokens": config.max_tokens,
            "stream": False,
            "seed": config.seed,
        }
        if self._thinking_mode is not None:
            payload["thinking"] = {"type": self._thinking_mode}
        if config.json_mode:
            payload["response_format"] = {"type": "json_object"}
        return payload

    def _parse_usage(self, raw_usage: dict[str, Any]) -> LLMUsage:
        def count(name: str, default: int | None = None) -> int:
            value = raw_usage.get(name, default)
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                raise ValueError(f"Invalid or missing usage counter: {name}")
            return value

        prompt_tokens = count("prompt_tokens")
        completion_tokens = count("completion_tokens")
        total_tokens = count("total_tokens", prompt_tokens + completion_tokens)
        if total_tokens != prompt_tokens + completion_tokens:
            raise ValueError("Inconsistent total token usage")
        cache_hit = count("prompt_cache_hit_tokens", 0)
        cache_miss = count("prompt_cache_miss_tokens", prompt_tokens - cache_hit)
        if cache_hit == 0 and cache_miss == 0:
            cache_miss = prompt_tokens
        if cache_hit + cache_miss != prompt_tokens:
            raise ValueError("Cache token counts do not match prompt usage")
        cost = self._cost_tracker.estimate_usage_cost(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            cache_hit_tokens=cache_hit,
            cache_miss_tokens=cache_miss,
        )
        return LLMUsage(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            prompt_cache_hit_tokens=cache_hit,
            prompt_cache_miss_tokens=cache_miss,
            estimated_cost_usd=cost,
        )

    async def generate(
        self,
        messages: list[LLMMessage],
        config: GenerationConfig,
    ) -> LLMResult:
        self._validate_ready_for_call()

        endpoint = f"{self._base_url}/chat/completions"
        payload = self._build_payload(messages, config)
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        last_status: int | None = None
        started = time.perf_counter()

        async with httpx.AsyncClient(
            timeout=httpx.Timeout(float(config.timeout_seconds)),
            transport=self._transport,
        ) as client:
            for attempt in range(self._max_retries + 1):
                self._cost_tracker.check_budget_before_call()
                self._cost_tracker.begin_request()
                try:
                    response = await client.post(endpoint, headers=headers, json=payload)
                except httpx.TimeoutException as exc:
                    logger.warning(
                        "deepseek_request_timeout",
                        extra={"model": payload["model"], "attempt": attempt + 1},
                    )
                    raise DomainError(
                        code=DomainErrorCode.LLM_TIMEOUT,
                        message="Hết thời gian chờ phản hồi từ mô hình ngôn ngữ.",
                        status_code=504,
                    ) from exc
                except httpx.HTTPError as exc:
                    logger.warning(
                        "deepseek_transport_error",
                        extra={"model": payload["model"], "attempt": attempt + 1},
                    )
                    if attempt < self._max_retries:
                        await asyncio.sleep(self._backoff_base_seconds * (2**attempt))
                        continue
                    raise ServiceUnavailableError(
                        "Không thể kết nối tới dịch vụ mô hình ngôn ngữ.",
                        code=DomainErrorCode.SERVICE_UNAVAILABLE,
                    ) from exc

                last_status = response.status_code
                if response.status_code in {429, 500, 502, 503, 504}:
                    logger.warning(
                        "deepseek_retryable_status",
                        extra={
                            "status_code": response.status_code,
                            "attempt": attempt + 1,
                        },
                    )
                    if attempt < self._max_retries:
                        await asyncio.sleep(self._backoff_base_seconds * (2**attempt))
                        continue
                    raise ServiceUnavailableError(
                        "Dịch vụ mô hình ngôn ngữ tạm thời quá tải hoặc gián đoạn.",
                        code=DomainErrorCode.SERVICE_UNAVAILABLE,
                        details={"upstream_status": response.status_code},
                    )

                if response.status_code >= 400:
                    logger.error(
                        "deepseek_non_retryable_error",
                        extra={"status_code": response.status_code},
                    )
                    raise ServiceUnavailableError(
                        "Yêu cầu tới dịch vụ mô hình ngôn ngữ bị từ chối.",
                        code=DomainErrorCode.SERVICE_UNAVAILABLE,
                        details={"upstream_status": response.status_code},
                    )

                try:
                    data = response.json()
                except ValueError as exc:
                    raise DomainError(
                        code=DomainErrorCode.GENERATION_INVALID,
                        message="Phản hồi từ dịch vụ LLM không đúng định dạng mong đợi.",
                        status_code=502,
                    ) from exc

                # A successful response without usable usage is not a known zero-cost call.
                # Account a usable bill even if the choices payload later fails validation.
                usage = LLMUsage()
                raw_usage = data.get("usage") if isinstance(data, dict) else None
                if isinstance(raw_usage, dict):
                    try:
                        parsed_usage = self._parse_usage(raw_usage)
                    except (TypeError, ValueError, OverflowError):
                        pass
                    else:
                        if parsed_usage.prompt_tokens > 0 and parsed_usage.completion_tokens >= 0:
                            usage = parsed_usage
                            self._cost_tracker.record(usage)

                try:
                    choices = data["choices"]
                    first_choice = choices[0]
                    content = str(first_choice["message"]["content"])
                    finish_reason = first_choice.get("finish_reason")
                except (ValueError, KeyError, IndexError, TypeError) as exc:
                    raise DomainError(
                        code=DomainErrorCode.GENERATION_INVALID,
                        message="Phản hồi từ dịch vụ LLM không đúng định dạng mong đợi.",
                        status_code=502,
                    ) from exc

                elapsed_ms = round((time.perf_counter() - started) * 1000.0, 2)

                return LLMResult(
                    content=content,
                    model=str(data.get("model") or payload["model"]),
                    provider=self.provider_name,
                    usage=usage,
                    latency_ms=elapsed_ms,
                    finish_reason=str(finish_reason) if finish_reason is not None else None,
                )

        raise ServiceUnavailableError(
            "Dịch vụ mô hình ngôn ngữ không phản hồi thành công.",
            code=DomainErrorCode.SERVICE_UNAVAILABLE,
            details={"upstream_status": last_status},
        )


_CONTEXT_LABEL_RE = re.compile(r"^\[(?P<label>S\d+)\]\s+", re.MULTILINE)


class FakeLLMProvider:
    """Offline deterministic LLM provider for unit tests, PR CI, and local dev (A00-6, P2.06)."""

    provider_name = "fake"

    def __init__(
        self,
        *,
        scripted_responses: Sequence[str | Exception] | None = None,
        model_name: str = "fake-deterministic-llm",
    ) -> None:
        self.model_name = model_name
        self._queue: list[str | Exception] = list(scripted_responses or [])
        self.received_messages: list[list[LLMMessage]] = []
        self.call_count: int = 0

    async def generate(
        self,
        messages: list[LLMMessage],
        config: GenerationConfig,
    ) -> LLMResult:
        self.call_count += 1
        self.received_messages.append(list(messages))

        if self._queue:
            nxt = self._queue.pop(0)
            if isinstance(nxt, Exception):
                raise nxt
            content = nxt
        else:
            content = self._synthesize_grounded_response(messages)

        prompt_tok = sum(max(1, len(m.content) // 4) for m in messages)
        comp_tok = max(1, len(content) // 4)
        return LLMResult(
            content=content,
            model=self.model_name,
            provider=self.provider_name,
            usage=LLMUsage(
                prompt_tokens=prompt_tok,
                completion_tokens=comp_tok,
                total_tokens=prompt_tok + comp_tok,
                prompt_cache_hit_tokens=0,
                prompt_cache_miss_tokens=prompt_tok,
                estimated_cost_usd=0.0,
            ),
            latency_ms=0.5,
            finish_reason="stop",
        )

    def _synthesize_grounded_response(self, messages: list[LLMMessage]) -> str:
        user_msg = messages[-1].content if messages else ""
        labels = _CONTEXT_LABEL_RE.findall(user_msg)
        if not labels:
            return json.dumps(
                {"status": "insufficient_evidence", "answer": "", "citation_ids": []},
                ensure_ascii=False,
            )
        first_label = labels[0]
        # Extract the first substantive body line within [S1] (skipping bare headings).
        marker = f"[{first_label}]"
        idx = user_msg.find(marker)
        snippet = ""
        if idx >= 0:
            after = user_msg[idx:]
            raw_lines = [ln.strip() for ln in after.splitlines() if ln.strip()]
            body_lines: list[str] = []
            for ln in raw_lines[1:]:
                if ln.startswith(("[S", "Câu hỏi")):
                    break
                if ln.startswith("Nội dung:"):
                    continue
                body_lines.append(ln)
            if body_lines:
                chosen = body_lines[0]
                if (
                    len(body_lines) > 1
                    and len(chosen) <= 80
                    and not chosen.endswith((".", "!", "?", ":", ";"))
                ):
                    chosen = body_lines[1]
                snippet = chosen.rstrip(". ")[:240]
        answer_text = (
            f"Theo tài liệu nội bộ: {snippet} [{first_label}]."
            if snippet
            else f"Thông tin được ghi nhận từ tài liệu nội bộ [{first_label}]."
        )
        return json.dumps(
            {
                "status": "answered",
                "answer": answer_text,
                "citation_ids": [first_label],
            },
            ensure_ascii=False,
        )
