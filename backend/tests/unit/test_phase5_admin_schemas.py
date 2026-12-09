"""Public admin input boundaries must reject unsafe/ambiguous mutations."""

from __future__ import annotations

import importlib
from uuid import uuid4

import pytest
from pydantic import ValidationError


def _schemas():  # type: ignore[no-untyped-def]
    return importlib.import_module("app.schemas.admin")


def test_create_user_normalizes_public_name_and_email_without_password_echo() -> None:
    schemas = _schemas()
    body = schemas.AdminUserCreateRequest(
        email="  ADMIN@EXAMPLE.LOCAL ",
        name="  Site admin  ",
        password="Unicode mật khẩu 123",
        role="admin",
        group_ids=[],
    )
    assert body.email == "admin@example.local"
    assert body.display_name == "Site admin"
    assert "Unicode mật khẩu 123" not in repr(body)


@pytest.mark.parametrize(
    "changes",
    [
        {"email": "bad email@example.local"},
        {"email": "x" * 250 + "@example.local"},
        {"name": "   "},
        {"name": "x" * 101},
        {"password": "x" * 11},
        {"password": "x" * 129},
        {"role": "root"},
        {"unexpected": True},
    ],
)
def test_create_user_rejects_invalid_boundaries(changes: dict[str, object]) -> None:
    payload = {
        "email": "admin@example.local",
        "name": "Admin",
        "password": "x" * 12,
        "role": "admin",
        "group_ids": [],
    }
    payload.update(changes)
    with pytest.raises(ValidationError):
        _schemas().AdminUserCreateRequest.model_validate(payload)


def test_group_and_acl_schemas_enforce_unique_ids_and_slug_contract() -> None:
    schemas = _schemas()
    assert schemas.AdminGroupCreateRequest(slug="  HR-TEAM ", name=" HR ").slug == "hr-team"
    for slug in ("all", " ALL ", "a", "bad slug", "-team", "x" * 65):
        with pytest.raises(ValidationError):
            schemas.AdminGroupCreateRequest(slug=slug, name="Group")
    group_id = uuid4()
    with pytest.raises(ValidationError):
        schemas.DocumentACLRequest(group_ids=[])
    with pytest.raises(ValidationError):
        schemas.DocumentACLRequest(group_ids=[group_id, group_id])
    with pytest.raises(ValidationError):
        schemas.AdminUserPatchRequest(group_ids=[group_id, group_id])
    with pytest.raises(ValidationError):
        schemas.AdminUserPatchRequest(role=None)


def test_bootstrap_cli_rejects_credential_arguments_without_echo(
    capsys: pytest.CaptureFixture[str],
) -> None:
    cli = importlib.import_module("app.cli.bootstrap_admin")
    assert cli.main(["--password", "secret-must-never-print"]) == 2
    output = capsys.readouterr()
    assert "secret-must-never-print" not in output.out + output.err
