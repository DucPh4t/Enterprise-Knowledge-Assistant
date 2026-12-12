"""Temporary loopback benchmark transport; never registered in the product API.

Real PG-backed fixture principals are supplied by the runner. JWT/login are outside
this timing probe; production ChatStream, response, SSE parser and Chromium paint
opportunities are inside it. No model answer or human rubric is exported/modified.
"""

from __future__ import annotations

import asyncio
import json
import math
import socket
import subprocess
from pathlib import Path
from typing import Any
from uuid import UUID, uuid4


def empty_observation() -> dict[str, Any]:
    return dict(
        time_to_first_progress_ms=None,
        time_to_first_visible_answer_ms=None,
        browser_total_ms=None,
        done=False,
        error=None,
    )


def process_tree_memory(rows: list[tuple[int, int, int]], roots: list[int]) -> dict[str, Any]:
    selected = set(roots)
    while True:
        descendants = {pid for pid, ppid, _ in rows if ppid in selected}
        if descendants.issubset(selected):
            break
        selected.update(descendants)
    present = sorted(pid for pid, _, _ in rows if pid in selected)
    return {"pids": present, "rss_mb": sum(rss for pid, _, rss in rows if pid in selected) / 1024}


def sample_memory(roots: list[int]) -> dict[str, Any]:
    output = subprocess.check_output(["/bin/ps", "-axo", "pid=,ppid=,rss="], text=True)
    rows = [tuple(map(int, line.split())) for line in output.splitlines() if line.strip()]
    return process_tree_memory(rows, roots)


def validate_observation(value: dict[str, Any]) -> dict[str, Any]:
    fields = ("time_to_first_progress_ms", "time_to_first_visible_answer_ms", "browser_total_ms")
    times = [value.get(key) for key in fields]
    if (
        not value.get("done")
        or value.get("error")
        or any(not isinstance(t, (int, float)) or not math.isfinite(t) or t < 0 for t in times)
        or times != sorted(times)
    ):
        raise ValueError("Incomplete or misordered browser SSE observation")
    return value


class BrowserLatencyProbe:
    def __init__(self, chat: Any, principals: dict[str, Any]) -> None:
        self.chat = chat
        self.principals = principals
        self.server: Any = None
        self.task: Any = None
        self.process: Any = None
        self.browser_version: str | None = None

    async def start(self) -> None:
        import uvicorn
        from fastapi import FastAPI, Request
        from fastapi.responses import HTMLResponse, Response

        from app.api.v1.conversations import ValidatedChatResponse
        from app.services.chat_stream import open_chat_stream

        root = Path(__file__).resolve().parents[1]
        script = root / "evaluation/browser_latency_probe.mjs"
        bundle = await asyncio.create_subprocess_exec(
            "node", str(script), "--bundle", cwd=root, stdout=asyncio.subprocess.PIPE
        )
        parser_js, _ = await bundle.communicate()
        if bundle.returncode:
            raise RuntimeError("Could not bundle the existing product SSE parser")
        app = FastAPI()

        @app.get("/")
        async def page():
            return HTMLResponse('<!doctype html><meta charset="utf-8"><div id="answer"></div>')

        @app.get("/parser.js")
        async def parser():
            return Response(parser_js, media_type="application/javascript")

        # Do not use postponed local Request annotation (FastAPI resolves module globals).
        async def probe(request):
            payload = await request.json()
            stream = await open_chat_stream(
                self.chat,
                self.principals[payload["principal_fixture"]],
                conversation_id=UUID(payload["conversation_id"]),
                question=payload["question"],
                client_request_id=uuid4(),
                trace_request_id=uuid4(),
                retrieval_mode="R3",
            )
            return ValidatedChatResponse(stream)

        probe.__annotations__["request"] = Request
        app.post("/probe")(probe)
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        self.server = uvicorn.Server(uvicorn.Config(app, log_config=None, access_log=False))
        self.task = asyncio.create_task(self.server.serve(sockets=[sock]))
        for _ in range(200):
            if self.server.started:
                break
            if self.task.done():
                await self.task
                raise RuntimeError("Benchmark transport stopped during startup")
            await asyncio.sleep(0.01)
        if not self.server.started:
            raise RuntimeError("Benchmark transport startup timeout")
        self.process = await asyncio.create_subprocess_exec(
            "node",
            str(script),
            f"http://127.0.0.1:{port}",
            cwd=root,
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
        )
        ready = await asyncio.wait_for(self.process.stdout.readline(), timeout=30)
        info = json.loads(ready)
        if not info.get("ready"):
            raise RuntimeError("Chromium probe did not become ready")
        self.browser_version = info["browser_version"]

    async def measure(self, *, fixture: str, conversation_id: Any, question: str) -> dict[str, Any]:
        self.process.stdin.write(
            (
                json.dumps(
                    dict(
                        principal_fixture=fixture,
                        conversation_id=str(conversation_id),
                        question=question,
                    )
                )
                + "\n"
            ).encode()
        )
        await self.process.stdin.drain()
        line = await asyncio.wait_for(self.process.stdout.readline(), timeout=250)
        return validate_observation(json.loads(line))

    async def close(self) -> None:
        if self.process:
            self.process.stdin.close()
            try:
                await asyncio.wait_for(self.process.wait(), timeout=10)
            except TimeoutError:
                self.process.kill()
                await self.process.wait()
        if self.server:
            self.server.should_exit = True
        if self.task:
            await asyncio.wait_for(self.task, timeout=10)
