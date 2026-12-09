"""FastAPI dependencies for DB sessions, dev auth, and Phase 4 services."""

from __future__ import annotations

from collections.abc import Generator
from pathlib import Path
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import Depends, Header, Request
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings
from app.core.errors import AuthRequiredError
from app.domain.rag import Principal
from app.providers.llm import DeepSeekLLMProvider, FakeLLMProvider, LLMProvider
from app.providers.model_client import HttpEmbeddingProvider, HttpRerankerProvider
from app.retrieval.hybrid import MilvusRetriever
from app.retrieval.milvus_store import MilvusConfig, MilvusStore
from app.retrieval.pg_repository import PgChunkRepository
from app.services.authz import AuthorizationService
from app.services.chat import ChatService
from app.services.documents import DocumentService
from app.storage.local import LocalPrivateStorageProvider


def get_session_factory(request: Request) -> sessionmaker[Session]:
    sf: sessionmaker[Session] = request.app.state.session_factory
    return sf


def get_db_session(
    sf: Annotated[sessionmaker[Session], Depends(get_session_factory)],
) -> Generator[Session, None, None]:
    with sf() as session:
        yield session


def get_request_uuid(request: Request) -> UUID:
    rid = getattr(request.state, "request_id", None)
    if isinstance(rid, str):
        try:
            return UUID(rid)
        except ValueError:
            pass
    return uuid4()


def get_authz_service(request: Request) -> AuthorizationService:
    svc = getattr(request.app.state, "authz_service", None)
    if isinstance(svc, AuthorizationService):
        return svc
    svc = AuthorizationService()
    request.app.state.authz_service = svc
    return svc


def get_storage_provider(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
) -> LocalPrivateStorageProvider:
    storage = getattr(request.app.state, "storage_provider", None)
    if isinstance(storage, LocalPrivateStorageProvider):
        return storage
    storage = LocalPrivateStorageProvider(Path(settings.storage_root))
    request.app.state.storage_provider = storage
    return storage


def get_document_service(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
    storage: Annotated[LocalPrivateStorageProvider, Depends(get_storage_provider)],
) -> DocumentService:
    svc = getattr(request.app.state, "document_service", None)
    if isinstance(svc, DocumentService):
        return svc
    svc = DocumentService(
        authz=authz,
        storage=storage,
        max_upload_bytes=settings.max_upload_bytes,
    )
    request.app.state.document_service = svc
    return svc


def _build_llm_provider(settings: Settings) -> LLMProvider:
    if settings.llm_provider == "fake" or not settings.allow_external_llm:
        return FakeLLMProvider()
    return DeepSeekLLMProvider.from_settings(settings)


def get_chat_service(
    request: Request,
    settings: Annotated[Settings, Depends(get_settings)],
    sf: Annotated[sessionmaker[Session], Depends(get_session_factory)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> ChatService:
    svc = getattr(request.app.state, "chat_service", None)
    if isinstance(svc, ChatService):
        return svc

    chunk_repo = getattr(request.app.state, "chunk_repo", None)
    if not isinstance(chunk_repo, PgChunkRepository):
        chunk_repo = PgChunkRepository(sf)
        request.app.state.chunk_repo = chunk_repo

    retriever = getattr(request.app.state, "retriever", None)
    if retriever is None:
        store = MilvusStore(
            MilvusConfig(
                uri=settings.milvus_uri,
                collection=settings.milvus_collection,
                consistency_level=settings.milvus_consistency_level,
            )
        )
        embedder = HttpEmbeddingProvider(
            base_url=settings.model_service_url,
            timeout_seconds=float(settings.model_service_timeout_seconds),
        )
        reranker = HttpRerankerProvider(
            base_url=settings.model_service_url,
            timeout_seconds=float(settings.model_service_timeout_seconds),
        )
        retriever = MilvusRetriever(
            store=store,
            repository=chunk_repo,
            embedder=embedder,
            reranker=reranker,
        )
        request.app.state.retriever = retriever

    llm = getattr(request.app.state, "llm_provider", None) or _build_llm_provider(settings)
    request.app.state.llm_provider = llm

    svc = ChatService(
        session_factory=sf,
        authz=authz,
        chunk_repo=chunk_repo,
        retriever=retriever,
        llm_provider=llm,
        reranker=getattr(retriever, "_reranker", None),
        settings=settings,
    )
    request.app.state.chat_service = svc
    return svc


def get_current_principal(
    session: Annotated[Session, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
    x_dev_user_id: Annotated[str | None, Header(alias="X-Dev-User-Id")] = None,
) -> Principal:
    """Resolve authenticated principal.

    In Phase 4, only guarded dev/test auth bypass via `X-Dev-User-Id` is active
    when `ALLOW_DEV_AUTH_BYPASS=true` and `APP_ENV in ("development", "test")`.
    """
    if not (settings.allow_dev_auth_bypass and settings.app_env in {"development", "test"}):
        raise AuthRequiredError("Yêu cầu xác thực.")
    if not x_dev_user_id:
        raise AuthRequiredError("Thiếu thông tin xác thực người dùng.")
    try:
        user_id = UUID(x_dev_user_id)
    except ValueError as exc:
        raise AuthRequiredError("Định dạng mã người dùng không hợp lệ.") from exc
    return authz.resolve_dev_principal(session, settings, user_id)
