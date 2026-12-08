"""Unit tests for structured JSON logging redaction and domain error mapping."""

from __future__ import annotations

import json
import logging

from app.core.ids import reset_request_id, set_request_id
from app.core.logging import REDACTED, JsonRedactingFormatter, redact_mapping, redact_text


def test_redact_text_scrubs_bearer_api_keys_and_db_passwords() -> None:
    raw = (
        "Failed calling Bearer eyJhbGciOiJIUzI1NiJ9.abc.def "
        "with key sk-deepseek1234567890 and "
        "postgresql+psycopg://eka:SuperSecretPass@127.0.0.1:5432/eka"
    )
    scrubbed = redact_text(raw)

    assert "eyJhbGciOiJIUzI1NiJ9" not in scrubbed
    assert "sk-deepseek1234567890" not in scrubbed
    assert "SuperSecretPass" not in scrubbed
    assert REDACTED in scrubbed


def test_redact_mapping_scrubs_sensitive_keys_recursively() -> None:
    payload = {
        "route": "/api/v1/health/live",
        "password": "my-secret-password",
        "deepseek_api_key": "sk-1234567890abcdef",
        "headers": {
            "Authorization": "Bearer secret-jwt-token",
            "X-Request-ID": "16be23ae-a1cd-4ff3-b51d-e12cbdc75def",
        },
        "nested": {"raw_prompt": "Confidential question text"},
    }
    redacted = redact_mapping(payload)

    assert redacted["route"] == "/api/v1/health/live"
    assert redacted["password"] == REDACTED
    assert redacted["deepseek_api_key"] == REDACTED
    assert redacted["headers"]["Authorization"] == REDACTED
    assert redacted["headers"]["X-Request-ID"] == "16be23ae-a1cd-4ff3-b51d-e12cbdc75def"
    assert redacted["nested"]["raw_prompt"] == REDACTED


def test_json_formatter_outputs_valid_json_with_request_id_and_redaction() -> None:
    formatter = JsonRedactingFormatter()
    token = set_request_id("16be23ae-a1cd-4ff3-b51d-e12cbdc75def")
    try:
        record = logging.LogRecord(
            name="eka.test",
            level=logging.INFO,
            pathname=__file__,
            lineno=1,
            msg="Loaded key sk-testsecret9999999",
            args=(),
            exc_info=None,
        )
        record.authorization = "Bearer topsecret"
        record.status_code = 200
        rendered = formatter.format(record)
    finally:
        reset_request_id(token)

    parsed = json.loads(rendered)
    assert parsed["request_id"] == "16be23ae-a1cd-4ff3-b51d-e12cbdc75def"
    assert parsed["status_code"] == 200
    assert parsed["authorization"] == REDACTED
    assert "sk-testsecret9999999" not in parsed["message"]
    assert "topsecret" not in rendered
