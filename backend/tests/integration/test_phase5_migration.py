"""Exercise the new refresh-family migration inside a disposable PG schema."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import pytest
from alembic.migration import MigrationContext
from alembic.operations import Operations
from sqlalchemy import inspect

from tests.integration.test_phase5_admin import admin_env as admin_env

pytestmark = pytest.mark.integration_core


def test_refresh_family_migration_roundtrip(admin_env: dict[str, Any]):
    path = Path(__file__).resolve().parents[2] / "alembic/versions/0002_refresh_family_unique.py"
    spec = importlib.util.spec_from_file_location("phase5_family_migration", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with (
        admin_env["sf"]().bind.begin() as connection,
        Operations.context(MigrationContext.configure(connection)),
    ):
        module.downgrade()
        assert "uq_refresh_family_active" not in {
            x["name"] for x in inspect(connection).get_indexes("refresh_sessions")
        }
        module.upgrade()
        indexes = {x["name"]: x for x in inspect(connection).get_indexes("refresh_sessions")}
        assert indexes["uq_refresh_family_active"]["unique"]
        assert "revoked_at IS NULL" in str(indexes["uq_refresh_family_active"]["dialect_options"])
