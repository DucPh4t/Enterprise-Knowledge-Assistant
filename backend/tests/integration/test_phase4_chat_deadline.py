"""Real database regressions for chat authorization snapshots and total deadlines."""

from __future__ import annotations

import asyncio
import threading
import time
from typing import Any
from uuid import UUID, uuid4

import pytest
from sqlalchemy import select, update

from app.core.errors import DomainError
from app.db.locks import acquire_chat_admission_lock
from app.db.models import Message, User
from app.providers.llm import FakeLLMProvider
from app.services.authz import AuthorizationService
from tests.integration.test_phase4_pg_milvus import _upload_md
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


def _ready_chat(env: dict[str, Any]) -> tuple[Any, UUID]:
    ids, client, sf = env["ids"], env["client"], env["sf"]
    _upload_md(
        client,
        ids["admin"],
        "Deadline policy",
        [ids["g_all"]],
        "# Annual leave\n\nEmployees receive fifteen days of paid annual leave.",
    )
    assert env["worker"].run_once()
    with sf() as session:
        session.execute(update(User).where(User.id == ids["emp_hr"]).values(auth_version=2))
        session.commit()
        principal = AuthorizationService().resolve_dev_principal(
            session, env["settings"], ids["emp_hr"]
        )
        conv = env["chat_service"].create_conversation(session, principal, "Deadline regression")
        session.commit()
        return principal, conv.id


@pytest.mark.parametrize("change_at", ["none", "retrieval", "generation"])
def test_chat_uses_stable_auth_version_and_rejects_mid_turn_change(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch, change_at: str
) -> None:
    principal, conv_id = _ready_chat(phase4_env)
    chat, sf = phase4_env["chat_service"], phase4_env["sf"]
    llm_calls = 0

    def change_version() -> None:
        with sf() as session:
            session.execute(
                update(User).where(User.id == UUID(principal.user_id)).values(auth_version=3)
            )
            session.commit()

    original_search = chat._retriever.search

    def search(*args: Any, **kwargs: Any) -> Any:
        hits = original_search(*args, **kwargs)
        if change_at == "retrieval":
            change_version()
        return hits

    class ChangingLLM(FakeLLMProvider):
        async def generate(self, messages: Any, config: Any) -> Any:
            nonlocal llm_calls
            llm_calls += 1
            if change_at == "generation":
                change_version()
            return await super().generate(messages, config)

    monkeypatch.setattr(chat._retriever, "search", search)
    monkeypatch.setattr(chat, "_llm", ChangingLLM())
    if change_at == "none":
        assert principal.auth_version == 2
    request_id = uuid4()
    request = chat.post_message(
        principal,
        conversation_id=conv_id,
        question="How many days of annual leave?",
        client_request_id=request_id,
    )
    if change_at == "none":
        assert asyncio.run(request)["answer"]
        assert llm_calls == 1
    else:
        with pytest.raises(DomainError) as exc:
            asyncio.run(request)
        assert exc.value.code.value == "INTERRUPTED"
        assert llm_calls == (1 if change_at == "generation" else 0)
    with sf() as session:
        msg = session.scalar(
            select(Message).where(
                Message.client_request_id == request_id, Message.role == "assistant"
            )
        )
        assert msg.status == ("completed" if change_at == "none" else "failed")


@pytest.mark.parametrize("blocked_stage", ["retrieval", "reranking", "completion"])
def test_blocking_models_do_not_block_event_loop_or_exceed_turn_deadline(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch, blocked_stage: str
) -> None:
    principal, conv_id = _ready_chat(phase4_env)
    # Isolate deadline behavior from the separately tested principal-version regression.
    principal = principal.model_copy(update={"auth_version": 2})
    chat, sf = phase4_env["chat_service"], phase4_env["sf"]
    monkeypatch.setattr(
        chat, "_settings", chat._settings.model_copy(update={"chat_request_timeout_seconds": 0.3})
    )
    target, attr = {
        "retrieval": (chat._retriever, "search"),
        "reranking": (chat._reranker, "score"),
        "completion": (chat, "_commit_completion"),
    }[blocked_stage]
    original = getattr(target, attr)
    finished = threading.Event()
    llm_calls = 0

    def slow(*args: Any, **kwargs: Any) -> Any:
        try:
            if blocked_stage == "completion":
                with sf() as session:
                    acquire_chat_admission_lock(session)
                    time.sleep(1.2)
                    session.commit()
            else:
                time.sleep(1.2)
            return original(*args, **kwargs)
        finally:
            finished.set()

    class CountingLLM(FakeLLMProvider):
        async def generate(self, messages: Any, config: Any) -> Any:
            nonlocal llm_calls
            llm_calls += 1
            return await super().generate(messages, config)

    monkeypatch.setattr(target, attr, slow)
    monkeypatch.setattr(chat, "_llm", CountingLLM())
    request_id = uuid4()

    async def run() -> None:
        started = time.monotonic()
        task = asyncio.create_task(
            chat.post_message(
                principal,
                conversation_id=conv_id,
                question="How many days of annual leave?",
                client_request_id=request_id,
            )
        )
        try:
            await asyncio.sleep(0.05)
            pulse_elapsed = time.monotonic() - started
            with pytest.raises(DomainError) as exc:
                await task
            elapsed = time.monotonic() - started
            assert exc.value.code.value == "LLM_TIMEOUT"
            assert pulse_elapsed < 0.7, "Synchronous model work blocked the event loop"
            assert elapsed < 0.9, "The turn waited for a model beyond its total deadline"
            assert llm_calls == (1 if blocked_stage == "completion" else 0)
        finally:
            # Let an already-running physical operation finish before dropping test resources.
            await asyncio.to_thread(finished.wait, 5)

    asyncio.run(run())
    with sf() as session:
        msg = session.scalar(
            select(Message).where(
                Message.client_request_id == request_id, Message.role == "assistant"
            )
        )
        assert msg.status == "failed"
        assert msg.error_code == "LLM_TIMEOUT"
        assert not msg.content


def test_admission_lock_contention_returns_resource_busy_without_blocking_event_loop(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch
) -> None:
    principal, conv_id = _ready_chat(phase4_env)
    chat, sf = phase4_env["chat_service"], phase4_env["sf"]
    monkeypatch.setattr(
        chat, "_settings", chat._settings.model_copy(update={"db_lock_timeout_seconds": 0.2})
    )

    async def run() -> None:
        started = time.monotonic()
        task = asyncio.create_task(
            chat.post_message(
                principal,
                conversation_id=conv_id,
                question="How many days of annual leave?",
                client_request_id=uuid4(),
            )
        )
        await asyncio.sleep(0.05)
        pulse_elapsed = time.monotonic() - started
        with pytest.raises(DomainError) as exc:
            await task
        assert exc.value.code.value == "RESOURCE_BUSY"
        assert exc.value.status_code == 409
        assert pulse_elapsed < 0.15

    with sf() as holder:
        acquire_chat_admission_lock(holder)
        asyncio.run(run())
