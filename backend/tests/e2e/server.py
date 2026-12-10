"""Real PG/Redis/Milvus browser fixture with fake model providers.

Run via Playwright's webServer. Schema/collection/storage are disposable; the
ordinary JWT dependency is active. Test-control routes exist only in this app.
"""

from __future__ import annotations

import argparse
import contextlib
import threading
from datetime import UTC, datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import UUID, uuid4

import jwt
import redis
from fastapi import Body
from pydantic import SecretStr
from sqlalchemy import select

from app.api.deps import get_current_principal
from app.cli.serve import create_server
from app.core.config import REPO_ROOT, get_settings
from app.db.models import DocumentVersion, IngestionJob, RefreshSession, User
from app.providers.model_client import HttpEmbeddingProvider, HttpRerankerProvider
from app.security.http import RateLimiter
from app.security.passwords import PasswordHasher
from app.services.auth import AuthService
from tests.integration.test_phase4_pg_milvus import _upload_md, phase4_env

PASSWORD = "Browser test password 123!"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--real-models", action="store_true")
    args = parser.parse_args()
    output = REPO_ROOT / ".local" / "phase6"
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="eka-browser-") as temporary:
        fixture = phase4_env.__wrapped__(Path(temporary))
        env = next(fixture)
        stop, paused = threading.Event(), threading.Event()
        worker_lock = threading.Lock()
        namespace = "eka:test:browser:" + uuid4().hex
        redis_client = redis.Redis.from_url(env["settings"].redis_url, socket_timeout=3)
        worker_thread: threading.Thread | None = None
        try:
            app = env["client"].app
            if args.real_models:
                # Replace providers before any test document is ingested. Each
                # mode gets a fresh collection; real/fake embeddings never mix.
                embedder = HttpEmbeddingProvider(base_url=env["settings"].model_service_url)
                reranker = HttpRerankerProvider(base_url=env["settings"].model_service_url)
                env["worker"]._embedder = embedder
                app.state.retriever._embedder = embedder
                app.state.retriever._reranker = reranker
                env["chat_service"]._reranker = reranker
            settings = env["settings"].model_copy(
                update={
                    "jwt_secret": SecretStr("browser-fixture-secret-" + "x" * 64),
                    "allowed_auth_origins": "http://localhost:5173,http://127.0.0.1:5173",
                    "login_rate_per_min": 1000,
                    "refresh_rate_per_min": 1000,
                    "upload_rate_per_min": 1000,
                    "chat_rate_per_min": 1000,
                }
            )
            users: dict[str, dict[str, str]] = {}
            with env["sf"]() as session:
                encoded = PasswordHasher(settings).hash(PASSWORD)
                for key in ("admin", "mgr_hr", "emp_hr", "emp_fin"):
                    user = session.get(User, env["ids"][key])
                    user.password_hash = encoded
                    users[key] = {"id": str(user.id), "email": user.email, "password": PASSWORD}
                outsider = User(
                    id=uuid4(),
                    email=f"outsider-{uuid4().hex[:8]}@eka.local",
                    display_name="Nhân viên chưa được cấp nhóm",
                    password_hash=encoded,
                    role="employee",
                    is_active=True,
                    auth_version=1,
                )
                session.add(outsider)
                session.commit()
                users["outsider"] = {
                    "id": str(outsider.id),
                    "email": outsider.email,
                    "password": PASSWORD,
                }
            hr = _upload_md(
                env["client"],
                env["ids"]["mgr_hr"],
                "Chính sách nghỉ phép",
                [env["ids"]["g_hr"]],
                "# Chính sách nghỉ phép\n\nNhân viên được nghỉ phép mười lăm ngày mỗi năm.",
                filename="Chính sách nghỉ phép.md",
            )
            assert env["worker"].run_once()
            finance = _upload_md(
                env["client"],
                env["ids"]["admin"],
                "Finance private policy",
                [env["ids"]["g_fin"]],
                "# Finance private policy\n\n"
                "PRIVATE_BROWSER_CANARY_64728: reserved finance salary.",
            )
            assert env["worker"].run_once()
            del app.dependency_overrides[get_current_principal]
            app.dependency_overrides[get_settings] = lambda: settings
            app.state.settings = settings
            app.state.auth_service = AuthService(settings=settings)
            app.state.rate_limiter = RateLimiter(redis_client, namespace=namespace)

            @app.get("/__test/info")
            def info() -> dict[str, object]:
                return {
                    "users": users,
                    "groups": {key: str(env["ids"][key]) for key in ("g_hr", "g_fin", "g_all")},
                    "documents": {"hr": hr, "finance": finance},
                    "models": {
                        "embedding": env["worker"]._embedder.model_name,
                        "embedding_revision": env["worker"]._embedder.model_revision,
                        "reranker": app.state.retriever._reranker.model_name,
                        "reranker_revision": app.state.retriever._reranker.model_revision,
                        "generator": "fake-deterministic-llm",
                        "shared_sidecar": args.real_models,
                    },
                }

            @app.post("/__test/worker")
            def worker_control(pause: bool = Body(embed=True)) -> dict[str, bool]:
                with worker_lock:
                    if pause:
                        paused.set()
                    else:
                        paused.clear()
                return {"paused": paused.is_set()}

            @app.post("/__test/fail-job/{job_id}")
            def fail_job(job_id: UUID) -> dict[str, str]:
                # Only a queued job is changed, while the worker is paused. The
                # browser still exercises the production retry/permission path.
                assert paused.is_set()
                with env["sf"]() as session:
                    job = session.get(IngestionJob, job_id, with_for_update=True)
                    assert job is not None and job.status == "QUEUED"
                    version = session.get(DocumentVersion, job.version_id, with_for_update=True)
                    job.status = "FAILED"
                    job.error_code = "RETRIEVAL_UNAVAILABLE"
                    job.error_detail_safe = "Fixture: tạm thời chưa có dịch vụ mô hình."
                    job.is_retriable = True
                    job.finished_at = datetime.now(UTC)
                    version.status = "FAILED"
                    session.commit()
                return {"status": "FAILED"}

            @app.get("/__test/expired-access/{user_id}")
            def expired_access(user_id: UUID) -> dict[str, str]:
                with env["sf"]() as session:
                    user = session.get(User, user_id)
                    family = session.scalar(
                        select(RefreshSession.family_id).where(
                            RefreshSession.user_id == user_id,
                            RefreshSession.revoked_at.is_(None),
                        )
                    )
                    assert user is not None and family is not None
                    token = jwt.encode(
                        {
                            "iss": settings.jwt_issuer,
                            "aud": settings.jwt_audience,
                            "exp": int((datetime.now(UTC) - timedelta(seconds=1)).timestamp()),
                            "sub": str(user_id),
                            "sid": str(family),
                            "auth_version": user.auth_version,
                            "token_type": "access",
                        },
                        settings.jwt_secret.get_secret_value(),
                        algorithm="HS256",
                    )
                return {"access_token": token}

            def work() -> None:
                while not stop.is_set():
                    if paused.is_set():
                        stop.wait(0.1)
                        continue
                    with worker_lock:
                        progressed = False if paused.is_set() else env["worker"].run_once()
                    if not progressed:
                        stop.wait(0.1)

            worker_thread = threading.Thread(target=work, name="e2e-worker", daemon=True)
            worker_thread.start()
            server = create_server(settings)
            server.config.app = app
            server.config.port = args.port
            server.run()
        finally:
            stop.set()
            if worker_thread is not None:
                worker_thread.join(timeout=30)
                assert not worker_thread.is_alive(), "Browser worker did not stop before cleanup"
            keys = list(redis_client.scan_iter(namespace + ":*"))
            if keys:
                redis_client.delete(*keys)
            redis_client.close()
            with contextlib.suppress(StopIteration):
                next(fixture)


if __name__ == "__main__":
    main()
