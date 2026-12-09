"""Conversation, message, feedback, and citation source endpoints (§10)."""

from __future__ import annotations

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from app.api.deps import (
    get_chat_service,
    get_current_principal,
    get_db_session,
    get_request_uuid,
)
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
from app.services.chat import ChatService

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
) -> ConversationListResponse:
    convs = chat_service.list_conversations(session, principal, limit=limit)
    return ConversationListResponse(
        items=[
            ConversationResponse(
                id=c.id,
                title=c.title,
                created_at=c.created_at,
                updated_at=c.updated_at,
            )
            for c in convs
        ]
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
