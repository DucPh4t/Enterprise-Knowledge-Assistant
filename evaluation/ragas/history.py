"""Immutable historical bytes and explicit code/document migration, never execute archived code."""

from __future__ import annotations

import json
import os
import tarfile
from pathlib import Path

from .contracts import GlobalStopError, sha

HISTORY = Path(
    os.environ.get(
        "EKA_HISTORY_ARCHIVE",
        str(
            Path.home()
            / ".codex/archives/EKA/phase7-2026-12-13/phase7-evaluation-history-2026-12-13.tar.gz"
        ),
    )
)
HISTORY_SHA = "a6cda439e4ffb6511b41e5377ccf9200a2756c300e779ee25cd71401113c92c6"
MANIFEST = "docs/archive/phase7-history-manifest.json"
MANIFEST_SHA = "16cc92690c0976d42665de293854966a89cc8a9e9f2407c74c6c5ff869a8f78b"


def history_manifest(root):
    path = root / MANIFEST
    if not path.is_file() or sha(path) != MANIFEST_SHA:
        raise GlobalStopError("Historical manifest missing or changed")
    value = json.loads(path.read_text())
    if (
        Path(value["archive"]["path"]).name != "phase7-evaluation-history-2026-12-13.tar.gz"
        or value["archive"]["sha256"] != HISTORY_SHA
    ):
        raise GlobalStopError("Historical archive identity changed")
    return value


def verify_history(root):
    import hashlib

    value = history_manifest(root)
    path = HISTORY
    if not path.is_file() or sha(path) != HISTORY_SHA:
        raise GlobalStopError("Historical archive changed")
    with tarfile.open(path) as archive:
        if set(archive.getnames()) != set(value["files"]):
            raise GlobalStopError("Archive member inventory mismatch")
        for member in archive:
            if (
                not member.isfile()
                or hashlib.sha256(archive.extractfile(member).read()).hexdigest()
                != value["files"][member.name]
            ):
                raise GlobalStopError("Historical member hash mismatch")
    if len(value["protected282"]) != 282 or any(
        value["files"].get(p) != h for p, h in value["protected282"].items()
    ):
        raise GlobalStopError("Protected282 lineage mismatch")
    return {
        "status": "PASS",
        "protected_n": 282,
        "archive_members_verified": len(value["files"]),
        "archive_sha256": HISTORY_SHA,
    }


def historical_json(root, path):
    m = history_manifest(root)
    if path not in m["files"]:
        raise GlobalStopError("Unknown historical source")
    with tarfile.open(HISTORY) as archive:
        import hashlib

        raw = archive.extractfile(path).read()
    if hashlib.sha256(raw).hexdigest() != m["files"][path]:
        raise GlobalStopError("Historical JSON changed")
    return json.loads(raw)


def verify_retention(root):
    verify_history(root)
    value = history_manifest(root)
    from .migrations import _file, verify_migrations

    approvals = verify_migrations(root, value)
    raw_paths = [rel for rel in value["files"] if rel.startswith("runs/")]
    for rel in raw_paths:
        if sha(_file(root, rel)) != value["files"][rel]:
            raise GlobalStopError("Historical raw execution evidence changed: " + rel)
    unchanged = []
    migrated = []
    for rel, h in value["protected282"].items():
        if rel in approvals["historical"]:
            migrated.append(rel)
        else:
            if sha(_file(root, rel)) != h:
                raise GlobalStopError("Frozen/raw/human source changed: " + rel)
            unchanged.append(rel)
    return {
        "status": "PASS",
        "protected_n": len(value["protected282"]),
        "archived_raw_paths_verified": len(raw_paths),
        "unchanged_active": unchanged,
        "archived_code_or_docs": migrated,
        "serving_migrations_verified": approvals["serving_migrations_verified"],
        "serving_source_paths_verified": approvals["serving_source_paths_verified"],
    }
