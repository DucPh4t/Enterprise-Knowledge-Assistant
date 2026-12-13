"""Real DB/index observability and restore projection; isolated fixture schema/collection."""

import pytest

from tests.integration.test_phase4_pg_milvus import _upload_md
from tests.integration.test_phase4_pg_milvus import phase4_env as phase4_env

pytestmark = [pytest.mark.integration_core, pytest.mark.milvus]


def test_restore_projection_keeps_restricted_acl_and_exact_chunk_identity(phase4_env):
    from app.cli.rebuild import load_authoritative_chunks

    env = phase4_env
    ids = env["ids"]
    _upload_md(
        env["client"],
        ids["admin"],
        "Private restore probe",
        [ids["g_fin"]],
        "# Finance\nPrivate synthetic policy. " * 30,
    )
    assert env["worker"].run_once()
    chunks = load_authoritative_chunks(env["sf"])
    assert chunks
    from app.db.models import Group

    with env["sf"]() as session:
        expected_slug = session.get(Group, ids["g_fin"]).slug
    assert all(set(chunk.group_slugs) == {expected_slug} for chunk in chunks)
    env["milvus"].verify_collection_chunks(chunks)


def test_operational_snapshot_uses_database_clock_and_preserves_counts(phase4_env):
    from app.observability.collector import collect_snapshot

    value = collect_snapshot(phase4_env["sf"], unknown_generations=2)
    assert value.running_jobs == 0 and value.stale_lease_jobs == 0
    assert value.unknown_generations == 2 and value.collected_at.tzinfo is not None
