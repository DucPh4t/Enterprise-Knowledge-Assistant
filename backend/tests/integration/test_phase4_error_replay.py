"""SPEC §10.1: failed idempotent replay preserves the original public HTTP mapping."""

from __future__ import annotations

from typing import Any
from uuid import uuid4

import pytest

from app.db.models import Message
from app.providers.llm import FakeLLMProvider
from tests.integration.test_phase4_chat_deadline import _ready_chat
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


@pytest.mark.parametrize(
    "code,status",
    [
        ("LLM_TIMEOUT", 504),
        ("RETRIEVAL_UNAVAILABLE", 503),
        ("GENERATION_INVALID", 502),
        ("INTERRUPTED", 409),
    ],
)
def test_failed_idempotent_replay_preserves_original_status(
    phase4_env: dict[str, Any], code: str, status: int
) -> None:
    env = phase4_env
    request_id, message_id = uuid4(), uuid4()
    with env["sf"]() as session:
        principal, _ = env["chat_service"]._authz.resolve_principal(session, env["ids"]["emp_hr"])
        conv = env["chat_service"].create_conversation(session, principal)
        session.add_all(
            [
                Message(
                    id=uuid4(),
                    conversation_id=conv.id,
                    turn_index=1,
                    role="user",
                    content="Original question?",
                    status="completed",
                    client_request_id=request_id,
                ),
                Message(
                    id=message_id,
                    conversation_id=conv.id,
                    turn_index=2,
                    role="assistant",
                    content="",
                    status="failed",
                    error_code=code,
                    client_request_id=request_id,
                ),
            ]
        )
        session.commit()
        conv_id = conv.id
    response = env["client"].post(
        f"/api/v1/conversations/{conv_id}/messages",
        headers={"X-Dev-User-Id": str(env["ids"]["emp_hr"])},
        json={"question": "Original question?", "client_request_id": str(request_id)},
    )
    assert response.status_code == status, response.text
    assert response.json()["error"]["code"] == code
    assert response.json()["error"]["details"] == {"message_id": str(message_id)}


def test_generation_invalid_and_replay_both_return_502(phase4_env: dict[str, Any]) -> None:
    env = phase4_env
    _, conv_id = _ready_chat(env)
    llm = FakeLLMProvider(scripted_responses=["invalid JSON", "invalid JSON"])
    env["chat_service"]._llm = llm
    payload = {"question": "How many days of annual leave?", "client_request_id": str(uuid4())}
    for _ in range(2):
        response = env["client"].post(
            f"/api/v1/conversations/{conv_id}/messages",
            headers={"X-Dev-User-Id": str(env["ids"]["emp_hr"])},
            json=payload,
        )
        assert response.status_code == 502, response.text
        assert response.json()["error"]["code"] == "GENERATION_INVALID"
    assert llm.call_count == 2  # One correction retry, then failed replay without regeneration.


def test_invalid_generation_is_retried_once_within_same_turn(phase4_env: dict[str, Any]) -> None:
    env = phase4_env
    principal, conv_id = _ready_chat(env)
    llm = FakeLLMProvider(
        scripted_responses=[
            "invalid JSON",
            '{"status":"answered","answer":"Leave policy [S1].","citation_ids":["S1"]}',
        ]
    )
    env["chat_service"]._llm = llm
    import asyncio

    response = asyncio.run(
        env["chat_service"].post_message(
            principal,
            conversation_id=conv_id,
            question="How many days of annual leave?",
            client_request_id=uuid4(),
        )
    )
    assert response["storage_status"] == "completed"
    assert llm.call_count == 2
