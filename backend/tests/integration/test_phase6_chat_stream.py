"""Validated SSE delivery checkpoints against isolated PostgreSQL and Milvus."""

from __future__ import annotations

import asyncio
import json
import threading
from uuid import UUID, uuid4

import pytest
from sqlalchemy import delete, select, text

from app.api.deps import get_current_principal, get_stream_principal
from app.db.models import Document, DocumentVersion, Message, MessageSource
from app.services.authz import AuthorizationService
from tests.integration.test_phase4_pg_milvus import _upload_md
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]
QUESTION = "What is the annual leave policy?"


@pytest.fixture(autouse=True)
def _stream_test_principal(phase4_env, monkeypatch):
    overrides = phase4_env["client"].app.dependency_overrides
    monkeypatch.setitem(overrides, get_stream_principal, overrides[get_current_principal])


def _seed(env):
    ids = env["ids"]
    for title, group in (("Leave", "g_all"), ("Leave appendix", "g_hr")):
        _upload_md(
            env["client"],
            ids["admin"],
            title,
            [ids[group]],
            "# Annual leave\n\nEmployees receive twelve days of annual leave every year.",
        )
        assert env["worker"].run_once()
    with env["sf"]() as s:
        principal, _ = AuthorizationService().resolve_principal(s, ids["emp_hr"])
        cid = env["chat_service"].create_conversation(s, principal).id
        s.commit()
    return principal, cid


def _event(frame: str):
    if frame == ": ping\n\n":
        return "ping", {}
    head, payload = frame.removesuffix("\n\n").split("\n")
    return head.removeprefix("event: "), json.loads(payload.removeprefix("data: "))


def _post(env, cid, rid):
    return env["client"].post(
        f"/api/v1/conversations/{cid}/messages/stream",
        headers={"X-Dev-User-Id": str(env["ids"]["emp_hr"])},
        json={"question": QUESTION, "client_request_id": str(rid), "retrieval_mode": "R0"},
    )


def _open(env, principal, cid, rid):
    from app.services.chat_stream import open_chat_stream

    return open_chat_stream(
        env["chat_service"],
        principal,
        conversation_id=cid,
        question=QUESTION,
        client_request_id=rid,
        trace_request_id=uuid4(),
        retrieval_mode="R0",
    )


def test_http_frame_order_schema_replay_and_admission(phase4_env):
    env = phase4_env
    principal, cid = _seed(env)
    rid = uuid4()
    path = f"/api/v1/conversations/{cid}/messages"
    headers = {"X-Dev-User-Id": principal.user_id}
    body = {"question": QUESTION, "client_request_id": str(rid), "retrieval_mode": "R0"}
    response = _post(env, cid, rid)
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    assert response.headers["cache-control"] == "no-store"
    assert response.headers["x-accel-buffering"] == "no"
    frames = [_event(frame) for frame in response.text.strip().split("\n\n")]
    events = [name for name, _ in frames]
    assert events[:3] == ["meta", "progress", "progress"]
    assert [frames[i][1]["stage"] for i in (1, 2)] == ["retrieving", "generating"]
    assert set(events[3:-2]) == {"delta"}
    assert events[-2:] == ["citations", "done"]
    mid = frames[0][1]["message_id"]
    assert frames[-1][1]["message_id"] == mid
    replay = env["client"].post(path, headers=headers, json=body).json()
    history = env["client"].get(path, headers=headers).json()["items"][-1]
    items = frames[-2][1]["items"]
    assert items == replay["citations"] == history["citations"]
    assert items[0]["source_path"] == f"/api/v1/messages/{mid}/sources/S1"
    assert "".join(p["text"] for n, p in frames if n == "delta") == replay["answer"]
    for status, who, question in (
        (422, headers, " "),
        (409, headers, "Another question?"),
        (404, {"X-Dev-User-Id": str(env["ids"]["emp_fin"])}, QUESTION),
    ):
        err = env["client"].post(path + "/stream", headers=who, json={**body, "question": question})
        assert err.status_code == status
        assert err.headers["content-type"].startswith("application/json")


