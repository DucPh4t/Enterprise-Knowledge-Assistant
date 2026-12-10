"""Real authenticated stream and JSON share the user chat admission rate limit."""

from uuid import uuid4

import pytest
from sqlalchemy import func, select

from app.db.models import Message
from app.providers.llm import FakeLLMProvider
from app.retrieval.pg_repository import PgChunkRepository
from app.services.chat import ChatService
from tests.integration.test_phase5_admin import admin_env as admin_env
from tests.integration.test_phase5_rate_limits import _client, _limited, _login
from tests.integration.test_phase5_rate_limits import rate_env as rate_env

pytestmark = pytest.mark.integration_core


def _install_chat(env):
    env["app"].state.chat_service = ChatService(
        session_factory=env["sf"],
        authz=env["authz"],
        chunk_repo=PgChunkRepository(env["sf"]),
        retriever=None,
        llm_provider=FakeLLMProvider(),
        settings=env["settings"],
    )


def test_replay_returns_authentication_connection_before_delivery(rate_env, monkeypatch):
    env = rate_env
    _install_chat(env)
    chat = env["app"].state.chat_service
    client = _client(env, 1)
    bearer = {"Authorization": "Bearer " + _login(client).json()["access_token"]}
    cid = client.post("/api/v1/conversations", headers=bearer, json={}).json()["id"]
    path = f"/api/v1/conversations/{cid}/messages"
    body = {"question": "How many days?", "client_request_id": str(uuid4())}
    assert client.post(path, headers=bearer, json=body).status_code == 200
    with env["sf"]() as session:
        pool = session.get_bind().pool
    original = chat.read_delivery_view
    checked_out = []

    def checkpoint(*args):
        checked_out.append(pool.checkedout())
        return original(*args)

    monkeypatch.setattr(chat, "read_delivery_view", checkpoint)
    replay = client.post(path + "/stream", headers=bearer, json=body)
    assert replay.status_code == 200 and "event: done" in replay.text
    assert checked_out and set(checked_out) == {0}


def test_stream_and_json_share_chat_limit(rate_env):
    env = rate_env
    _install_chat(env)
    client = _client(env, 1)
    bearer = {"Authorization": "Bearer " + _login(client).json()["access_token"]}
    cid = client.post("/api/v1/conversations", headers=bearer, json={}).json()["id"]
    path = f"/api/v1/conversations/{cid}/messages"
    for suffix in ("/stream", ""):
        response = client.post(
            path + suffix,
            headers=bearer,
            json={"question": "How many days?", "client_request_id": str(uuid4())},
        )
        assert response.status_code == 200
    _limited(
        client.post(
            path + "/stream",
            headers=bearer,
            json={"question": "How many days?", "client_request_id": str(uuid4())},
        )
    )
    with env["sf"]() as s:
        assert s.scalar(select(func.count()).select_from(Message)) == 4


@pytest.mark.parametrize("revocation", ["expiry", "logout"])
def test_stream_rechecks_authenticated_credential_after_citations(
    rate_env, revocation, monkeypatch
):
    import asyncio
    import json
    from datetime import UTC, datetime, timedelta
    from uuid import UUID

    from app.services.chat_stream import open_chat_stream

    env = rate_env
    chat = ChatService(
        session_factory=env["sf"],
        authz=env["authz"],
        chunk_repo=PgChunkRepository(env["sf"]),
        retriever=None,
        llm_provider=FakeLLMProvider(),
        settings=env["settings"],
    )
    auth = env["app"].state.auth_service
    client = _client(env, 1)
    access = _login(client).json()["access_token"]
    with env["sf"]() as s:
        p = auth.authenticate(s, access)
        cid = chat.create_conversation(s, p).id
        s.commit()

    async def run():
        stream = await open_chat_stream(
            chat,
            p,
            conversation_id=cid,
            question="What is the policy?",
            client_request_id=uuid4(),
            trace_request_id=uuid4(),
            retrieval_mode="R0",
        )
        frames = stream.events()
        async for frame in frames:
            if frame.startswith("event: citations"):
                break
        if revocation == "expiry":
            from app.security.tokens import AccessTokenCodec

            # Advance to the verified token's absolute expiry while the session family stays live.
            expires = AccessTokenCodec(env["settings"]).decode(access).expires_at

            class AfterExpiry(datetime):
                @classmethod
                def now(cls, tz=UTC):
                    return (expires + timedelta(seconds=1)).astimezone(tz)

            monkeypatch.setattr("app.services.authz.datetime", AfterExpiry)
        else:
            with env["sf"]() as s:
                auth.logout(s, None, access)
        tail = [frame async for frame in frames]
        assert len(tail) == 1 and tail[0].startswith("event: error")
        data = json.loads(tail[0].split("data: ", 1)[1])
        assert data["code"] == "ACCESS_REVOKED"
        with env["sf"]() as s:
            assert s.get(Message, UUID(data["message_id"])).status == "completed"

    asyncio.run(run())
