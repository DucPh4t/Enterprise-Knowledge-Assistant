"""Real PG admission and multi-turn provenance acceptance coverage."""

from __future__ import annotations

import asyncio
from typing import Any
from uuid import UUID, uuid4

import pytest
from sqlalchemy import delete, select, update

from app.core.errors import DomainError
from app.db.models import Chunk, Document, DocumentVersion, Message, MessageSource, User, UserGroup
from app.domain.rag import SearchHit
from app.providers.llm import FakeLLMProvider
from app.services.authz import AuthorizationService
from tests.integration.test_phase4_pg_milvus import _upload_md
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


@pytest.mark.parametrize("global_override", [1, None], ids=["explicit", "profile-default"])
def test_per_user_global_admission_and_delete_during_generation(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch, global_override: int | None
) -> None:
    env = phase4_env
    chat, sf, ids = env["chat_service"], env["sf"], env["ids"]
    _upload_md(
        env["client"],
        ids["admin"],
        "Admission policy",
        [ids["g_all"]],
        "# Leave\n\nEmployees receive fifteen days of annual leave.",
    )
    assert env["worker"].run_once()
    with sf() as session:
        p1 = AuthorizationService().resolve_principal(session, ids["emp_hr"])[0]
        p2 = AuthorizationService().resolve_principal(session, ids["emp_fin"])[0]
        c1 = chat.create_conversation(session, p1).id
        c2 = chat.create_conversation(session, p1).id
        c3 = chat.create_conversation(session, p2).id
        session.commit()
    monkeypatch.setattr(
        chat,
        "_settings",
        chat._settings.model_copy(
            update={
                "chat_max_inflight_global": global_override,
                "local_resource_profile": "low_memory",
            }
        ),
    )

    async def run() -> None:
        entered, release = asyncio.Event(), asyncio.Event()

        class HoldingLLM(FakeLLMProvider):
            async def generate(self, messages: Any, config: Any) -> Any:
                if not entered.is_set():
                    entered.set()
                    await release.wait()
                return await super().generate(messages, config)

        monkeypatch.setattr(chat, "_llm", HoldingLLM())
        first = asyncio.create_task(
            chat.post_message(
                p1,
                conversation_id=c1,
                question="How many days of annual leave?",
                client_request_id=uuid4(),
                retrieval_mode="R0",
            )
        )
        try:
            await asyncio.wait_for(entered.wait(), 5)
            for principal, conv_id, expected, status in (
                (p1, c1, "CHAT_IN_PROGRESS", 409),
                (p1, c2, "CHAT_IN_PROGRESS", 409),
                (p2, c3, "CHAT_CAPACITY_EXCEEDED", 429),
            ):
                with pytest.raises(DomainError) as exc:
                    await chat.post_message(
                        principal,
                        conversation_id=conv_id,
                        question="Another question?",
                        client_request_id=uuid4(),
                        retrieval_mode="R0",
                    )
                assert (exc.value.code.value, exc.value.status_code) == (expected, status)

            def remove() -> None:
                with sf() as session:
                    chat.delete_conversation(session, p1, c1)
                    session.commit()

            await asyncio.to_thread(remove)
            release.set()
            with pytest.raises(DomainError) as exc:
                await first
            assert exc.value.code.value == "INTERRUPTED"
        finally:
            release.set()
            if not first.done():
                await first

    asyncio.run(run())
    with sf() as session:
        rows = list(session.scalars(select(Message).order_by(Message.seq)).all())
        assert len(rows) == 2  # Rejected admissions never create another user/assistant pair.
        assert [m.turn_index for m in rows] == [1, 2]
        assert rows[0].seq < rows[1].seq
        assert rows[1].status == "failed"
        assert session.scalars(select(MessageSource)).all() == []