@pytest.mark.parametrize(
    "change,after,code",
    [
        ("acl", "delta", "ACCESS_REVOKED"),
        ("version", "delta", "SOURCE_VERSION_CHANGED"),
        ("delete", "citations", "INTERRUPTED"),
        ("account", "citations", "ACCESS_REVOKED"),
    ],
)
def test_each_delivery_checkpoint_and_historical_replay(phase4_env, change, after, code):
    env = phase4_env
    principal, cid = _seed(env)
    rid = uuid4()

    async def check():
        stream = await _open(env, principal, cid, rid)
        frames = stream.events()
        mid = None
        async for frame in frames:
            kind, data = _event(frame)
            if kind == "meta":
                mid = UUID(data["message_id"])
            if kind != after:
                continue
            with env["sf"]() as s:
                assert s.get(Message, mid).status == "completed"
                rows = list(s.scalars(select(MessageSource).where(MessageSource.message_id == mid)))
                assert len(rows) == 2
                uncited = next(row for row in rows if not row.is_cited)
                from app.db.models import Chunk, DocumentACL, User

                ver = s.get(DocumentVersion, s.get(Chunk, uncited.chunk_id).version_id)
                if change == "acl":
                    s.execute(delete(DocumentACL).where(DocumentACL.document_id == ver.document_id))
                elif change == "version":
                    ver.status = "SUPERSEDED"
                    ver.active_index_generation_id = None
                    s.get(Document, ver.document_id).active_version_id = None
                elif change == "account":
                    s.get(User, UUID(principal.user_id)).is_active = False
                else:
                    env["chat_service"].delete_conversation(s, principal, cid)
                s.commit()
            break
        tail = [_event(frame) async for frame in frames]
        assert [name for name, _ in tail] == ["error"]
        assert tail[0][1]["code"] == code
        with env["sf"]() as s:
            assert s.get(Message, mid).status == "completed"
        if change in ("acl", "version"):
            replay = await _open(env, principal, cid, rid)
            result = [_event(frame) async for frame in replay.events()]
            expected = "redacted" if change == "acl" else "stale"
            assert (
                result[0][1]["visibility_status"] == result[-1][1]["visibility_status"] == expected
            )
            assert result[-1][0] == "done" and result[-1][1]["message_id"] == str(mid)
            if change == "acl":
                assert result[-2][1]["items"] == []
                assert (
                    "".join(p["text"] for n, p in result if n == "delta")
                    == "Nội dung không còn khả dụng."
                )

    asyncio.run(check())


@pytest.mark.parametrize("reason", ["disconnect", "deadline"])
def test_blocked_source_flush_rolls_back_completion(phase4_env, reason, monkeypatch):
    from app.core.errors import DomainError

    env = phase4_env
    chat = env["chat_service"]
    principal, cid = _seed(env)
    rid = uuid4()
    settings = chat._settings.model_copy(
        update={"chat_request_timeout_seconds": 3, "db_lock_timeout_seconds": 12}
    )
    monkeypatch.setattr(chat, "_settings", settings)

    async def run():
        stream = await _open(env, principal, cid, rid)
        turn = stream.reservation
        with env["sf"]() as blocker:
            blocker.execute(text("LOCK TABLE message_sources IN SHARE MODE"))
            generation = asyncio.create_task(
                chat.generate_reserved(
                    principal,
                    turn,
                    conversation_id=cid,
                    question=QUESTION,
                    client_request_id=rid,
                    retrieval_mode="R0",
                )
            )
            # Wait until PostgreSQL itself is blocking the provenance INSERT.
            async with asyncio.timeout(5):
                while not blocker.scalar(
                    text(
                        "SELECT EXISTS (SELECT 1 FROM pg_locks WHERE "
                        "relation = 'message_sources'::regclass AND mode = 'RowExclusiveLock' "
                        "AND NOT granted)"
                    )
                ):
                    await asyncio.sleep(0.01)
            if reason == "disconnect":
                turn.cancelled.set()
            else:
                with pytest.raises(DomainError) as expiry:
                    await asyncio.wait_for(asyncio.shield(generation), 5)
                assert expiry.value.code.value == "LLM_TIMEOUT"
        await asyncio.gather(generation, return_exceptions=True)
        await asyncio.gather(*chat._failure_writes)
        with env["sf"]() as s:
            msg = s.get(Message, turn.message_id)
            expected = "INTERRUPTED" if reason == "disconnect" else "LLM_TIMEOUT"
            assert (msg.status, msg.error_code, msg.content) == ("failed", expected, "")
            assert not s.scalars(
                select(MessageSource).where(MessageSource.message_id == msg.id)
            ).all()
        replay = _post(env, cid, rid)
        assert replay.status_code == (409 if reason == "disconnect" else 504)
        assert replay.json()["error"]["code"] == expected

    asyncio.run(run())


