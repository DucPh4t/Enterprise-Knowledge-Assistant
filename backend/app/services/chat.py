"""Persistent Conversation, Chat Reservation/Fencing, H0 Multi-Turn & Provenance (§6.2, §8.4)."""

from __future__ import annotations

import asyncio
import base64
import json
import time
from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import UUID, uuid4

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.core.errors import (
    ConflictError,
    DomainError,
    DomainErrorCode,
    NotFoundError,
    RateLimitError,
    ValidationError,
)
from app.db.locks import acquire_chat_admission_lock
from app.db.models import (
    Chunk,
    Conversation,
    Document,
    DocumentVersion,
    Feedback,
    Message,
    MessageSource,
)
from app.domain.rag import (
    AuthoritativeChunk,
    ChatHistoryTurn,
    CitationItem,
    Principal,
    RetrievalConfig,
    RetrievalScope,
)
from app.generation.citations import OutputValidationError, validate_and_normalize_generation
from app.generation.context import build_context_and_messages
from app.generation.prompts import (
    PROMPT_VERSION,
    SAFE_ABSTENTION_EN,
    SAFE_ABSTENTION_VI,
    detect_question_language,
)
from app.ingestion.models import Locator
from app.providers.llm import LLMProvider
from app.providers.reranker import Reranker
from app.retrieval.dense import Retriever
from app.retrieval.pg_repository import PgChunkRepository
from app.services.authz import AuthorizationService


def _db_now(session: Session) -> datetime:
    val = session.scalar(select(func.clock_timestamp()))
    assert isinstance(val, datetime)
    return val


def _encode_seq_cursor(seq: int) -> str:
    raw = json.dumps({"before_seq": seq}).encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii")


def _decode_seq_cursor(cursor: str) -> int:
    try:
        data = json.loads(base64.urlsafe_b64decode(cursor.encode("ascii")).decode("utf-8"))
        val = int(data["before_seq"])
        if val <= 0:
            raise ValueError("non-positive seq")
        return val
    except Exception as exc:
        raise ValidationError("Con trỏ phân trang không hợp lệ.") from exc


