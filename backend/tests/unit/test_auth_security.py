"""Password and access-token boundary contracts (SEC01/02/38)."""

from __future__ import annotations

import json
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from queue import Queue
from uuid import UUID, uuid4

import jwt
import pytest
from pwdlib import PasswordHash
from pydantic import SecretStr

from app.core.config import Settings
from app.core.errors import AuthRequiredError, ConfigurationError, ServiceUnavailableError
from app.security import passwords
from app.security.passwords import PasswordHasher
from app.security.tokens import AccessTokenCodec


@pytest.fixture()
def auth_settings() -> Settings:
    return Settings(app_env="test", jwt_secret="auth-unit-secret-" + "a" * 64)


def test_password_hash_is_salted_argon2id_and_preserves_unicode() -> None:
    hasher = PasswordHasher()
    password = " mật khẩu Việt 🔐 "
    encoded = hasher.hash(password)
    assert encoded.startswith("$argon2id$")
    assert encoded != hasher.hash(password)
    assert hasher.verify(password, encoded)
    assert not hasher.verify(password.strip(), encoded)
    assert not hasher.verify("different password", encoded)
    assert not hasher.verify(password, "invalid-stored-hash")


@pytest.mark.parametrize("password", ["a" * 11, "🔐" * 129, ""])
def test_password_length_rejected_before_hashing(password: str) -> None:
    hasher = PasswordHasher()
    with pytest.raises(ValueError):
        hasher.hash(password)
    assert not hasher.verify(password, "invalid-stored-hash")


@pytest.mark.parametrize("password", ["🔐" * 12, "ậ" * 128])
def test_password_bounds_count_unicode_characters(password: str) -> None:
    hasher = PasswordHasher()
    assert hasher.verify(password, hasher.hash(password))


def test_oversized_password_does_not_reach_argon2(monkeypatch: pytest.MonkeyPatch) -> None:
    def unexpected_work(*_args: object, **_kwargs: object) -> None:
        pytest.fail("Oversized password reached expensive Argon2 work")

    monkeypatch.setattr(PasswordHash, "hash", unexpected_work)
    monkeypatch.setattr(PasswordHash, "verify", unexpected_work)
    hasher = PasswordHasher()
    with pytest.raises(ValueError):
        hasher.hash("🔐" * 129)
    assert not hasher.verify("🔐" * 129, "stored hash")


def test_password_work_has_two_shared_slots_and_bounded_queue_wait(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    entered: Queue[None] = Queue()
    rejected: Queue[None] = Queue()
    release = threading.Event()
    barrier = threading.Barrier(4)

    def expensive_verify(_self: PasswordHash, _password: str, _encoded: str) -> bool:
        entered.put(None)
        assert release.wait(timeout=3)
        return True

    monkeypatch.setattr(PasswordHash, "verify", expensive_verify)
    monkeypatch.setattr(passwords, "_HASH_WAIT_SECONDS", 0.05)

    def verify() -> bool:
        hasher = PasswordHasher()
        barrier.wait(timeout=3)
        try:
            return hasher.verify("valid password", "synthetic hash")
        except ServiceUnavailableError:
            rejected.put(None)
            return False

    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(verify) for _ in range(3)]
        barrier.wait(timeout=3)
        try:
            entered.get(timeout=1)
            entered.get(timeout=1)
            rejected.get(timeout=1)
            assert entered.empty()
        finally:
            release.set()
        assert sorted(future.result(timeout=3) for future in futures) == [False, True, True]


def test_access_token_roundtrip_has_fixed_claims_and_fifteen_minute_expiry(
    auth_settings: Settings,
) -> None:
    codec = AccessTokenCodec(auth_settings)
    user_id, family_id = uuid4(), uuid4()
    now = datetime.now(UTC).replace(microsecond=0)
    token = codec.encode(user_id, family_id, 3, now)
    claims = codec.decode(token)
    assert claims.user_id == user_id
    assert claims.family_id == family_id
    assert claims.auth_version == 3
    assert claims.expires_at == now + timedelta(minutes=15)
    payload = jwt.decode(
        token,
        auth_settings.jwt_secret.get_secret_value(),
        algorithms=["HS256"],
        audience="eka-web",
        issuer="eka",
    )
    assert payload["token_type"] == "access"
    assert jwt.get_unverified_header(token)["alg"] == "HS256"


def _payload() -> dict[str, object]:
    return {
        "iss": "eka",
        "aud": "eka-web",
        "exp": int((datetime.now(UTC) + timedelta(minutes=15)).timestamp()),
        "sub": str(UUID("15c5399c-9ee8-49d1-9011-bf969ad9b78b")),
        "sid": str(UUID("fe0a2b6e-7892-4f15-b9f3-bb989e3fe7cc")),
        "auth_version": 1,
        "token_type": "access",
    }


@pytest.mark.parametrize("missing", list(_payload()))
def test_access_token_requires_every_security_claim(auth_settings: Settings, missing: str) -> None:
    payload = _payload()
    del payload[missing]
    token = jwt.api_jws.encode(
        json.dumps(payload).encode(), auth_settings.jwt_secret.get_secret_value(), algorithm="HS256"
    )
    with pytest.raises(AuthRequiredError):
        AccessTokenCodec(auth_settings).decode(token)


@pytest.mark.parametrize(
    ("claim", "value"),
    [
        ("iss", "other"),
        ("iss", ["eka"]),
        ("aud", "other"),
        ("aud", ["eka-web"]),
        ("exp", "9999999999"),
        ("exp", 9999999999.0),
        ("exp", True),
        ("exp", 0),
        ("sub", "bad-user"),
        ("sub", 1),
        ("sid", "bad-family"),
        ("sid", 1),
        ("auth_version", True),
        ("auth_version", "1"),
        ("auth_version", 1.0),
        ("auth_version", 0),
        ("token_type", "refresh"),
    ],
)
def test_access_token_rejects_invalid_typed_claims(
    auth_settings: Settings, claim: str, value: object
) -> None:
    payload = _payload()
    payload[claim] = value
    token = jwt.api_jws.encode(
        json.dumps(payload).encode(), auth_settings.jwt_secret.get_secret_value(), algorithm="HS256"
    )
    with pytest.raises(AuthRequiredError):
        AccessTokenCodec(auth_settings).decode(token)


@pytest.mark.parametrize("algorithm", ["HS384", "HS512", "none"])
def test_access_token_rejects_other_algorithms(auth_settings: Settings, algorithm: str) -> None:
    secret = "" if algorithm == "none" else auth_settings.jwt_secret.get_secret_value()
    token = jwt.encode(_payload(), secret, algorithm=algorithm)
    with pytest.raises(AuthRequiredError):
        AccessTokenCodec(auth_settings).decode(token)


def test_access_token_rejects_tampering_and_short_secret(auth_settings: Settings) -> None:
    token = jwt.encode(_payload(), "attacker-key" * 4, algorithm="HS256")
    with pytest.raises(AuthRequiredError):
        AccessTokenCodec(auth_settings).decode(token)
    with pytest.raises(ConfigurationError):
        AccessTokenCodec(auth_settings.model_copy(update={"jwt_secret": SecretStr("short")}))
