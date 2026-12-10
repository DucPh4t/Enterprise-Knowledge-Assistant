"""FastAPI dependencies for DB sessions, dev auth, and Phase 4 services."""

from __future__ import annotations

from collections.abc import Generator
from pathlib import Path
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import Depends, Request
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
    if settings.llm_provider == "fake":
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
    request: Request,
    session: Annotated[Session, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> Principal:
    """Every ordinary API request uses a live JWT-backed session; no dev header bypass."""
    from app.services.auth import AuthService

    # Authorization header is read by the injected request dependency below.
    header = request.headers.get("authorization", "")
    if not header.lower().startswith("bearer "):
        raise AuthRequiredError()
    auth = getattr(request.app.state, "auth_service", None)
    if auth is None:
        auth = AuthService(settings=settings, authz=authz)
        request.app.state.auth_service = auth
    principal = auth.authenticate(session, header[7:])
    is_chat = request.url.path.endswith(("/messages", "/messages/stream"))
    if request.method == "POST" and (
        is_chat or request.url.path == "/api/v1/documents" or request.url.path.endswith("/versions")
    ):
        from app.api.v1.auth import get_limiter

        category = "chat" if is_chat else "upload"
        maximum = settings.chat_rate_per_min if category == "chat" else settings.upload_rate_per_min
        get_limiter(request).check(category, principal.user_id, maximum)
    return principal


def get_stream_principal(
    request: Request,
    sf: Annotated[sessionmaker[Session], Depends(get_session_factory)],
    settings: Annotated[Settings, Depends(get_settings)],
    authz: Annotated[AuthorizationService, Depends(get_authz_service)],
) -> Principal:
    """Release the authentication connection before stream admission and delivery."""
    with sf() as session:
        return get_current_principal(request, session, settings, authz)
