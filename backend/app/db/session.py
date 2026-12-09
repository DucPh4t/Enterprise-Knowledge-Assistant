"""SQLAlchemy engine and session management for API, worker, and reconciler."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from functools import lru_cache

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import Settings, get_settings


def normalize_db_url(raw_url: str) -> str:
    """Ensure SQLAlchemy uses psycopg v3 driver when postgresql:// is given."""
    if raw_url.startswith("postgresql://"):
        return "postgresql+psycopg://" + raw_url[len("postgresql://") :]
    return raw_url


@lru_cache(maxsize=4)
def get_engine(db_url: str | None = None) -> Engine:
    url = normalize_db_url(db_url or get_settings().database_url.get_secret_value())
    return create_engine(
        url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        future=True,
    )


@lru_cache(maxsize=4)
def get_session_factory(db_url: str | None = None) -> sessionmaker[Session]:
    return sessionmaker(bind=get_engine(db_url), autoflush=False, expire_on_commit=False)


def create_session_factory(settings: Settings) -> sessionmaker[Session]:
    """Build a SQLAlchemy sessionmaker from Settings."""
    return get_session_factory(settings.database_url.get_secret_value())


@contextmanager
def db_session(
    db_url: str | None = None, *, lock_timeout_ms: int | None = None
) -> Iterator[Session]:
    """Short-lived transactional session with optional bounded lock_timeout."""
    factory = get_session_factory(db_url)
    session = factory()
    try:
        if lock_timeout_ms is not None and lock_timeout_ms > 0:
            session.execute(text(f"SET LOCAL lock_timeout = '{int(lock_timeout_ms)}ms'"))
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
