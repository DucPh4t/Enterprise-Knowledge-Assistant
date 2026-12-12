"""Real loopback HTTP/Chromium transport with offline generation and isolated PG/Milvus."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

import pytest

from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env
from tests.integration.test_phase6_chat_stream import _seed

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


def test_chromium_probe_uses_production_stream_and_parser(phase4_env):
    from evaluation.browser_latency_probe import BrowserLatencyProbe

    principal, cid = _seed(phase4_env)

    async def run():
        probe = BrowserLatencyProbe(phase4_env["chat_service"], {"fixture": principal})
        try:
            await probe.start()
            result = await probe.measure(
                fixture="fixture",
                conversation_id=cid,
                question="What is the annual leave policy?",
            )
            assert result["done"] and not result["error"]
            assert (
                0
                <= result["time_to_first_progress_ms"]
                <= result["time_to_first_visible_answer_ms"]
            )
            assert result["time_to_first_visible_answer_ms"] <= result["browser_total_ms"]
            assert probe.browser_version
        finally:
            await probe.close()

    asyncio.run(run())
