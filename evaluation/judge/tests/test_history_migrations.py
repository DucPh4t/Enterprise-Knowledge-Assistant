"""Exact approval/source bindings, with local Git fixtures and no network or model calls."""

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def digest(data):
    return hashlib.sha256(data).hexdigest()


@pytest.fixture
def migration_repo(tmp_path, monkeypatch):
    from evaluation.ragas import history, migrations

    def write(path, data):
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    def git(*args):
        return subprocess.check_output(  # noqa: S603 - fixed local Git fixture commands
            [
                shutil.which("git") or "/missing/git",
                "-c",
                "core.hooksPath=/dev/null",
                "-C",
                str(tmp_path),
                *args,
            ]
        )

    def commit():
        git("add", ".")
        git(
            "-c",
            "commit.gpgsign=false",
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.test",
            "commit",
            "-qm",
            "Fixture approval",
        )
        return git("rev-parse", "HEAD").decode().strip()

    git("init", "-q")
    original = {
        "backend/app/service.py": b"# original serving source\n",
        "evaluation/legacy.py": b"original evaluator\n",
        "docs/retired.json": b"original retired evidence\n",
        "data/frozen.json": b"immutable benchmark\n",
    }
    historical = {
        "protected282": {path: digest(data) for path, data in original.items()},
        "files": {
            **{path: digest(data) for path, data in original.items()},
            "runs/test/raw.json": digest(b"raw result\n"),
        },
    }
    write("backend/app/service.py", original["backend/app/service.py"])
    write("data/frozen.json", original["data/frozen.json"])
    write("runs/test/raw.json", b"raw result\n")
    write("evaluation/ragas/new.py", b"accepted evaluator\n")
    p7_manifest = {
        "files": {
            path: {
                "original_sha256": digest(data),
                "protected": True,
                "status": "RETAINED_BYTE_IDENTICAL",
                "new_path": path,
                "new_path_sha256": digest(data),
            }
            for path, data in original.items()
        }
    }
    p7_manifest["files"]["evaluation/legacy.py"].update(
        status="MIGRATED_OR_CONSOLIDATED",
        new_path="evaluation/ragas/new.py",
        new_path_sha256=digest(b"accepted evaluator\n"),
    )
    p7_manifest["files"]["docs/retired.json"].update(
        status="ARCHIVE_ONLY",
        new_path=None,
        new_path_sha256=None,
    )
    write("docs/p7-migration.json", json.dumps(p7_manifest).encode())
    write("docs/p7-acceptance.json", b'{"status":"HUMAN_ACCEPTED"}')
    p7 = commit()
    write("backend/app/service.py", b"# approved phase8 serving source\n")
    write("backend/app/metrics.py", b"# approved new module\n")
    write(
        "docs/p8-acceptance.json",
        b'{"status":"HUMAN_ACCEPTED_WITH_DOCUMENTED_LIMITATIONS","human_final_acceptance":true}',
    )
    p8 = commit()
    contract = {
        "schema": 1,
        "phase7_approved_commit": p7,
        "phase8_approved_commit": p8,
        "phase7_migration_manifest": {
            "path": "docs/p7-migration.json",
            "sha256": digest((tmp_path / "docs/p7-migration.json").read_bytes()),
        },
        "approval_evidence": [
            {
                "commit": p7,
                "path": "docs/p7-acceptance.json",
                "sha256": digest((tmp_path / "docs/p7-acceptance.json").read_bytes()),
                "required_status": "HUMAN_ACCEPTED",
            },
            {
                "commit": p8,
                "path": "docs/p8-acceptance.json",
                "sha256": digest((tmp_path / "docs/p8-acceptance.json").read_bytes()),
                "required_status": "HUMAN_ACCEPTED_WITH_DOCUMENTED_LIMITATIONS",
            },
        ],
        "historical_migrations": [
            {
                "original_path": "evaluation/legacy.py",
                "original_sha256": digest(original["evaluation/legacy.py"]),
                "approved_commit": p7,
                "target_kind": "active",
                "target_path": "evaluation/ragas/new.py",
                "migrated_sha256": digest(b"accepted evaluator\n"),
            },
            {
                "original_path": "docs/retired.json",
                "original_sha256": digest(original["docs/retired.json"]),
                "approved_commit": p7,
                "target_kind": "archive",
                "target_path": "docs/retired.json",
                "migrated_sha256": digest(original["docs/retired.json"]),
            },
            {
                "original_path": "backend/app/service.py",
                "original_sha256": digest(original["backend/app/service.py"]),
                "approved_commit": p8,
                "target_kind": "active",
                "target_path": "backend/app/service.py",
                "migrated_sha256": digest(b"# approved phase8 serving source\n"),
            },
        ],
        "serving_migrations": [
            {
                "path": "backend/app/service.py",
                "original_commit": p7,
                "original_sha256": digest(original["backend/app/service.py"]),
                "approved_commit": p8,
                "migrated_sha256": digest(b"# approved phase8 serving source\n"),
            },
            {
                "path": "backend/app/metrics.py",
                "original_commit": p7,
                "original_sha256": None,
                "approved_commit": p8,
                "migrated_sha256": digest(b"# approved new module\n"),
            },
        ],
    }
    monkeypatch.setattr(migrations, "PHASE7_COMMIT", p7)
    monkeypatch.setattr(migrations, "PHASE8_COMMIT", p8)
    monkeypatch.setattr(history, "history_manifest", lambda root: historical)
    monkeypatch.setattr(history, "verify_history", lambda root: {"status": "PASS"})

    def save():
        write(migrations.CONTRACT_PATH, json.dumps(contract).encode())
        monkeypatch.setattr(
            migrations, "CONTRACT_SHA", digest((tmp_path / migrations.CONTRACT_PATH).read_bytes())
        )

    save()
    return tmp_path, historical, contract, save