@pytest.mark.parametrize("initial_transport", ["json", "sse"])
def test_vietnamese_abstention_in_new_and_historical_turns(phase4_env, initial_transport):
    env = phase4_env
    client = env["client"]
    headers = {"X-Dev-User-Id": str(env["ids"]["emp_hr"])}
    cid = client.post("/api/v1/conversations", headers=headers, json={}).json()["id"]
    path = f"/api/v1/conversations/{cid}/messages"
    body = {"question": "Quy định nghỉ phép là gì?", "client_request_id": str(uuid4())}
    expected = "Tôi chưa tìm thấy đủ thông tin trong các tài liệu bạn có thể truy cập."

    def answer(transport):
        if transport == "json":
            resp = client.post(path, headers=headers, json=body)
            assert resp.status_code == 200
            data = resp.json()
            assert data["answer_status"] == "insufficient_evidence"
            return data["answer"]
        resp = client.post(path + "/stream", headers=headers, json=body)
        assert resp.status_code == 200
        frames = [_event(f) for f in resp.text.strip().split("\n\n")]
        assert frames[-1][0] == "done" and frames[-1][1]["answer_status"] == "insufficient_evidence"
        return "".join(data["text"] for event, data in frames if event == "delta")

    assert answer(initial_transport) == expected
    with env["sf"]() as s:
        # Historical rows use the original generation wording.
        msg = s.scalar(
            select(Message).where(Message.conversation_id == UUID(cid), Message.role == "assistant")
        )
        msg.content = (
            "Tôi không có đủ thông tin từ các tài liệu được phép truy cập để trả lời câu hỏi này."
        )
        s.commit()
    history = client.get(path, headers=headers).json()["items"]
    assert history[-1]["answer"] == expected
    assert answer("sse") == answer("json") == expected


def test_blocking_retrieval_heartbeat_disconnect_fences_late_work(phase4_env, monkeypatch):
    env = phase4_env
    principal, cid = _seed(env)
    rid = uuid4()
    entered, release = threading.Event(), threading.Event()
    chat = env["chat_service"]
    original = chat._retriever.search

    def held(*args):
        entered.set()
        assert release.wait(10)
        return original(*args)

    monkeypatch.setattr(chat._retriever, "search", held)

    async def run():
        stream = await _open(env, principal, cid, rid)
        import app.services.chat_stream as streaming

        monkeypatch.setattr(streaming, "HEARTBEAT_SECONDS", 0.02)
        frames = stream.events()
        meta = _event(await anext(frames))[1]
        mid = UUID(meta["message_id"])
        assert meta["turn_index"] == 2
        assert _event(await anext(frames))[1]["stage"] == "retrieving"
        try:
            while not entered.is_set():
                assert _event(await asyncio.wait_for(anext(frames), 2))[0] == "ping"
            assert _event(await asyncio.wait_for(anext(frames), 2))[0] == "ping"
            with env["sf"]() as s:
                assert s.get(Message, mid).status == "pending"
            await frames.aclose()
            with env["sf"]() as s:
                assert (s.get(Message, mid).status, s.get(Message, mid).error_code) == (
                    "failed",
                    "INTERRUPTED",
                )
        finally:
            release.set()
        assert chat._llm.call_count == 0

    asyncio.run(run())
    replay = _post(env, cid, rid)
    assert replay.status_code == 409 and replay.json()["error"]["code"] == "INTERRUPTED"
    assert _post(env, cid, uuid4()).status_code == 200


def test_conversation_list_cursor_traverses_equal_timestamps(phase4_env):
    from app.db.models import Conversation

    env = phase4_env
    headers = {"X-Dev-User-Id": str(env["ids"]["emp_hr"])}
    ids = [uuid4() for _ in range(4)]
    with env["sf"]() as s:
        for cid in ids:
            s.add(Conversation(id=cid, owner_id=env["ids"]["emp_hr"], title="Policy discussion"))
        s.commit()
    url = "/api/v1/conversations"
    first = env["client"].get(url, headers=headers, params={"limit": 2}).json()
    cursor = first["next_cursor"]
    assert cursor
    second = env["client"].get(url, headers=headers, params={"limit": 2, "cursor": cursor}).json()
    assert second["next_cursor"] is None
    assert [i["id"] for i in first["items"] + second["items"]] == sorted(
        map(str, ids), reverse=True
    )
    assert env["client"].get(url, headers=headers, params={"cursor": "garbage"}).status_code == 422


