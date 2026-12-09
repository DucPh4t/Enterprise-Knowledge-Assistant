"""Exercise upload limits through the real ASGI stack and multipart parser."""

from __future__ import annotations

import asyncio
import json
import tempfile
from collections.abc import Sequence
from typing import Any
from uuid import uuid4

import pytest
import starlette.formparsers
from fastapi import FastAPI

from app.core.config import Settings
from app.main import create_app


def _app(**limits: int) -> FastAPI:
    return create_app(Settings(app_env="test", allow_external_llm=False, **limits))


def _multipart(parts: Sequence[tuple[str, str | None, bytes]]) -> bytes:
    body = bytearray()
    for name, filename, data in parts:
        body.extend(b'--test-boundary\r\nContent-Disposition: form-data; name="')
        body.extend(name.encode())
        body.extend(b'"')
        if filename is not None:
            body.extend(b'; filename="' + filename.encode() + b'"')
        body.extend(b"\r\n\r\n" + data + b"\r\n")
    body.extend(b"--test-boundary--\r\n")
    return bytes(body)


async def _request(
    app: FastAPI,
    chunks: Sequence[bytes],
    *,
    headers: Sequence[tuple[bytes, bytes]] = (),
    delays: Sequence[float] = (),
    path: str = "/api/v1/documents",
) -> tuple[int, dict[str, Any], int]:
    messages: list[dict[str, Any]] = []
    reads = 0

    async def receive() -> dict[str, Any]:
        nonlocal reads
        index = reads
        reads += 1
        if index >= len(chunks):
            await asyncio.Event().wait()
        if index < len(delays):
            await asyncio.sleep(delays[index])
        return {"type": "http.request", "body": chunks[index], "more_body": index < len(chunks) - 1}

    async def send(message: dict[str, Any]) -> None:
        messages.append(message)

    await app(
        {
            "type": "http",
            "asgi": {"version": "3.0", "spec_version": "2.4"},
            "http_version": "1.1",
            "method": "POST",
            "scheme": "http",
            "path": path,
            "raw_path": path.encode(),
            "query_string": b"",
            "root_path": "",
            "server": ("test", 80),
            "client": ("test", 1),
            "headers": [
                (b"content-type", b"multipart/form-data; boundary=test-boundary"),
                *headers,
            ],
        },
        receive,
        send,
    )
    start = next(message for message in messages if message["type"] == "http.response.start")
    body = b"".join(message.get("body", b"") for message in messages)
    payload = json.loads(body)
    assert payload["error"]["request_id"]
    assert dict(start["headers"])[b"x-request-id"].decode() == payload["error"]["request_id"]
    return start["status"], payload, reads


@pytest.fixture
def spooled_files(monkeypatch: pytest.MonkeyPatch) -> list[Any]:
    files: list[Any] = []

    def create_spool(*args: Any, **kwargs: Any) -> Any:
        # The parser owns and closes this resource; assertions inspect it afterward.
        file = tempfile.SpooledTemporaryFile(*args, **kwargs)  # noqa: SIM115
        file.written_bytes = 0
        original_write = file.write

        def write(data: bytes) -> int:
            file.written_bytes += len(data)
            return original_write(data)

        file.write = write
        files.append(file)
        return file

    monkeypatch.setattr(starlette.formparsers, "SpooledTemporaryFile", create_spool)
    return files


@pytest.mark.parametrize("path", ["/api/v1/documents", f"/api/v1/documents/{uuid4()}/versions"])
@pytest.mark.parametrize("headers", [(), ((b"content-length", b"1"),)])
def test_chunked_actual_byte_limit_stops_before_oversized_chunk_is_spooled(
    path: str,
    spooled_files: list[Any],
    headers: Sequence[tuple[bytes, bytes]],
) -> None:
    first = _multipart([("file", "test.pdf", b"small")]).split(b"\r\n--test-boundary--")[0]
    status, body, reads = asyncio.run(
        _request(
            _app(max_upload_bytes=512, max_http_upload_bytes=1024),
            [first, b"x" * 2048, b"never read"],
            path=path,
            headers=headers,
        )
    )

    assert status == 413
    assert body["error"]["code"] == "UPLOAD_TOO_LARGE"
    assert reads == 2
    assert len(spooled_files) == 1
    assert spooled_files[0].written_bytes <= 5
    assert spooled_files[0].closed


def test_excessive_content_length_rejects_without_reading_or_spooling(
    spooled_files: list[Any],
) -> None:
    status, body, reads = asyncio.run(
        _request(
            _app(max_upload_bytes=512, max_http_upload_bytes=1024),
            [b"never read"],
            headers=[(b"content-length", b"1025")],
        )
    )

    assert status == 413
    assert body["error"]["code"] == "UPLOAD_TOO_LARGE"
    assert reads == 0
    assert spooled_files == []


@pytest.mark.parametrize(
    "extra",
    [
        ("file", "second.pdf", b"second"),
        ("metadata", None, b"{}"),
        ("unexpected", None, b"{}"),
    ],
)
def test_extra_multipart_parts_are_rejected_and_spools_closed(
    extra: tuple[str, str | None, bytes],
    spooled_files: list[Any],
) -> None:
    raw = _multipart([("file", "first.pdf", b"first"), ("metadata", None, b"{}"), extra])
    status, body, _ = asyncio.run(_request(_app(), [raw]))

    assert status == 422
    assert body["error"]["code"] == "VALIDATION_ERROR"
    assert len(spooled_files) == 1
    assert spooled_files[0].closed


def test_metadata_limit_is_enforced_while_parsing(spooled_files: list[Any]) -> None:
    first = _multipart([("file", "first.pdf", b"first"), ("metadata", None, b"x" * 65537)])
    status, body, reads = asyncio.run(_request(_app(), [first, b"never read"]))

    assert status == 422
    assert body["error"]["code"] == "VALIDATION_ERROR"
    assert reads == 1
    assert len(spooled_files) == 1
    assert spooled_files[0].closed


def test_upload_deadline_covers_entire_body_and_closes_spool(spooled_files: list[Any]) -> None:
    first = _multipart([("file", "test.pdf", b"first")]).split(b"\r\n--test-boundary--")[0]
    status, body, reads = asyncio.run(
        _request(
            _app(upload_timeout_seconds=1),
            [first, b"next", b"late"],
            delays=[0, 0.6, 0.6],
        )
    )

    assert status == 409
    assert body["error"]["code"] == "RESOURCE_BUSY"
    assert reads == 3
    assert len(spooled_files) == 1
    assert spooled_files[0].closed
