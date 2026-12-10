"""Pydantic schemas for Conversation, Message, Feedback, and Source HTTP API (§10)."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.domain.rag import CitationItem


class ConversationCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str | None = Field(default=None, max_length=200)


class ConversationResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    title: str
    created_at: datetime
    updated_at: datetime


class ConversationListResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[ConversationResponse]
    next_cursor: str | None = None


class MessageCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(..., min_length=1, max_length=2000)
    client_request_id: UUID
    retrieval_mode: Literal["R0", "R1", "R2", "R3", "R4", "R5"] = "R3"


class MessageItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message_id: UUID
    turn_index: int
    role: Literal["user", "assistant"]
    storage_status: str
    client_request_id: UUID | None = None
    conversation_id: UUID | None = None
    content: str | None = None
    answer: str | None = None
    answer_status: str | None = None
    error_code: str | None = None
    visibility_status: str | None = None
    citations: list[CitationItem] = Field(default_factory=list)


class MessageListResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    items: list[MessageItem]
    next_cursor: str | None = None


class PostMessageResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message_id: UUID
    conversation_id: UUID
    client_request_id: UUID
    turn_index: int
    storage_status: str
    answer_status: str | None = None
    error_code: str | None = None
    visibility_status: str
    answer: str
    citations: list[CitationItem]
    meta: dict[str, Any] = Field(default_factory=dict)


class FeedbackRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    rating: Literal[-1, 1]
    comment: str | None = Field(default=None, max_length=1000)


class FeedbackResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    message_id: UUID
    rating: int
    comment: str | None = None


class MessageSourceResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    citation: CitationItem
    snippet: str
    can_download: bool