def test_tcp_disconnect_cancels_late_commit_and_keeps_completed_result(phase4_env, monkeypatch):
    """Exercise real Uvicorn socket disconnect while a DB completion thread is still live."""
    import socket
    import time

    import httpx
    import uvicorn

    env = phase4_env
    principal, cid = _seed(env)
    chat = env["chat_service"]
    entered, release, exited = threading.Event(), threading.Event(), threading.Event()
    original = chat._commit_completion

    def delayed_commit(**kwargs):
        entered.set()
        try:
            assert release.wait(15)
            return original(**kwargs)
        finally:
            exited.set()

    monkeypatch.setattr(chat, "_commit_completion", delayed_commit)
    config = uvicorn.Config(env["client"].app, log_level="warning", lifespan="off")
    server = uvicorn.Server(config)
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        thread = threading.Thread(target=server.run, kwargs={"sockets": [listener]}, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + 5
            while not server.started and time.monotonic() < deadline:
                time.sleep(0.01)
            assert server.started
            url = f"http://127.0.0.1:{listener.getsockname()[1]}/api/v1/conversations/{cid}/messages/stream"
            headers = {"X-Dev-User-Id": principal.user_id}

            def send_until(event, rid):
                body = {"question": QUESTION, "client_request_id": str(rid), "retrieval_mode": "R0"}
                with httpx.stream("POST", url, json=body, headers=headers, timeout=8) as response:
                    assert response.status_code == 200
                    for line in response.iter_lines():
                        if line == "event: " + event:
                            if event == "meta":
                                assert entered.wait(8)
                            return
                pytest.fail(f"missing {event}")

            first = uuid4()
            send_until("meta", first)
            deadline = time.monotonic() + 6
            while True:
                with env["sf"]() as s:
                    m = s.scalar(
                        select(Message).where(
                            Message.client_request_id == first, Message.role == "assistant"
                        )
                    )
                    if m.status != "pending" or time.monotonic() >= deadline:
                        assert (m.status, m.error_code) == ("failed", "INTERRUPTED")
                        break
                time.sleep(0.02)
            release.set()
            assert exited.wait(6)
            assert _post(env, cid, first).json()["error"]["code"] == "INTERRUPTED"
            second = uuid4()
            send_until("delta", second)
            replay = _post(env, cid, second)
            assert replay.status_code == 200
            assert _event(replay.text.strip().split("\n\n")[-1])[0] == "done"
            with env["sf"]() as s:
                messages = list(
                    s.scalars(select(Message).where(Message.client_request_id == second))
                )
                assert len(messages) == 2 and all(m.status == "completed" for m in messages)
        finally:
            release.set()
            server.should_exit = True
            thread.join(timeout=10)


def test_superseded_inherited_only_source_fences_new_completion(phase4_env, monkeypatch):
    from app.db.models import Chunk

    env = phase4_env
    _, cid = _seed(env)
    chat = env["chat_service"]
    first = _post(env, cid, uuid4())
    assert _event(first.text.strip().split("\n\n")[-1])[0] == "done"
    monkeypatch.setattr(chat, "_settings", chat._settings.model_copy(update={"context_top_k": 1}))
    original = chat._commit_completion

    def supersede(**kwargs):
        direct = {c.chunk_id for c in kwargs["direct_chunks"]}
        (inherited_only,) = set(kwargs["inherited_cids"]) - direct
        with env["sf"]() as s:
            version = s.get(DocumentVersion, s.get(Chunk, inherited_only).version_id)
            version.status = "SUPERSEDED"
            version.active_index_generation_id = None
            s.get(Document, version.document_id).active_version_id = None
            s.commit()
        return original(**kwargs)

    monkeypatch.setattr(chat, "_commit_completion", supersede)
    rid = uuid4()
    response = _post(env, cid, rid)
    frames = [_event(f) for f in response.text.strip().split("\n\n")]
    assert all(name not in ("delta", "done") for name, _ in frames)
    with env["sf"]() as s:
        msg = s.scalar(
            select(Message).where(Message.client_request_id == rid, Message.role == "assistant")
        )
        assert (msg.status, msg.error_code) == ("failed", "INTERRUPTED")


def test_capacity_error_before_opening_stream_has_retry_after(phase4_env, monkeypatch):
    env = phase4_env
    chat = env["chat_service"]
    monkeypatch.setattr(
        chat, "_settings", chat._settings.model_copy(update={"chat_max_inflight_global": 1})
    )
    with env["sf"]() as s:
        p1, _ = AuthorizationService().resolve_principal(s, env["ids"]["emp_hr"])
        p2, _ = AuthorizationService().resolve_principal(s, env["ids"]["emp_fin"])
        cid = chat.create_conversation(s, p1).id
        other = chat.create_conversation(s, p2).id
        s.commit()

    async def run():
        stream = await _open(env, p2, other, uuid4())
        try:
            rejected = await asyncio.to_thread(_post, env, cid, uuid4())
            assert rejected.status_code == 429
            assert rejected.json()["error"]["code"] == "CHAT_CAPACITY_EXCEEDED"
            assert int(rejected.headers["retry-after"]) > 0
        finally:
            await stream.close()

    asyncio.run(run())