def test_h0_followup_topic_shift_transitive_uncited_provenance_and_redaction(
    phase4_env: dict[str, Any], monkeypatch: pytest.MonkeyPatch
) -> None:
    env = phase4_env
    chat, sf, ids = env["chat_service"], env["sf"], env["ids"]
    versions = []
    for title, group, body in (
        ("Leave", "g_all", "Employees receive fifteen annual leave days."),
        ("Private appendix", "g_hr", "Private appendix records the approval process."),
        ("Laptop", "g_all", "Laptop requests use the IT support portal."),
    ):
        uploaded = _upload_md(
            env["client"], ids["admin"], title, [ids[group]], f"# {title}\n\n{body}"
        )
        versions.append(UUID(uploaded["version_id"]))
        assert env["worker"].run_once()
    with sf() as session:
        principal = AuthorizationService().resolve_principal(session, ids["emp_hr"])[0]
        conv_id = chat.create_conversation(session, principal).id
        session.commit()
        hits = []
        for version_id in versions:
            chunk = session.scalar(select(Chunk).where(Chunk.version_id == version_id))
            generation_id = session.get(DocumentVersion, version_id).active_index_generation_id
            hits.append(
                SearchHit(
                    vector_id=str(chunk.id),
                    chunk_id=chunk.id,
                    version_id=version_id,
                    generation_id=generation_id,
                    rank=1,
                    score=1.0,
                )
            )
    calls: list[str] = []

    def search(query: str, *_args: Any) -> list[SearchHit]:
        calls.append(query)
        return [[hits[0], hits[1]], [], [hits[2]]][len(calls) - 1]

    llm = FakeLLMProvider()
    monkeypatch.setattr(chat._retriever, "search", search)
    monkeypatch.setattr(chat, "_llm", llm)
    responses = []

    async def run() -> None:
        for idx, question in enumerate(
            (
                "How many days of annual leave?",
                "And how does that work?",
                "How do I request a laptop?",
            )
        ):
            monkeypatch.setattr(
                chat,
                "_settings",
                chat._settings.model_copy(update={"context_top_k": 2 if idx == 0 else 1}),
            )
            responses.append(
                await chat.post_message(
                    principal,
                    conversation_id=conv_id,
                    question=question,
                    client_request_id=uuid4(),
                    retrieval_mode="R0",
                )
            )

    asyncio.run(run())
    assert calls[1] == "How many days of annual leave?\nAnd how does that work?"
    assert calls[2] == "And how does that work?\nHow do I request a laptop?"
    # Current-topic retrieval leads direct context; historical evidence remains a dependency.
    assert "Laptop requests use the IT support portal" in llm.received_messages[2][-1].content
    a, b, c = [hit.chunk_id for hit in hits]
    with sf() as session:
        all_messages = list(session.scalars(select(Message).order_by(Message.seq)).all())
        assert [m.turn_index for m in all_messages] == [1, 2, 3, 4, 5, 6]
        for user, assistant in zip(all_messages[::2], all_messages[1::2], strict=True):
            assert user.seq < assistant.seq and assistant.status == "completed"
        sources = [
            list(
                session.scalars(
                    select(MessageSource).where(MessageSource.message_id == response["message_id"])
                ).all()
            )
            for response in responses
        ]
        assert {s.chunk_id for s in sources[0]} == {a, b}
        assert {s.chunk_id for s in sources[1]} == {a, b}
        assert {s.chunk_id for s in sources[2]} == {a, b, c}
        assert next(s for s in sources[0] if s.chunk_id == b).is_cited is False
        assert {s.chunk_id for s in sources[2] if s.is_direct_context} == {c}
        session.execute(
            delete(UserGroup).where(
                UserGroup.user_id == ids["emp_hr"], UserGroup.group_id == ids["g_hr"]
            )
        )
        session.commit()
    history = env["client"].get(
        f"/api/v1/conversations/{conv_id}/messages", headers={"X-Dev-User-Id": str(ids["emp_hr"])}
    )
    assert history.status_code == 200
    assistant_items = [item for item in history.json()["items"] if item["role"] == "assistant"]
    assert len(assistant_items) == 3
    assert all(item["visibility_status"] == "redacted" for item in assistant_items)


def test_chunk_hydration_rechecks_current_role_with_stale_admin_principal(
    phase4_env: dict[str, Any],
) -> None:
    env = phase4_env
    sf, ids = env["sf"], env["ids"]
    uploaded = _upload_md(
        env["client"],
        ids["mgr_hr"],
        "Private policy",
        [ids["g_hr"]],
        "# Private policy\n\nThis evidence is restricted to the HR group.",
    )
    assert env["worker"].run_once()
    with sf() as session:
        authz = AuthorizationService()
        stale_admin = authz.resolve_principal(session, ids["admin"])[0]
        scope = authz.build_retrieval_scope(session, stale_admin)
        chunk_id = session.scalar(
            select(Chunk.id).where(Chunk.version_id == UUID(uploaded["version_id"]))
        )
        session.execute(update(User).where(User.id == ids["admin"]).values(role="employee"))
        session.commit()
    assert not env["chat_service"]._repo.get_authorized_chunks([chunk_id], stale_admin, scope)


@pytest.mark.parametrize("revocation", ["inactive", "role"])
def test_delete_rechecks_current_admin_after_principal_resolution(
    phase4_env: dict[str, Any], revocation: str
) -> None:
    env, authz = phase4_env, AuthorizationService()
    sf, ids = env["sf"], env["ids"]
    uploaded = _upload_md(
        env["client"],
        ids["admin"],
        "Deletion guard",
        [ids["g_all"]],
        "# Deletion guard\n\nCurrent active administrators alone may delete documents.",
    )
    doc_id = UUID(uploaded["document_id"])
    with sf() as session:
        stale_admin = authz.resolve_principal(session, ids["admin"])[0]
        session.execute(
            update(User)
            .where(User.id == ids["admin"])
            .values(**({"is_active": False} if revocation == "inactive" else {"role": "employee"}))
        )
        session.commit()
    with sf() as session:
        with pytest.raises(DomainError) as exc:
            env["doc_service"].soft_delete_document(
                session, principal=stale_admin, document_id=doc_id
            )
        assert exc.value.status_code == (401 if revocation == "inactive" else 403)
        session.rollback()
        assert session.get(Document, doc_id).status == "active"