def test_approved_migration_reconciles_serving_and_archive(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    result = verify_retention(root)
    assert result["protected_n"] == 4
    assert result["archived_raw_paths_verified"] == 1
    assert len(result["archived_code_or_docs"]) == 3
    assert result["serving_source_paths_verified"] == 2
    assert result["serving_migrations_verified"] == 2


@pytest.mark.parametrize(
    "path",
    [
        "backend/app/service.py",
        "backend/app/metrics.py",
        "evaluation/ragas/new.py",
        "data/frozen.json",
        "runs/test/raw.json",
    ],
)
def test_unauthorized_modification_fails(migration_repo, path):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    (root / path).write_bytes(b"unauthorized change\n")
    with pytest.raises(RuntimeError):
        verify_retention(root)


@pytest.mark.parametrize(
    "path",
    [
        "docs/p7-acceptance.json",
        "docs/p8-acceptance.json",
        "docs/p7-migration.json",
        "evaluation/ragas/new.py",
    ],
)
def test_missing_approval_or_target_evidence_fails(migration_repo, path):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    (root / path).unlink()
    with pytest.raises(RuntimeError):
        verify_retention(root)


@pytest.mark.parametrize(
    "field",
    ["original_sha256", "migrated_sha256", "approved_commit", "original_path", "target_path"],
)
def test_resealed_contract_cannot_invent_a_migration(migration_repo, field):
    from evaluation.ragas.history import verify_retention

    root, _, contract, save = migration_repo
    contract["historical_migrations"][0][field] = {
        "original_sha256": "0" * 64,
        "migrated_sha256": "1" * 64,
        "approved_commit": "2" * 40,
        "original_path": "data/frozen.json",
        "target_path": "../outside.py",
    }[field]
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_missing_commit_objects_fails_without_fetch(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    (root / ".git").rename(root / "unavailable-git")
    with pytest.raises(RuntimeError):
        verify_retention(root)


@pytest.mark.parametrize(
    "path", ["evaluation/legacy.py", "docs/retired.json", "backend/app/unapproved.py"]
)
def test_retired_path_reintroduction_and_new_serving_source_fail(migration_repo, path):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_bytes(b"unapproved source\n")
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_duplicate_and_missing_contract_rows_fail(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, contract, save = migration_repo
    first = contract["historical_migrations"][0]
    contract["historical_migrations"].append(first.copy())
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)
    contract["historical_migrations"].pop()
    contract["serving_migrations"].pop()
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_pinned_contract_tampering_and_symlink_target_fail(migration_repo):
    from evaluation.ragas import migrations
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    ledger = root / migrations.CONTRACT_PATH
    original = ledger.read_bytes()
    ledger.write_bytes(original + b" ")
    with pytest.raises(RuntimeError):
        verify_retention(root)
    ledger.write_bytes(original)
    path = root / "evaluation/ragas/new.py"
    data = path.read_bytes()
    path.unlink()
    (root / "same-bytes.py").write_bytes(data)
    path.symlink_to(root / "same-bytes.py")
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_release_migration_contract_against_actual_accepted_git_objects():
    from evaluation.ragas.history import history_manifest
    from evaluation.ragas.migrations import verify_migrations

    result = verify_migrations(ROOT, history_manifest(ROOT))
    assert len(result["historical"]) == 51
    assert result["serving_migrations_verified"] == 15
    assert result["serving_source_paths_verified"] == 85


def test_retention_never_accepts_migrations_without_original_archive(tmp_path, monkeypatch):
    from evaluation.ragas import history

    monkeypatch.setattr(history, "HISTORY", tmp_path / "missing-original.tar.gz")
    with pytest.raises(RuntimeError, match="archive"):
        history.verify_retention(ROOT)


def test_rollback_to_original_serving_bytes_is_not_an_approved_migration(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    (root / "backend/app/service.py").write_bytes(b"# original serving source\n")
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_resealed_approval_document_must_match_the_accepted_git_blob(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, contract, save = migration_repo
    path = root / "docs/p8-acceptance.json"
    path.write_bytes(
        b'{"status":"HUMAN_ACCEPTED_WITH_DOCUMENTED_LIMITATIONS","human_final_acceptance":true,"edited":true}'
    )
    contract["approval_evidence"][1]["sha256"] = digest(path.read_bytes())
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_resealed_original_migration_manifest_must_match_approved_git(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, contract, save = migration_repo
    path = root / "docs/p7-migration.json"
    path.write_bytes(path.read_bytes() + b" ")
    contract["phase7_migration_manifest"]["sha256"] = digest(path.read_bytes())
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_unchanged_immutable_protected_file_cannot_be_authorized_by_extra_record(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, historical, contract, save = migration_repo
    contract["historical_migrations"].append(
        {
            "original_path": "data/frozen.json",
            "original_sha256": historical["protected282"]["data/frozen.json"],
            "approved_commit": contract["phase7_approved_commit"],
            "target_kind": "archive",
            "target_path": "data/frozen.json",
            "migrated_sha256": historical["protected282"]["data/frozen.json"],
        }
    )
    (root / "data/frozen.json").unlink()
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_checkout_without_phase8_ancestry_is_not_approved(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, contract, _ = migration_repo
    binary = shutil.which("git") or "/missing/git"
    subprocess.check_call(  # noqa: S603 - new branch only in disposable Git fixture
        [binary, "-C", str(root), "branch", "before-approval", contract["phase7_approved_commit"]]
    )
    subprocess.check_call(  # noqa: S603 - keep fixture bytes unchanged to isolate ancestry check
        [binary, "-C", str(root), "symbolic-ref", "HEAD", "refs/heads/before-approval"]
    )
    with pytest.raises(RuntimeError, match="approval Git"):
        verify_retention(root)


@pytest.mark.parametrize("change", ["boolean_schema", "extra_field"])
def test_strict_contract_schema_rejects_resealed_unknown_fields(migration_repo, change):
    from evaluation.ragas.history import verify_retention

    root, _, contract, save = migration_repo
    if change == "boolean_schema":
        contract["schema"] = True
    else:
        contract["ignore"] = ["backend/app/service.py"]
    save()
    with pytest.raises(RuntimeError):
        verify_retention(root)


@pytest.mark.parametrize(
    "name",
    [
        "service.cpython-312-darwin.so",
        "service.pyd",
        "service.pyc",
        "settings.json",
        "__pycache__/service.so",
    ],
)
def test_untracked_native_bytecode_or_resource_cannot_shadow_approved_source(migration_repo, name):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    extra = root / "backend/app" / name
    extra.parent.mkdir(parents=True, exist_ok=True)
    extra.write_bytes(b"unapproved executable or resource")
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_generated_bytecode_must_match_approved_source_and_cache_header(migration_repo):
    import importlib.util
    import py_compile

    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    source = root / "backend/app/service.py"
    py_compile.compile(str(source), doraise=True)
    cache = Path(importlib.util.cache_from_source(str(source)))
    assert verify_retention(root)["status"] == "PASS"
    original = cache.read_bytes()
    cache.write_bytes(original[:-1] + bytes([original[-1] ^ 1]))
    with pytest.raises(RuntimeError):
        verify_retention(root)
    cache.write_bytes(original[:8] + b"\0" * 8 + original[16:])
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_untracked_symlink_directory_is_not_a_serving_inventory_exception(migration_repo):
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    elsewhere = root / "elsewhere"
    elsewhere.mkdir()
    (root / "backend/app/shadow").symlink_to(elsewhere, target_is_directory=True)
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_pytest_cache_is_reproduced_from_source_not_ignored(migration_repo):
    import ast
    import importlib.util
    import marshal

    from _pytest.assertion.rewrite import PYC_TAIL, rewrite_asserts
    from evaluation.ragas.history import verify_retention

    root, _, _, _ = migration_repo
    source = root / "backend/app/service.py"
    data = source.read_bytes()
    tree = ast.parse(data, filename=str(source))
    rewrite_asserts(tree, data, str(source), config=None)
    code = compile(tree, str(source), "exec", dont_inherit=True)
    del tree
    cache = source.parent / "__pycache__" / (source.stem + PYC_TAIL)
    cache.parent.mkdir()
    cache.write_bytes(
        importlib.util.MAGIC_NUMBER
        + b"\x03\x00\x00\x00"
        + importlib.util.source_hash(data)
        + marshal.dumps(code)
    )
    assert verify_retention(root)["status"] == "PASS"
    cache.write_bytes(cache.read_bytes()[:-1] + b"\xff")
    with pytest.raises(RuntimeError):
        verify_retention(root)


def test_missing_git_objects_cannot_trigger_lazy_fetch_or_credential_prompt(tmp_path, monkeypatch):
    from evaluation.ragas import migrations

    monkeypatch.setenv("GIT_NO_LAZY_FETCH", "0")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "1")
    seen = []

    def missing_object(command, **kwargs):
        environment = kwargs.get("env", {})
        seen.append(
            {
                "no_lazy_fetch_flag": "--no-lazy-fetch" in command,
                "GIT_NO_LAZY_FETCH": environment.get("GIT_NO_LAZY_FETCH"),
                "GIT_TERMINAL_PROMPT": environment.get("GIT_TERMINAL_PROMPT"),
            }
        )
        return subprocess.CompletedProcess(command, 1, stdout=b"", stderr=b"missing local object")

    monkeypatch.setattr(migrations.subprocess, "run", missing_object)
    with pytest.raises(RuntimeError):
        migrations._git(tmp_path, "cat-file", "blob", "absent:source.py")
    assert seen[0]["no_lazy_fetch_flag"] is True
    assert seen[0].get("GIT_NO_LAZY_FETCH") == "1"
    assert seen[0].get("GIT_TERMINAL_PROMPT") == "0"
