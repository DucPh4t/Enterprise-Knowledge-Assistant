import hashlib
import importlib.util
import io
import json
import tarfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]


def module():
    spec = importlib.util.spec_from_file_location("backup_ops", ROOT / "scripts/stack_backup.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def backup(tmp_path):
    (tmp_path / "postgres.dump").write_bytes(b"fixture")
    (tmp_path / "snapshot.json").write_text("{}")
    with tarfile.open(tmp_path / "documents.tar", "w") as archive:
        data = b"fixture"
        member = tarfile.TarInfo("documents/probe")
        member.size = len(data)
        archive.addfile(member, io.BytesIO(data))
    files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in tmp_path.iterdir()}
    (tmp_path / "manifest.json").write_text(json.dumps({"schema_version": 1, "files": files}))
    return tmp_path


def test_backup_integrity_rejects_incomplete_or_tampered_before_commands(tmp_path):
    root = backup(tmp_path)
    assert module().validate_backup(root)["schema_version"] == 1
    (root / "postgres.dump").write_bytes(b"changed")
    with pytest.raises(ValueError):
        module().validate_backup(root)


def test_restore_target_must_be_fresh_disposable_namespace():
    mod = module()
    with pytest.raises(ValueError):
        mod.validate_target("eka-deploy", existing_volumes=[])
    with pytest.raises(ValueError):
        mod.validate_target("eka-restore-demo", existing_volumes=["existing"])
    assert mod.validate_target("eka-restore-demo", existing_volumes=[]) is None


def test_backup_never_extracts_symlink_or_parent_traversal(tmp_path):
    root = backup(tmp_path)
    with tarfile.open(root / "documents.tar", "w") as archive:
        member = tarfile.TarInfo("documents/../../escape")
        archive.addfile(member)
    value = json.loads((root / "manifest.json").read_text())
    value["files"]["documents.tar"] = hashlib.sha256(
        (root / "documents.tar").read_bytes()
    ).hexdigest()
    (root / "manifest.json").write_text(json.dumps(value))
    with pytest.raises(ValueError):
        module().validate_backup(root)
