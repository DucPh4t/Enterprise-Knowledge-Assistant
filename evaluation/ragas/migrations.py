"""Verify exact accepted source transitions against local Git objects; never fetch."""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import marshal
import os
import re
import shutil
import struct
import subprocess
from pathlib import Path, PurePosixPath

from .contracts import GlobalStopError, sha

CONTRACT_PATH = "evaluation/ragas/source-migrations.json"
CONTRACT_SHA = "43311725eb1a7bb1f6daf5a1945cc805afbdd78769a6df351b1e12fb13879023"
PHASE7_COMMIT = "646f1406f9914ef04e9bf3a928e02e307de4e891"
PHASE8_COMMIT = "8c9a5f1cc2d532cffe961e6634eb8cbf5c408450"


def _relative(value):
    if (
        not isinstance(value, str)
        or not value
        or "\\" in value
        or ":" in value
        or any(ord(c) < 32 for c in value)
        or PurePosixPath(value).is_absolute()
        or any(p in (".", "..", "") for p in value.split("/"))
    ):
        raise GlobalStopError("Invalid migration evidence path")
    return value


def _file(root, relative):
    relative = _relative(relative)
    path = root
    for component in PurePosixPath(relative).parts:
        path = path / component
        if path.is_symlink():
            raise GlobalStopError("Migration evidence must not use symlinks: " + relative)
    if not path.is_file():
        raise GlobalStopError("Migration evidence missing: " + relative)
    return path


