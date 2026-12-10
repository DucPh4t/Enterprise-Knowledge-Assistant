"""Deliver validated, persisted chat answers with per-frame authorization (§10.2)."""

from __future__ import annotations

import asyncio
import json
from collections.abc import AsyncGenerator
from contextlib import suppress
from dataclasses import dataclass
from typing import Any
from uuid import UUID

import anyio
from sqlalchemy.exc import DBAPIError

from app.core.errors import AuthRequiredError, DomainError, NotFoundError
from app.domain.rag import Principal
from app.schemas.conversations import PostMessageResponse
from app.services.chat import ChatService, DeliveryView, PendingTurn

HEARTBEAT_SECONDS = 15.0
DELTA_CHARACTERS = 64


def _frame(event: str, **payload: Any) -> str:
    data = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return f"event: {event}\ndata: {data}\n\n"


class DeliveryStoppedError(Exception):
    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


@dataclass
class ChatStream:
    chat: ChatService
    principal: Principal
    conversation_id: UUID
    question: str
    client_request_id: UUID
    request_id: UUID
    retrieval_mode: str
    reservation: PendingTurn | DeliveryView
    generation: asyncio.Task[dict[str, Any]] | None = None
    closed: bool = False

    async def close(self) -> None:
        if self.closed:
            return
        self.closed = True
        if isinstance(self.reservation, DeliveryView):
            return
        if (
            self.generation is not None
            and self.generation.done()
            and not self.generation.cancelled()
        ):
            # Successful completion or a recorded pipeline failure already owns this turn.
            self.generation.exception()
            return
        self.reservation.cancelled.set()
        if self.generation is not None:
            self.generation.cancel()
        with anyio.CancelScope(shield=True):
            await asyncio.to_thread(
                self.chat.interrupt_turn, self.conversation_id, self.reservation
            )
            if self.generation is not None:
                with suppress(asyncio.CancelledError, Exception):
                    await self.generation

    async def _generate(self, pending: PendingTurn) -> AsyncGenerator[str, None]:
        stage: asyncio.Future[None] = asyncio.get_running_loop().create_future()
        self.generation = asyncio.create_task(
            self.chat.generate_reserved(
                self.principal,
                pending,
                conversation_id=self.conversation_id,
                question=self.question,
                client_request_id=self.client_request_id,
                retrieval_mode=self.retrieval_mode,
                on_generating=lambda: stage.set_result(None),
            )
        )
        yield _frame("progress", stage="retrieving")
        waiting: set[asyncio.Future[Any]] = {stage, self.generation}
        while True:
            ready, _ = await asyncio.wait(
                waiting, timeout=HEARTBEAT_SECONDS, return_when=asyncio.FIRST_COMPLETED
            )
            if stage in ready:
                waiting.remove(stage)
                yield _frame("progress", stage="generating")
            if self.generation in ready:
                await self.generation
                return
            if not ready:
                yield ": ping\n\n"

    async def _checkpoint(
        self, message_id: UUID, visibility: str, stale_versions: dict[UUID, UUID | None]
    ) -> PostMessageResponse:
        view = await asyncio.to_thread(
            self.chat.read_delivery_view, self.principal, self.conversation_id, message_id
        )
        message = PostMessageResponse.model_validate(view.payload)
        if message.visibility_status == "redacted" and visibility != "redacted":
            raise DeliveryStoppedError("ACCESS_REVOKED", "Quyền truy cập nguồn đã thay đổi.")
        if message.visibility_status != visibility or view.stale_versions != stale_versions:
            raise DeliveryStoppedError("SOURCE_VERSION_CHANGED", "Phiên bản nguồn đã thay đổi.")
        return message

    async def events(self) -> AsyncGenerator[str, None]:
        stale_versions: dict[UUID, UUID | None] = {}
        if isinstance(self.reservation, PendingTurn):
            message_id = self.reservation.message_id
            turn_index = self.reservation.turn_index
            visibility = "visible"
        else:
            message_id = self.reservation.payload["message_id"]
            turn_index = self.reservation.payload["turn_index"]
            visibility = self.reservation.payload["visibility_status"]
            stale_versions = self.reservation.stale_versions
        try:
            yield _frame(
                "meta",
                request_id=str(self.request_id),
                message_id=str(message_id),
                turn_index=turn_index,
                client_request_id=str(self.client_request_id),
                visibility_status=visibility,
            )
            if isinstance(self.reservation, PendingTurn):
                async for progress in self._generate(self.reservation):
                    yield progress
            else:
                yield _frame("progress", stage="replaying")

            offset = 0
            message = await self._checkpoint(message_id, visibility, stale_versions)
            while offset < len(message.answer):
                text = message.answer[offset : offset + DELTA_CHARACTERS]
                yield _frame("delta", text=text)
                offset += len(text)
                message = await self._checkpoint(message_id, visibility, stale_versions)
            yield _frame("citations", items=[c.model_dump(mode="json") for c in message.citations])
            message = await self._checkpoint(message_id, visibility, stale_versions)
            yield _frame(
                "done",
                message_id=str(message_id),
                storage_status=message.storage_status,
                answer_status=message.answer_status,
                visibility_status=visibility,
                error_code=message.error_code,
            )
        except Exception as exc:
            if isinstance(exc, AuthRequiredError):
                code, detail = "ACCESS_REVOKED", "Phiên truy cập không còn hiệu lực."
            elif isinstance(exc, NotFoundError):
                code, detail = "INTERRUPTED", "Cuộc hội thoại không còn khả dụng."
            elif isinstance(exc, DeliveryStoppedError):
                code, detail = exc.code, str(exc)
            elif isinstance(exc, DomainError):
                code, detail = exc.code.value, exc.message
            elif isinstance(exc, DBAPIError):
                code, detail = "SERVICE_UNAVAILABLE", "Dịch vụ dữ liệu chưa sẵn sàng."
            else:
                code, detail = "INTERNAL_SERVER_ERROR", "Không thể hoàn tất phản hồi."
            yield _frame("error", code=code, message=detail, message_id=str(message_id))
        finally:
            await self.close()


async def open_chat_stream(
    chat: ChatService,
    principal: Principal,
    *,
    conversation_id: UUID,
    question: str,
    client_request_id: UUID,
    trace_request_id: UUID,
    retrieval_mode: str,
) -> ChatStream:
    # Admission, idempotency conflicts and failed replays still use ordinary HTTP errors.
    with anyio.CancelScope(shield=True):
        reservation = await chat.reserve_message(
            principal,
            conversation_id=conversation_id,
            question=question,
            client_request_id=client_request_id,
            trace_request_id=trace_request_id,
        )
    return ChatStream(
        chat,
        principal,
        conversation_id,
        question,
        client_request_id,
        trace_request_id,
        retrieval_mode,
        reservation,
    )
