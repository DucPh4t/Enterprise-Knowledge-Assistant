"""A completed answer cannot bypass a session revoked while admission waits."""

from __future__ import annotations

import asyncio
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import uuid4

import pytest
from sqlalchemy import update

from app.core.errors import AuthRequiredError
from app.db.locks import acquire_chat_admission_lock
from app.db.models import Message, RefreshSession
from app.domain.rag import Principal
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


def test_completed_replay_rechecks_session_after_admission_wait(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch
):
    env = phase4_env
    family, request_id = uuid4(), uuid4()
    principal = Principal(
        user_id=str(env["ids"]["emp_hr"]), role="employee", session_family_id=str(family)
    )
    with env["sf"]() as s:
        conv = env["chat_service"].create_conversation(s, principal)
        cid = conv.id
        s.add(
            RefreshSession(
                id=uuid4(),
                user_id=env["ids"]["emp_hr"],
                family_id=family,
                token_hash="a" * 64,
                expires_at=datetime.now(UTC) + timedelta(days=1),
            )
        )
        s.add_all(
            [
                Message(
                    id=uuid4(),
                    conversation_id=cid,
                    turn_index=1,
                    role="user",
                    content="Original?",
                    status="completed",
                    client_request_id=request_id,
                ),
                Message(
                    id=uuid4(),
                    conversation_id=cid,
                    turn_index=2,
                    role="assistant",
                    content="Private completed content",
                    status="completed",
                    answer_status="answered",
                    client_request_id=request_id,
                ),
            ]
        )
        s.commit()
    entered = threading.Event()

    def waiting(session):
        entered.set()
        acquire_chat_admission_lock(session)

    monkeypatch.setattr("app.services.chat.acquire_chat_admission_lock", waiting)
    with env["sf"]() as holder, ThreadPoolExecutor(max_workers=1) as pool:
        acquire_chat_admission_lock(holder)
        future = pool.submit(
            asyncio.run,
            env["chat_service"].post_message(
                principal, conversation_id=cid, question="Original?", client_request_id=request_id
            ),
        )
        try:
            assert entered.wait(5)
            with env["sf"]() as revoke:
                revoke.execute(
                    update(RefreshSession)
                    .where(RefreshSession.family_id == family)
                    .values(revoked_at=datetime.now(UTC))
                )
                revoke.commit()
        finally:
            holder.rollback()
        with pytest.raises(AuthRequiredError):
            future.result(timeout=10)