def _unique_json(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise GlobalStopError("Duplicate migration evidence field")
        value[key] = item
    return value


def _document(root, relative, expected):
    if not isinstance(expected, str) or not re.fullmatch("[0-9a-f]{64}", expected):
        raise GlobalStopError("Invalid migration evidence hash")
    path = _file(root, relative)
    if sha(path) != expected:
        raise GlobalStopError("Migration evidence hash mismatch: " + relative)
    return json.loads(path.read_text(), object_pairs_hook=_unique_json)


def _git(root, *args):
    try:
        result = subprocess.run(  # noqa: S603 - fixed read-only git commands; no shell or fetch
            [
                shutil.which("git") or "/missing/git",
                "--no-lazy-fetch",
                "--no-replace-objects",
                "-C",
                str(root),
                *args,
            ],
            capture_output=True,
            check=False,
            timeout=30,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise GlobalStopError("Local approval Git evidence unavailable") from exc
    if result.returncode:
        raise GlobalStopError("Local approval Git evidence missing or invalid")
    return result.stdout


def _blob(root, commit, relative):
    relative = _relative(relative)
    return _git(root, "cat-file", "blob", commit + ":" + relative)


def _digest(data):
    return hashlib.sha256(data).hexdigest()


def _tree(root, commit):
    result = {}
    for raw in _git(root, "ls-tree", "-rz", commit, "--", "backend/app/").split(b"\0"):
        if not raw:
            continue
        metadata, name = raw.split(b"\t", 1)
        mode, kind, _ = metadata.split()
        path = _relative(name.decode())
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            raise GlobalStopError("Approved serving source is not a regular Git blob")
        result[path] = _digest(_blob(root, commit, path))
    if not result:
        raise GlobalStopError("Approved serving source inventory missing")
    return result


def _bytecode(root, cache, source, optimization, pytest_rewrite=False):
    """Validate generated cache bytes without loading/executing the cached code object."""
    data = _file(root, cache).read_bytes()
    source_path = _file(root, source)
    source_bytes = source_path.read_bytes()
    if len(data) < 16 or data[:4] != importlib.util.MAGIC_NUMBER:
        raise GlobalStopError("Unverified serving bytecode header: " + cache)
    flags = struct.unpack("<I", data[4:8])[0]
    if flags == 0:
        header = struct.pack(
            "<II", int(source_path.stat().st_mtime) & 0xFFFFFFFF, len(source_bytes) & 0xFFFFFFFF
        )
    elif flags in (1, 3):
        header = importlib.util.source_hash(source_bytes)
    else:
        raise GlobalStopError("Unverified serving bytecode flags: " + cache)
    if pytest_rewrite:
        from _pytest.assertion.rewrite import rewrite_asserts

        # Reproduce the pinned tool transformation from approved source, never load cache code.
        tree = ast.parse(source_bytes, filename=str(source_path))
        rewrite_asserts(tree, source_bytes, str(source_path), config=None)
        code = compile(tree, str(source_path), "exec", dont_inherit=True)
        del tree  # Match pytest: release AST references before canonical marshal serialization.
    else:
        code = compile(
            source_bytes, str(source_path), "exec", dont_inherit=True, optimize=optimization
        )
    if data[8:16] != header or data[16:] != marshal.dumps(code):
        raise GlobalStopError("Serving bytecode does not match approved source: " + cache)


def _working_tree(root, approved):
    allowed_dirs = set()
    caches = {}
    try:
        from _pytest.assertion import rewrite as pytest_rewriter
    except ImportError:
        pytest_tail = None  # No cache exemption: unsupported tool caches fail as unknown files.
    else:
        pytest_tail = pytest_rewriter.PYC_TAIL
    for path in approved:
        relative = Path(path)
        allowed_dirs.update(str(p) for p in relative.parents if str(p) != ".")
        if path.endswith(".py"):
            for optimization in (0, 1, 2):
                cache = Path(
                    importlib.util.cache_from_source(
                        str(root / path), optimization=str(optimization) if optimization else ""
                    )
                ).relative_to(root)
                caches[str(cache)] = (path, optimization)
                allowed_dirs.add(str(cache.parent))
            if pytest_tail is not None:
                rewritten = str(relative.parent / "__pycache__" / (relative.stem + pytest_tail))
                caches[rewritten] = (path, 0, True)
    for path in (root / "backend/app").rglob("*"):
        relative = str(path.relative_to(root))
        if path.is_symlink():
            raise GlobalStopError("Unapproved serving symlink: " + relative)
        if path.is_dir():
            if relative not in allowed_dirs:
                raise GlobalStopError("Unapproved serving directory: " + relative)
        elif not path.is_file():
            raise GlobalStopError("Unapproved serving file type: " + relative)
        elif relative in approved:
            continue  # These exact source bytes were checked against the approved tree first.
        elif relative in caches:
            _bytecode(root, relative, *caches[relative])
        else:
            raise GlobalStopError("Unapproved serving file: " + relative)


def _index(rows, field):
    if not isinstance(rows, list):
        raise GlobalStopError("Migration inventory must be a list")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or field not in row:
            raise GlobalStopError("Malformed migration record")
        key = _relative(row[field])
        if key in result:
            raise GlobalStopError("Duplicate migration path: " + key)
        result[key] = row
    return result


def _verify(root, historical):
    contract = _document(root, CONTRACT_PATH, CONTRACT_SHA)
    if (
        set(contract)
        != {
            "schema",
            "phase7_approved_commit",
            "phase8_approved_commit",
            "phase7_migration_manifest",
            "approval_evidence",
            "historical_migrations",
            "serving_migrations",
        }
        or type(contract["schema"]) is not int
        or contract["schema"] != 1
    ):
        raise GlobalStopError("Unsupported migration contract schema")
    if (
        contract["phase7_approved_commit"] != PHASE7_COMMIT
        or contract["phase8_approved_commit"] != PHASE8_COMMIT
    ):
        raise GlobalStopError("Approved release identity changed")
    for commit in (PHASE7_COMMIT, PHASE8_COMMIT):
        if _git(root, "cat-file", "-t", commit).strip() != b"commit":
            raise GlobalStopError("Approval must identify a commit")
    _git(root, "merge-base", "--is-ancestor", PHASE7_COMMIT, PHASE8_COMMIT)
    _git(root, "merge-base", "--is-ancestor", PHASE8_COMMIT, "HEAD")

    evidence = contract["approval_evidence"]
    required = {
        PHASE7_COMMIT: "HUMAN_ACCEPTED",
        PHASE8_COMMIT: "HUMAN_ACCEPTED_WITH_DOCUMENTED_LIMITATIONS",
    }
    if not isinstance(evidence, list) or len(evidence) != 2:
        raise GlobalStopError("Two exact release approvals are required")
    seen = set()
    for row in evidence:
        if set(row) != {"commit", "path", "sha256", "required_status"}:
            raise GlobalStopError("Malformed release approval evidence")
        commit = row["commit"]
        if commit in seen or row["required_status"] != required.get(commit):
            raise GlobalStopError("Unrecognized release approval")
        seen.add(commit)
        document = _document(root, row["path"], row["sha256"])
        if _digest(_blob(root, commit, row["path"])) != row["sha256"]:
            raise GlobalStopError("Approval document differs from accepted commit")
        if document.get("status") != required[commit]:
            raise GlobalStopError("Human acceptance evidence missing")
        if commit == PHASE8_COMMIT and document.get("human_final_acceptance") is not True:
            raise GlobalStopError("Phase8 human confirmation missing")

    source = contract["phase7_migration_manifest"]
    if set(source) != {"path", "sha256"}:
        raise GlobalStopError("Malformed original migration manifest binding")
    original_migrations = _document(root, source["path"], source["sha256"])
    if _digest(_blob(root, PHASE7_COMMIT, source["path"])) != source["sha256"]:
        raise GlobalStopError("Original migration manifest differs from approved commit")

    old_tree, new_tree = _tree(root, PHASE7_COMMIT), _tree(root, PHASE8_COMMIT)
    expected_serving = {
        path: {
            "path": path,
            "original_commit": PHASE7_COMMIT,
            "original_sha256": old_tree.get(path),
            "approved_commit": PHASE8_COMMIT,
            "migrated_sha256": new_tree.get(path),
        }
        for path in old_tree.keys() | new_tree.keys()
        if old_tree.get(path) != new_tree.get(path)
    }
    if _index(contract["serving_migrations"], "path") != expected_serving:
        raise GlobalStopError("Serving migration inventory/hash differs from approved Git trees")
    tracked = {
        _relative(p.decode())
        for p in _git(root, "ls-files", "-z", "--", "backend/app/").split(b"\0")
        if p
    }
    if tracked != set(new_tree):
        raise GlobalStopError("Unapproved serving source path inventory")
    for path, expected in new_tree.items():
        if sha(_file(root, path)) != expected:
            raise GlobalStopError("Unapproved serving source modification: " + path)
    _working_tree(root, new_tree)

    expected_history = {}
    for path, original in historical["protected282"].items():
        row = original_migrations["files"][path]
        if row["original_sha256"] != original or row["protected"] is not True:
            raise GlobalStopError("Original migration evidence does not bind protected source")
        if row["status"] != "RETAINED_BYTE_IDENTICAL":
            if row["status"] not in {
                "ARCHIVE_ONLY",
                "MIGRATED_OR_CONSOLIDATED",
                "CURRENT_PATH_CHANGED_OR_REPLACED_ORIGINAL_ARCHIVED",
            }:
                raise GlobalStopError("Unknown original migration disposition")
            target = row["new_path"]
            expected_history[path] = {
                "original_path": path,
                "original_sha256": original,
                "approved_commit": PHASE7_COMMIT,
                "target_kind": "active" if target else "archive",
                "target_path": target or path,
                "migrated_sha256": row["new_path_sha256"] if target else original,
            }
        if path in expected_serving:
            if path in expected_history or old_tree.get(path) != original:
                raise GlobalStopError("Ambiguous historical serving migration")
            expected_history[path] = {
                "original_path": path,
                "original_sha256": original,
                "approved_commit": PHASE8_COMMIT,
                "target_kind": "active",
                "target_path": path,
                "migrated_sha256": new_tree.get(path),
            }
    rows = _index(contract["historical_migrations"], "original_path")
    if rows != expected_history:
        raise GlobalStopError("Historical migration path/hash/approval binding changed")
    for path, row in rows.items():
        target, commit = _relative(row["target_path"]), row["approved_commit"]
        if target != path or row["target_kind"] == "archive":
            if (root / path).exists() or (root / path).is_symlink():
                raise GlobalStopError("Retired historical path was reintroduced: " + path)
            if _git(root, "ls-tree", "-z", commit, "--", path):
                raise GlobalStopError("Historical path was not retired by approved commit")
        if row["target_kind"] == "active":
            expected = row["migrated_sha256"]
            if _digest(_blob(root, commit, target)) != expected:
                raise GlobalStopError("Migrated source differs from approved commit: " + target)
            if sha(_file(root, target)) != expected:
                raise GlobalStopError("Migrated source hash mismatch: " + target)
        elif historical["files"].get(target) != row["migrated_sha256"]:
            raise GlobalStopError("Archived migration has no immutable original evidence")
    return {
        "historical": rows,
        "serving_migrations_verified": len(expected_serving),
        "serving_source_paths_verified": len(new_tree),
    }


def verify_migrations(root, historical):
    """Fail closed on absent Git objects, documents, exact records or active bytes."""
    try:
        return _verify(Path(root), historical)
    except (KeyError, TypeError, ValueError, OSError, SyntaxError) as exc:
        raise GlobalStopError("Malformed or missing migration verification evidence") from exc
