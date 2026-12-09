"""HTTP boundary contracts for Phase 5."""

import pytest

from app.core.config import Settings
from app.core.errors import ForbiddenError
from app.security.http import validate_origin


def test_auth_origin_requires_exact_allowlisted_origin():
    settings = Settings(allow_external_llm=False)
    for origin in [None, "null", "http://localhost:5173.evil.test", "https://evil.test"]:
        with pytest.raises(ForbiddenError):
            validate_origin(origin, settings)
    validate_origin("http://localhost:5173", settings)


def test_rate_limit_is_atomic_hashed_and_returns_retry_after():
    from app.core.errors import RateLimitError, ServiceUnavailableError
    from app.security.http import RateLimiter

    class Client:
        def __init__(self):
            self.calls = []
            self.fail = False

        def eval(self, *args):
            self.calls.append(args)
            if self.fail:
                raise RuntimeError("offline")
            return [6, 37]

    client = Client()
    limiter = RateLimiter(client)
    with pytest.raises(RateLimitError) as exc:
        limiter.check("login-account", "private@example.local", 5)
    assert exc.value.headers == {"Retry-After": "37"}
    assert "private@example.local" not in repr(client.calls)
    client.fail = True
    with pytest.raises(ServiceUnavailableError):
        limiter.check("login-ip", "127.0.0.1", 5)
