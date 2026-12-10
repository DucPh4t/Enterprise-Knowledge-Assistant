"""Conversation, message, feedback, and citation source endpoints (§10)."""

from __future__ import annotations

from datetime import datetime
from typing import Annotated
from uuid import UUID

import anyio
from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session
from starlette.responses import StreamingResponse
from starlette.types import Receive, Scope, Send

from app.api.deps import (
    get_chat_service,
    get_current_principal,
    get_db_session,
    get_request_uuid,
    get_stream_principal,
)
from app.core.errors import ValidationError
from app.domain.rag import Principal
from app.schemas.conversations import (
    ConversationCreateRequest,
    ConversationListResponse,
    ConversationResponse,
    FeedbackRequest,
    FeedbackResponse,
    MessageCreateRequest,
    MessageItem,
    MessageListResponse,
    MessageSourceResponse,
    PostMessageResponse,
)
from app.services.admin import _decode_cursor, _encode_cursor
from app.services.chat import ChatService
from app.services.chat_stream import ChatStream, open_chat_stream

router = APIRouter(tags=["conversations"])


@router.post("/conversations", response_model=ConversationResponse, status_code=201)
def create_conversation(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
    body: ConversationCreateRequest | None = None,
) -> ConversationResponse:
    conv = chat_service.create_conversation(
        session, principal, title=body.title if body is not None else None
    )
    session.commit()
    session.refresh(conv)
    return ConversationResponse(
        id=conv.id,
        title=conv.title,
        created_at=conv.created_at,
        updated_at=conv.updated_at,
    )


@router.get("/conversations", response_model=ConversationListResponse)
def list_conversations(
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    cursor: Annotated[str | None, Query(max_length=2048)] = None,
) -> ConversationListResponse:
    before = None
    if cursor is not None:
        fields = _decode_cursor(cursor, "conversations", {"created_at", "id"})
        try:
            created = datetime.fromisoformat(fields["created_at"])
            if created.tzinfo is None:
                raise ValueError
            before = (created, UUID(fields["id"]))
        except ValueError as exc:
            raise ValidationError("Con trỏ phân trang không hợp lệ.") from exc
    rows = chat_service.list_conversations(session, principal, limit=limit + 1, before=before)
    convs = rows[:limit]
    next_cursor = (
        _encode_cursor(
            "conversations", created_at=convs[-1].created_at.isoformat(), id=str(convs[-1].id)
        )
        if len(rows) > limit
        else None
    )
    return ConversationListResponse(
        items=[
            ConversationResponse(
                id=c.id,
                title=c.title,
                created_at=c.created_at,
                updated_at=c.updated_at,
            )
            for c in convs
        ],
        next_cursor=next_cursor,
    )


@router.get("/conversations/{conversation_id}", response_model=ConversationResponse)
def get_conversation(
    conversation_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> ConversationResponse:
    conv = chat_service.get_conversation(session, principal, conversation_id)
    return ConversationResponse(
        id=conv.id,
        title=conv.title,
        created_at=conv.created_at,
        updated_at=conv.updated_at,
    )


@router.get("/conversations/{conversation_id}/messages", response_model=MessageListResponse)
def list_messages(
    conversation_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
    cursor: Annotated[str | None, Query()] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> MessageListResponse:
    data = chat_service.list_messages(
        session, principal, conversation_id, cursor=cursor, limit=limit
    )
    return MessageListResponse(
        items=[MessageItem.model_validate(item) for item in data["items"]],
        next_cursor=data["next_cursor"],
    )


@router.delete("/conversations/{conversation_id}", status_code=204)
def delete_conversation(
    conversation_id: UUID,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> Response:
    chat_service.delete_conversation(session, principal, conversation_id)
    session.commit()
    return Response(status_code=204)


@router.post("/conversations/{conversation_id}/messages", response_model=PostMessageResponse)
async def post_message(
    conversation_id: UUID,
    body: MessageCreateRequest,
    principal: Annotated[Principal, Depends(get_current_principal)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> PostMessageResponse:
    result = await chat_service.post_message(
        principal,
        conversation_id=conversation_id,
        question=body.question,
        client_request_id=body.client_request_id,
        trace_request_id=request_id,
        retrieval_mode=body.retrieval_mode,
    )
    return PostMessageResponse.model_validate(result)


class ValidatedChatResponse(StreamingResponse):
    """Observe peer disconnect even while a blocked model has no bytes to send."""

    def __init__(self, stream: ChatStream) -> None:
        self.stream = stream
        self.frames = stream.events()
        super().__init__(
            self.frames,
            media_type="text/event-stream",
            headers={"Cache-Control": "no-store", "X-Accel-Buffering": "no"},
        )

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        try:
            async with anyio.create_task_group() as group:

                async def disconnect() -> None:
                    await self.listen_for_disconnect(receive)
                    group.cancel_scope.cancel()

                group.start_soon(disconnect)
                try:
                    await self.stream_response(send)
                except OSError:
                    # ASGI servers can report a closed client before http.disconnect arrives.
                    pass
                finally:
                    group.cancel_scope.cancel()
        finally:
            with anyio.CancelScope(shield=True):
                await self.frames.aclose()
                await self.stream.close()


@router.post(
    "/conversations/{conversation_id}/messages/stream",
    response_class=StreamingResponse,
    responses={200: {"content": {"text/event-stream": {}}}},
)
async def stream_message(
    conversation_id: UUID,
    body: MessageCreateRequest,
    principal: Annotated[Principal, Depends(get_stream_principal)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
    request_id: Annotated[UUID, Depends(get_request_uuid)],
) -> StreamingResponse:
    stream = await open_chat_stream(
        chat_service,
        principal,
        conversation_id=conversation_id,
        question=body.question,
        client_request_id=body.client_request_id,
        trace_request_id=request_id,
        retrieval_mode=body.retrieval_mode,
    )
    return ValidatedChatResponse(stream)


@router.post("/messages/{message_id}/feedback", response_model=FeedbackResponse)
def upsert_feedback(
    message_id: UUID,
    body: FeedbackRequest,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> FeedbackResponse:
    fb = chat_service.upsert_feedback(
        session,
        principal,
        message_id,
        rating=body.rating,
        comment=body.comment,
    )
    session.commit()
    return FeedbackResponse(
        id=fb.id,
        message_id=fb.message_id,
        rating=fb.rating,
        comment=fb.comment,
    )


@router.get("/messages/{message_id}/sources/{label}", response_model=MessageSourceResponse)
def get_message_source(
    message_id: UUID,
    label: str,
    principal: Annotated[Principal, Depends(get_current_principal)],
    session: Annotated[Session, Depends(get_db_session)],
    chat_service: Annotated[ChatService, Depends(get_chat_service)],
) -> MessageSourceResponse:
    data = chat_service.get_message_source(session, principal, message_id, label)
    return MessageSourceResponse.model_validate(data)