class ChatService:
    """Transactional conversation, chat admission/fencing, H0 retrieval, and source provenance."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        authz: AuthorizationService,
        chunk_repo: PgChunkRepository,
        retriever: Retriever,
        llm_provider: LLMProvider,
        reranker: Reranker | None = None,
        settings: Settings | None = None,
    ) -> None:
        self._sf = session_factory
        self._authz = authz
        self._repo = chunk_repo
        self._retriever = retriever
        self._llm = llm_provider
        self._reranker = reranker
        self._settings = settings or get_settings()

    def create_conversation(
        self, session: Session, principal: Principal, title: str | None = None
    ) -> Conversation:
        clean = (title or "Cuộc hội thoại mới").strip()
        if not clean or len(clean) > 200:
            raise ValidationError("Tiêu đề hội thoại phải từ 1 đến 200 ký tự.")
        conv = Conversation(id=uuid4(), owner_id=UUID(principal.user_id), title=clean)
        session.add(conv)
        session.flush()
        return conv

    def list_conversations(
        self, session: Session, principal: Principal, *, limit: int = 20
    ) -> list[Conversation]:
        return list(
            session.scalars(
                select(Conversation)
                .where(
                    Conversation.owner_id == UUID(principal.user_id),
                    Conversation.deleted_at.is_(None),
                )
                .order_by(Conversation.created_at.desc(), Conversation.id.desc())
                .limit(limit)
            ).all()
        )

    def get_conversation(
        self, session: Session, principal: Principal, conversation_id: UUID
    ) -> Conversation:
        conv = session.get(Conversation, conversation_id)
        if conv is None or conv.owner_id != UUID(principal.user_id) or conv.deleted_at is not None:
            raise NotFoundError(
                "Không tìm thấy hội thoại.", code=DomainErrorCode.CONVERSATION_NOT_FOUND
            )
        return conv

    def delete_conversation(
        self, session: Session, principal: Principal, conversation_id: UUID
    ) -> None:
        acquire_chat_admission_lock(session)
        conv = session.get(Conversation, conversation_id, with_for_update=True)
        if conv is None or conv.owner_id != UUID(principal.user_id) or conv.deleted_at is not None:
            raise NotFoundError(
                "Không tìm thấy hội thoại.", code=DomainErrorCode.CONVERSATION_NOT_FOUND
            )
        now = _db_now(session)
        pending = list(
            session.scalars(
                select(Message)
                .where(
                    Message.conversation_id == conversation_id,
                    Message.role == "assistant",
                    Message.status == "pending",
                )
                .with_for_update()
            ).all()
        )
        for msg in pending:
            msg.status = "failed"
            msg.error_code = DomainErrorCode.INTERRUPTED.value
            msg.request_deadline_at = None
            msg.pending_expires_at = None
        conv.deleted_at = now
        session.flush()

    def _compute_message_visibility(
        self, session: Session, principal: Principal, message: Message
    ) -> tuple[str, list[CitationItem]]:
        """Evaluate read-time visibility (visible/stale/redacted) & citations (§9.1/§10)."""
        if message.role == "user" or message.status != "completed":
            return ("visible", [])
        if message.answer_status == "insufficient_evidence":
            return ("visible", [])

        srcs = list(
            session.scalars(
                select(MessageSource)
                .where(MessageSource.message_id == message.id)
                .order_by(MessageSource.ordinal.asc())
            ).all()
        )
        if not srcs:
            return ("visible", [])

        chunk_ids = [s.chunk_id for s in srcs]
        rows = session.execute(
            select(Chunk, DocumentVersion, Document)
            .join(DocumentVersion, Chunk.version_id == DocumentVersion.id)
            .join(Document, Document.id == DocumentVersion.document_id)
            .where(Chunk.id.in_(chunk_ids))
        ).all()
        meta_by_chunk = {ch.id: (ch, ver, doc) for ch, ver, doc in rows}

        any_superseded = False
        for cid in chunk_ids:
            pair = meta_by_chunk.get(cid)
            if pair is None:
                return ("redacted", [])
            _, ver, doc = pair
            if doc.status != "active" or ver.status == "DELETED":
                return ("redacted", [])
            if not self._authz.can_read_document(session, principal, doc.id):
                return ("redacted", [])
            if ver.status == "SUPERSEDED" or doc.active_version_id != ver.id:
                any_superseded = True

        vis = "stale" if any_superseded else "visible"
        citations: list[CitationItem] = []
        for s in srcs:
            if not s.is_cited or s.citation_label is None:
                continue
            ch, ver, doc = meta_by_chunk[s.chunk_id]
            citations.append(
                CitationItem(
                    label=s.citation_label,
                    chunk_id=ch.id,
                    document_id=doc.id,
                    version_id=ver.id,
                    title=doc.title,
                    version_number=ver.version_number,
                    effective_from=ver.effective_from,
                    locator=Locator(
                        page=ch.page,
                        section=ch.section,
                        line_start=ch.line_start,
                        line_end=ch.line_end,
                        paragraph_start=ch.paragraph_start,
                        paragraph_end=ch.paragraph_end,
                    ),
                    snippet=ch.text[:240],
                    is_stale=(ver.status == "SUPERSEDED" or doc.active_version_id != ver.id),
                )
            )
        return (vis, citations)

    def _serialize_assistant_message(
        self, session: Session, principal: Principal, msg: Message, client_request_id: UUID
    ) -> dict[str, Any]:
        vis, citations = self._compute_message_visibility(session, principal, msg)
        content = msg.content
        answer_status = msg.answer_status
        if vis == "redacted":
            content = "Nội dung không còn khả dụng."
            answer_status = None
            citations = []
        return {
            "message_id": msg.id,
            "turn_index": msg.turn_index,
            "conversation_id": msg.conversation_id,
            "client_request_id": client_request_id,
            "storage_status": msg.status,
            "answer_status": answer_status,
            "error_code": msg.error_code,
            "visibility_status": vis,
            "answer": content,
            "citations": [c.model_dump(mode="json") for c in citations],
        }

    def list_messages(
        self,
        session: Session,
        principal: Principal,
        conversation_id: UUID,
        *,
        cursor: str | None = None,
        limit: int = 20,
    ) -> dict[str, Any]:
        _ = self.get_conversation(session, principal, conversation_id)
        stmt = select(Message).where(Message.conversation_id == conversation_id)
        if cursor is not None:
            before_seq = _decode_seq_cursor(cursor)
            stmt = stmt.where(Message.seq < before_seq)
        rows = list(session.scalars(stmt.order_by(Message.seq.desc()).limit(limit + 1)).all())
        has_more = len(rows) > limit
        page_desc = rows[:limit]
        page_asc = list(reversed(page_desc))
        next_cursor = _encode_seq_cursor(page_asc[0].seq) if has_more and page_asc else None

        items: list[dict[str, Any]] = []
        for m in page_asc:
            if m.role == "user":
                items.append(
                    {
                        "message_id": m.id,
                        "turn_index": m.turn_index,
                        "role": "user",
                        "content": m.content,
                        "storage_status": m.status,
                        "client_request_id": m.client_request_id,
                    }
                )
            else:
                payload = self._serialize_assistant_message(
                    session, principal, m, m.client_request_id
                )
                payload["role"] = "assistant"
                items.append(payload)
        return {"items": items, "next_cursor": next_cursor}

    def _load_authorized_h0_history(
        self,
        session: Session,
        principal: Principal,
        conversation_id: UUID,
        current_user_seq: int,
        scope: RetrievalScope,
    ) -> tuple[list[ChatHistoryTurn], list[UUID], list[UUID]]:
        """Load up to MAX_CHAT_HISTORY_TURNS=4 turns passing current ACL & active gen (§8.4)."""
        rows = list(
            session.scalars(
                select(Message)
                .where(Message.conversation_id == conversation_id, Message.seq < current_user_seq)
                .order_by(Message.seq.asc())
            ).all()
        )
        by_req: dict[UUID, dict[str, Message]] = {}
        for m in rows:
            by_req.setdefault(m.client_request_id, {})[m.role] = m

        valid_pairs: list[tuple[Message, Message, list[UUID], list[UUID]]] = []
        for pair in by_req.values():
            u_msg = pair.get("user")
            a_msg = pair.get("assistant")
            if (
                u_msg is None
                or a_msg is None
                or u_msg.status != "completed"
                or a_msg.status != "completed"
            ):
                continue
            srcs = list(
                session.scalars(
                    select(MessageSource)
                    .where(MessageSource.message_id == a_msg.id)
                    .order_by(MessageSource.ordinal.asc())
                ).all()
            )
            if srcs:
                cids = [s.chunk_id for s in srcs]
                meta = session.execute(
                    select(
                        Chunk.id,
                        DocumentVersion.id,
                        DocumentVersion.status,
                        Document.id,
                        Document.status,
                    )
                    .join(DocumentVersion, Chunk.version_id == DocumentVersion.id)
                    .join(Document, Document.id == DocumentVersion.document_id)
                    .where(Chunk.id.in_(cids))
                ).all()
                if len(meta) != len(cids):
                    continue
                ok = True
                for _, _, v_status, doc_id, d_status in meta:
                    if (
                        d_status != "active"
                        or v_status == "SUPERSEDED"
                        or v_status == "DELETED"
                        or not self._authz.can_read_document(session, principal, doc_id)
                    ):
                        ok = False
                        break
                if not ok:
                    continue
            direct_cids = [s.chunk_id for s in srcs if s.is_direct_context]
            all_cids = [s.chunk_id for s in srcs]
            valid_pairs.append((u_msg, a_msg, direct_cids, all_cids))

        valid_pairs = valid_pairs[-self._settings.max_chat_history_turns :]
        turns: list[ChatHistoryTurn] = []
        inherited_all: list[UUID] = []
        recent_direct_eligible: list[UUID] = []
        for u_msg, a_msg, direct_cids, all_cids in valid_pairs:
            turns.append(
                ChatHistoryTurn(
                    question=u_msg.content,
                    answer=a_msg.content,
                    source_chunk_ids=all_cids,
                )
            )
            for cid in all_cids:
                if cid not in inherited_all:
                    inherited_all.append(cid)
            for cid in direct_cids:
                if cid not in recent_direct_eligible:
                    recent_direct_eligible.append(cid)

        # Keep only up to 5 most recent direct historical chunks belonging to current RetrievalScope
        if recent_direct_eligible:
            authorized_hist = self._repo.get_authorized_chunks(
                recent_direct_eligible, principal, scope
            )
            reusable = [cid for cid in reversed(recent_direct_eligible) if cid in authorized_hist][
                :5
            ]
            reusable.reverse()
        else:
            reusable = []
        return turns, reusable, inherited_all

    async def post_message(
        self,
        principal: Principal,
        *,
        conversation_id: UUID,
        question: str,
        client_request_id: UUID,
        trace_request_id: UUID | None = None,
        retrieval_mode: str = "R3",
    ) -> dict[str, Any]:
        cleaned_q = question.strip()
        if not cleaned_q or len(cleaned_q) > 2000:
            raise ValidationError("Câu hỏi phải từ 1 đến 2.000 ký tự.")

        # 1. Reserve user + pending assistant message under admission lock (§6.2)
        user_msg_seq = 0
        assistant_msg_id: UUID | None = None
        mono_deadline = 0.0

        with self._sf() as session:
            acquire_chat_admission_lock(session)
            # Expire stale pending assistant messages
            now = _db_now(session)
            session.execute(
                update(Message)
                .where(
                    Message.role == "assistant",
                    Message.status == "pending",
                    Message.pending_expires_at <= now,
                )
                .values(
                    status="failed",
                    error_code=DomainErrorCode.INTERRUPTED.value,
                    request_deadline_at=None,
                    pending_expires_at=None,
                )
            )
            conv = session.get(Conversation, conversation_id, with_for_update=True)
            if (
                conv is None
                or conv.owner_id != UUID(principal.user_id)
                or conv.deleted_at is not None
            ):
                raise NotFoundError(
                    "Không tìm thấy hội thoại.", code=DomainErrorCode.CONVERSATION_NOT_FOUND
                )

            existing_pair = list(
                session.scalars(
                    select(Message).where(
                        Message.conversation_id == conversation_id,
                        Message.client_request_id == client_request_id,
                    )
                ).all()
            )
            if existing_pair:
                ex_u = next((m for m in existing_pair if m.role == "user"), None)
                ex_a = next((m for m in existing_pair if m.role == "assistant"), None)
                if ex_u is not None and ex_u.content.strip() != cleaned_q:
                    raise ConflictError(
                        "client_request_id đã được sử dụng cho câu hỏi khác.",
                        code=DomainErrorCode.IDEMPOTENCY_CONFLICT,
                    )
                if ex_a is not None:
                    if ex_a.status == "pending":
                        raise ConflictError(
                            "Hội thoại đang xử lý một câu hỏi khác.",
                            code=DomainErrorCode.CHAT_IN_PROGRESS,
                        )
                    if ex_a.status == "completed":
                        return self._serialize_assistant_message(
                            session, principal, ex_a, client_request_id
                        )
                    raise ConflictError(
                        "Lượt hỏi trước đó đã thất bại.",
                        code=DomainErrorCode(ex_a.error_code or DomainErrorCode.INTERRUPTED.value),
                        details={"message_id": str(ex_a.id)},
                    )

            # Check per-user & global inflight pending counts (§6.2)
            conv_pending = session.scalar(
                select(func.count(Message.id)).where(
                    Message.conversation_id == conversation_id,
                    Message.role == "assistant",
                    Message.status == "pending",
                    Message.pending_expires_at > now,
                )
            )
            if int(conv_pending or 0) >= 1:
                raise ConflictError(
                    "Hội thoại đang xử lý một câu hỏi khác.",
                    code=DomainErrorCode.CHAT_IN_PROGRESS,
                )

            user_pending = session.scalar(
                select(func.count(Message.id))
                .join(Conversation, Message.conversation_id == Conversation.id)
                .where(
                    Conversation.owner_id == UUID(principal.user_id),
                    Message.role == "assistant",
                    Message.status == "pending",
                    Message.pending_expires_at > now,
                )
            )
            if int(user_pending or 0) >= self._settings.CHAT_MAX_INFLIGHT_PER_USER:
                raise ConflictError(
                    "Bạn đang có một yêu cầu hỏi đáp đang chạy.",
                    code=DomainErrorCode.CHAT_IN_PROGRESS,
                )

            global_pending = session.scalar(
                select(func.count(Message.id)).where(
                    Message.role == "assistant",
                    Message.status == "pending",
                    Message.pending_expires_at > now,
                )
            )
            if int(global_pending or 0) >= int(self._settings.chat_max_inflight_global or 8):
                raise RateLimitError(
                    "Hệ thống đang quá tải, vui lòng thử lại sau.",
                    code=DomainErrorCode.CHAT_CAPACITY_EXCEEDED,
                )

            max_turn = session.scalar(
                select(func.coalesce(func.max(Message.turn_index), 0)).where(
                    Message.conversation_id == conversation_id
                )
            )
            base_turn = int(max_turn or 0)
            req_deadline = now + timedelta(seconds=self._settings.chat_request_timeout_seconds)
            pend_exp = req_deadline + timedelta(seconds=self._settings.chat_pending_grace_seconds)

            u_id = uuid4()
            a_id = uuid4()
            u_msg = Message(
                id=u_id,
                turn_index=base_turn + 1,
                conversation_id=conversation_id,
                role="user",
                content=cleaned_q,
                status="completed",
                client_request_id=client_request_id,
                trace_request_id=trace_request_id,
            )
            a_msg = Message(
                id=a_id,
                turn_index=base_turn + 2,
                conversation_id=conversation_id,
                role="assistant",
                content="",
                status="pending",
                client_request_id=client_request_id,
                trace_request_id=trace_request_id,
                request_deadline_at=req_deadline,
                pending_expires_at=pend_exp,
            )
            session.add(u_msg)
            session.flush()
            session.add(a_msg)
            session.commit()
            user_msg_seq = u_msg.seq
            assistant_msg_id = a_id
            remaining_init = max((req_deadline - now).total_seconds(), 0.0)
            mono_deadline = time.monotonic() + remaining_init

        def _require_remaining() -> float:
            rem = mono_deadline - time.monotonic()
            if rem <= 0.0:
                raise DomainError(
                    code=DomainErrorCode.LLM_TIMEOUT,
                    message="Yêu cầu đã hết thời gian xử lý cho phép.",
                    status_code=504,
                )
            return rem

        # 2. Outside DB locks: H0 contextual retrieval + generation
        assert assistant_msg_id is not None
        today = datetime.now(UTC).date()
        try:
            _ = _require_remaining()
            with self._sf() as session:
                fresh_principal, _ = self._authz.resolve_principal(session, UUID(principal.user_id))
                scope = self._authz.build_retrieval_scope(session, fresh_principal, as_of=today)
                history_turns, reusable_hist_cids, inherited_all_cids = (
                    self._load_authorized_h0_history(
                        session, fresh_principal, conversation_id, user_msg_seq, scope
                    )
                )

            if scope.is_empty:
                _ = _require_remaining()
                lang = detect_question_language(cleaned_q)
                final_answer = SAFE_ABSTENTION_VI if lang == "vi" else SAFE_ABSTENTION_EN
                return self._commit_completion(
                    principal=principal,
                    conversation_id=conversation_id,
                    assistant_msg_id=assistant_msg_id,
                    client_request_id=client_request_id,
                    answer=final_answer,
                    answer_status="insufficient_evidence",
                    direct_chunks=[],
                    cited_labels=set(),
                    inherited_cids=inherited_all_cids,
                )

            _ = _require_remaining()
            prev_user_turns = [t.question for t in history_turns]
            h0_query = f"{prev_user_turns[-1]}\n{cleaned_q}" if prev_user_turns else cleaned_q
            rc = RetrievalConfig(
                mode=retrieval_mode,
                dense_top_k=self._settings.dense_top_k,
                sparse_top_k=self._settings.sparse_top_k,
                fusion_top_k=self._settings.fusion_top_k,
                context_top_k=self._settings.context_top_k,
                principal=fresh_principal,
            )
            hits = self._retriever.search(h0_query, scope, rc)
            candidate_cids = [h.chunk_id for h in hits]
            for hcid in reusable_hist_cids:
                if hcid not in candidate_cids:
                    candidate_cids.append(hcid)

            verified = self._repo.get_authorized_chunks(candidate_cids, fresh_principal, scope)
            ordered_chunks: list[AuthoritativeChunk] = [
                verified[cid] for cid in candidate_cids if cid in verified
            ]
            if (
                retrieval_mode in ("R3", "R4", "R5")
                and self._reranker is not None
                and ordered_chunks
            ):
                _ = _require_remaining()
                scores = self._reranker.score(cleaned_q, ordered_chunks)
                order = sorted(
                    range(len(ordered_chunks)),
                    key=lambda i: (-scores[i], i, str(ordered_chunks[i].chunk_id)),
                )
                ordered_chunks = [ordered_chunks[i] for i in order]

            direct_chunks = ordered_chunks[: self._settings.context_top_k]
            if not direct_chunks:
                _ = _require_remaining()
                lang = detect_question_language(cleaned_q)
                final_answer = SAFE_ABSTENTION_VI if lang == "vi" else SAFE_ABSTENTION_EN
                return self._commit_completion(
                    principal=principal,
                    conversation_id=conversation_id,
                    assistant_msg_id=assistant_msg_id,
                    client_request_id=client_request_id,
                    answer=final_answer,
                    answer_status="insufficient_evidence",
                    direct_chunks=[],
                    cited_labels=set(),
                    inherited_cids=inherited_all_cids,
                )

            from app.domain.rag import GenerationConfig

            built = build_context_and_messages(
                question=cleaned_q,
                chunks=direct_chunks,
                reference_date=today,
                llm_context_window=self._settings.llm_context_window,
                context_token_budget=self._settings.context_token_budget,
                max_output_tokens=self._settings.max_output_tokens,
                history_turns=history_turns,
                max_chat_history_turns=self._settings.max_chat_history_turns,
            )
            label_map = built.label_map
            supplied_chunks = list(label_map.values())

            # Pre-LLM authorization & active-generation checkpoint (no DB locks held across LLM)
            with self._sf() as session:
                self._verify_pre_llm_checkpoint(
                    session,
                    principal=fresh_principal,
                    conversation_id=conversation_id,
                    direct_chunks=supplied_chunks,
                    history_turns=history_turns,
                    as_of=today,
                )

            rem = _require_remaining()
            llm_timeout = min(float(self._settings.llm_timeout_seconds), rem)
            gen_cfg = GenerationConfig(
                model=self._settings.llm_model,
                temperature=self._settings.llm_temperature,
                max_tokens=self._settings.max_output_tokens,
                seed=self._settings.llm_seed,
                timeout_seconds=max(1, int(llm_timeout)),
            )
            try:
                llm_res = await asyncio.wait_for(
                    self._llm.generate(built.messages, gen_cfg),
                    timeout=llm_timeout,
                )
            except TimeoutError as exc:
                raise DomainError(
                    code=DomainErrorCode.LLM_TIMEOUT,
                    message="Mô hình trả lời vượt quá thời gian cho phép.",
                    status_code=504,
                ) from exc

            _ = _require_remaining()
            validated = validate_and_normalize_generation(
                raw_content=llm_res.content,
                question=cleaned_q,
                label_map=label_map,
            )
            _ = _require_remaining()
            return self._commit_completion(
                principal=principal,
                conversation_id=conversation_id,
                assistant_msg_id=assistant_msg_id,
                client_request_id=client_request_id,
                answer=validated.answer,
                answer_status=validated.answer_status.value,
                direct_chunks=supplied_chunks,
                cited_labels={c.label for c in validated.citations},
                inherited_cids=inherited_all_cids,
            )
        except OutputValidationError as exc:
            self._commit_failure(
                conversation_id=conversation_id,
                assistant_msg_id=assistant_msg_id,
                error_code=DomainErrorCode.GENERATION_INVALID.value,
            )
            raise ConflictError(str(exc), code=DomainErrorCode.GENERATION_INVALID) from exc
        except Exception as exc:
            err_code = getattr(exc, "code", DomainErrorCode.RETRIEVAL_UNAVAILABLE)
            code_str = err_code.value if isinstance(err_code, DomainErrorCode) else str(err_code)
            self._commit_failure(
                conversation_id=conversation_id,
                assistant_msg_id=assistant_msg_id,
                error_code=code_str,
            )
            raise

    def _verify_pre_llm_checkpoint(
        self,
        session: Session,
        *,
        principal: Principal,
        conversation_id: UUID,
        direct_chunks: list[AuthoritativeChunk],
        history_turns: list[ChatHistoryTurn],
        as_of: Any,
    ) -> None:
        """Fail-closed checkpoint verifying principal, active gen, direct & history ACLs."""
        conv = session.get(Conversation, conversation_id)
        if conv is None or conv.owner_id != UUID(principal.user_id) or conv.deleted_at is not None:
            raise ConflictError("Hội thoại đã bị xóa.", code=DomainErrorCode.INTERRUPTED)
        fresh_p, auth_ver = self._authz.resolve_principal(session, UUID(principal.user_id))
        if auth_ver != principal.auth_version:
            raise ConflictError("Phiên người dùng đã thay đổi.", code=DomainErrorCode.INTERRUPTED)
        scope = self._authz.build_retrieval_scope(session, fresh_p, as_of=as_of)

        for ch in direct_chunks:
            if (
                not self._authz.can_read_document(session, fresh_p, ch.document_id)
                or scope.version_to_generation.get(ch.version_id) != ch.generation_id
            ):
                raise ConflictError(
                    "Quyền truy cập hoặc phiên bản tài liệu đã thay đổi.",
                    code=DomainErrorCode.INTERRUPTED,
                )

        hist_cids = [cid for t in history_turns for cid in t.source_chunk_ids]
        if hist_cids:
            rows = session.execute(
                select(
                    Chunk.id,
                    DocumentVersion.id,
                    DocumentVersion.status,
                    DocumentVersion.active_index_generation_id,
                    Document.id,
                    Document.status,
                )
                .join(DocumentVersion, Chunk.version_id == DocumentVersion.id)
                .join(Document, Document.id == DocumentVersion.document_id)
                .where(Chunk.id.in_(hist_cids))
            ).all()
            if len(rows) != len(set(hist_cids)):
                raise ConflictError(
                    "Ngữ cảnh lịch sử không còn hợp lệ.", code=DomainErrorCode.INTERRUPTED
                )
            for _, ver_id, v_status, gen_id, doc_id, d_status in rows:
                if (
                    d_status != "active"
                    or v_status != "READY"
                    or gen_id is None
                    or scope.version_to_generation.get(ver_id) != gen_id
                    or not self._authz.can_read_document(session, fresh_p, doc_id)
                ):
                    raise ConflictError(
                        "Quyền truy cập ngữ cảnh lịch sử đã thay đổi.",
                        code=DomainErrorCode.INTERRUPTED,
                    )

    def _commit_failure(
        self, *, conversation_id: UUID, assistant_msg_id: UUID, error_code: str
    ) -> None:
        with self._sf() as session:
            acquire_chat_admission_lock(session)
            _ = session.get(Conversation, conversation_id, with_for_update=True)
            session.execute(
                update(Message)
                .where(Message.id == assistant_msg_id, Message.status == "pending")
                .values(
                    status="failed",
                    error_code=error_code,
                    request_deadline_at=None,
                    pending_expires_at=None,
                )
            )
            session.commit()

    def _commit_completion(
        self,
        *,
        principal: Principal,
        conversation_id: UUID,
        assistant_msg_id: UUID,
        client_request_id: UUID,
        answer: str,
        answer_status: str,
        direct_chunks: list[AuthoritativeChunk],
        cited_labels: set[str],
        inherited_cids: list[UUID],
    ) -> dict[str, Any]:
        with self._sf() as session:
            acquire_chat_admission_lock(session)
            conv = session.get(Conversation, conversation_id, with_for_update=True)
            if (
                conv is None
                or conv.owner_id != UUID(principal.user_id)
                or conv.deleted_at is not None
            ):
                session.rollback()
                raise ConflictError("Hội thoại đã bị xóa.", code=DomainErrorCode.INTERRUPTED)
            # Re-verify user active, current ACL & active generation before committing (§8.4, §6.2)
            fresh_p, _ = self._authz.resolve_principal(session, UUID(principal.user_id))
            scope = self._authz.build_retrieval_scope(
                session, fresh_p, as_of=datetime.now(UTC).date()
            )
            for ch in direct_chunks:
                if (
                    not self._authz.can_read_document(session, fresh_p, ch.document_id)
                    or scope.version_to_generation.get(ch.version_id) != ch.generation_id
                ):
                    session.rollback()
                    raise ConflictError(
                        "Quyền truy cập tài liệu đã thay đổi.",
                        code=DomainErrorCode.INTERRUPTED,
                    )
            if inherited_cids:
                inh_docs = list(
                    session.scalars(
                        select(DocumentVersion.document_id)
                        .join(Chunk, Chunk.version_id == DocumentVersion.id)
                        .where(Chunk.id.in_(inherited_cids))
                    ).all()
                )
                for inh_doc_id in set(inh_docs):
                    if not self._authz.can_read_document(session, fresh_p, inh_doc_id):
                        session.rollback()
                        raise ConflictError(
                            "Quyền truy cập ngữ cảnh lịch sử đã thay đổi.",
                            code=DomainErrorCode.INTERRUPTED,
                        )

            res = session.execute(
                update(Message)
                .where(
                    Message.id == assistant_msg_id,
                    Message.status == "pending",
                    Message.request_deadline_at > func.clock_timestamp(),
                )
                .values(
                    content=answer,
                    status="completed",
                    answer_status=answer_status,
                    error_code=None,
                    request_deadline_at=None,
                    pending_expires_at=None,
                )
            )
            if int(getattr(res, "rowcount", 0) or 0) != 1:
                session.rollback()
                raise ConflictError(
                    "Yêu cầu đã hết hạn hoặc bị hủy.",
                    code=DomainErrorCode.INTERRUPTED,
                )

            direct_ids = {ch.chunk_id for ch in direct_chunks}
            ordinal = 1
            for idx, ch in enumerate(direct_chunks, start=1):
                label = f"S{idx}"
                session.add(
                    MessageSource(
                        message_id=assistant_msg_id,
                        chunk_id=ch.chunk_id,
                        citation_label=label,
                        ordinal=ordinal,
                        is_direct_context=True,
                        is_cited=(label in cited_labels),
                    )
                )
                ordinal += 1
            for cid in sorted(set(inherited_cids) - direct_ids, key=str):
                session.add(
                    MessageSource(
                        message_id=assistant_msg_id,
                        chunk_id=cid,
                        citation_label=None,
                        ordinal=ordinal,
                        is_direct_context=False,
                        is_cited=False,
                    )
                )
                ordinal += 1
            session.commit()
            msg = session.get(Message, assistant_msg_id)
            assert msg is not None
            payload = self._serialize_assistant_message(session, principal, msg, client_request_id)
            payload["meta"] = {
                "prompt_version": PROMPT_VERSION,
                "retrieval_mode": "hybrid_rerank",
            }
            return payload

    def upsert_feedback(
        self,
        session: Session,
        principal: Principal,
        message_id: UUID,
        *,
        rating: int,
        comment: str | None = None,
    ) -> Feedback:
        if rating not in (-1, 1):
            raise ValidationError("Đánh giá phải là +1 hoặc -1.")
        if comment is not None and len(comment) > 1000:
            raise ValidationError("Nhận xét tối đa 1.000 ký tự.")
        msg = session.get(Message, message_id)
        if msg is None or msg.role != "assistant" or msg.status != "completed":
            raise NotFoundError("Không tìm thấy tin nhắn.", code=DomainErrorCode.NOT_FOUND)
        _ = self.get_conversation(session, principal, msg.conversation_id)
        vis, _ = self._compute_message_visibility(session, principal, msg)
        if vis == "redacted":
            raise NotFoundError("Không tìm thấy tin nhắn.", code=DomainErrorCode.NOT_FOUND)

        existing = session.scalar(
            select(Feedback).where(
                Feedback.user_id == UUID(principal.user_id), Feedback.message_id == message_id
            )
        )
        if existing is not None:
            existing.rating = rating
            existing.comment = comment
            session.flush()
            return existing
        fb = Feedback(
            id=uuid4(),
            user_id=UUID(principal.user_id),
            message_id=message_id,
            rating=rating,
            comment=comment,
        )
        session.add(fb)
        session.flush()
        return fb

    def get_message_source(
        self, session: Session, principal: Principal, message_id: UUID, label: str
    ) -> dict[str, Any]:
        msg = session.get(Message, message_id)
        if msg is None or msg.role != "assistant" or msg.status != "completed":
            raise NotFoundError("Không tìm thấy nguồn trích dẫn.", code=DomainErrorCode.NOT_FOUND)
        _ = self.get_conversation(session, principal, msg.conversation_id)
        vis, citations = self._compute_message_visibility(session, principal, msg)
        if vis == "redacted":
            raise NotFoundError("Không tìm thấy nguồn trích dẫn.", code=DomainErrorCode.NOT_FOUND)
        cit = next((c for c in citations if c.label == label), None)
        if cit is None:
            raise NotFoundError("Không tìm thấy nguồn trích dẫn.", code=DomainErrorCode.NOT_FOUND)
        src = session.scalar(
            select(MessageSource).where(
                MessageSource.message_id == message_id,
                MessageSource.citation_label == label,
                MessageSource.is_cited.is_(True),
            )
        )
        if src is None:
            raise NotFoundError("Không tìm thấy nguồn trích dẫn.", code=DomainErrorCode.NOT_FOUND)
        ch = session.get(Chunk, src.chunk_id)
        assert ch is not None
        return {
            "citation": cit.model_dump(mode="json"),
            "snippet": ch.text,
            "can_download": not cit.is_stale,
        }
