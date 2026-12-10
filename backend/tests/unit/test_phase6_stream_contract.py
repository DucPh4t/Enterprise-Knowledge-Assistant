"""Public HTTP contracts for validated answer delivery."""

from uuid import uuid4

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app
from app.schemas.conversations import MessageItem, PostMessageResponse


def test_stream_requires_auth_before_headers():
    app = create_app(Settings(app_env="test", allow_external_llm=False))
    response = TestClient(app).post(
        f"/api/v1/conversations/{uuid4()}/messages/stream",
        json={"question": "Chính sách?", "client_request_id": str(uuid4())},
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTH_REQUIRED"


def test_shared_citation_shape_is_in_history_and_post_openapi():
    for model in (MessageItem, PostMessageResponse):
        schema = model.model_json_schema(mode="serialization")
        assert schema["properties"]["citations"]["items"] == {"$ref": "#/$defs/CitationItem"}
        assert {
            "source_path",
            "snippet",
            "locator",
            "page",
            "effective_from",
            "version_number",
        } <= (schema["$defs"]["CitationItem"]["properties"].keys())
