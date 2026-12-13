"""Quiesced PG/private-binary backup and disposable-only restore. No credentials in argv."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tarfile
from datetime import UTC, datetime
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_SQL = """SELECT json_build_object(
 'documents',(SELECT coalesce(json_agg(row_to_json(t) ORDER BY id),'[]')
 FROM (SELECT id,active_version_id,status FROM documents) t),
 'versions',(SELECT coalesce(json_agg(row_to_json(t) ORDER BY id),'[]')
 FROM (SELECT id,document_id,version_number,sha256,active_index_generation_id,status
       FROM document_versions) t),
 'chunks',(SELECT coalesce(json_agg(row_to_json(t) ORDER BY id),'[]')
 FROM (SELECT id,version_id,text_hash FROM chunks) t),
 'acl',(SELECT coalesce(json_agg(row_to_json(t) ORDER BY document_id,group_id),'[]')
 FROM (SELECT document_id,group_id FROM document_acl) t),
 'users',(SELECT coalesce(json_agg(row_to_json(t) ORDER BY id),'[]')
 FROM (SELECT id,role,is_active,auth_version FROM users) t)
);"""


def validate_target(project: str, *, existing_volumes: list[str]) -> None:
    if not re.fullmatch(r"eka-restore-[a-z0-9][a-z0-9-]{0,40}", project) or existing_volumes:
        raise ValueError("Restore requires an empty disposable eka-restore-* namespace")


def validate_backup(directory: Path) -> dict:
    manifest = json.loads((directory / "manifest.json").read_text())
    if manifest.get("schema_version") != 1 or set(manifest.get("files", {})) != {
        "postgres.dump",
        "documents.tar",
        "snapshot.json",
    }:
        raise ValueError("Incomplete backup inventory")
    for name, expected in manifest["files"].items():
        path = directory / name
        if (
            path.is_symlink()
            or not path.is_file()
            or hashlib.sha256(path.read_bytes()).hexdigest() != expected
        ):
            raise ValueError("Backup integrity failed")
    with tarfile.open(directory / "documents.tar") as archive:
        for member in archive:
            path = PurePosixPath(member.name)
            if (
                path.is_absolute()
                or ".." in path.parts
                or not path.parts
                or path.parts[0] != "documents"
                or not (member.isfile() or member.isdir())
            ):
                raise ValueError("Unsafe private storage archive")
    return manifest


class Stack:
    def __init__(
        self,
        project: str,
        env_file: Path,
        *,
        test_profile: bool = False,
        restore: bool = False,
    ):
        if not re.fullmatch(r"eka-[a-z0-9][a-z0-9-]{0,50}", project):
            raise ValueError("Invalid EKA project")
        binary = shutil.which("docker")
        if not binary:
            raise ValueError("Docker is required")
        self.prefix = [
            binary,
            "compose",
            "--project-name",
            project,
            "--env-file",
            str(env_file.resolve()),
            "-f",
            str(ROOT / "infra/compose/deploy.compose.yaml"),
        ]
        if test_profile:
            self.prefix += ["-f", str(ROOT / "infra/compose/deploy.test.compose.yaml")]
        self.env = dict(os.environ)
        if restore:
            octet = int(hashlib.sha256(project.encode()).hexdigest()[:2], 16) % 200 + 20
            self.env.update(
                EKA_DEPLOY_SUBNET=f"172.28.{octet}.0/24",
                EKA_PROXY_IP=f"172.28.{octet}.254",
            )
        self.project = project

    def run(self, args: list[str], *, data: bytes | None = None, timeout: int = 300) -> bytes:
        result = subprocess.run(  # noqa: S603 - fixed argv, validated project, no shell
            self.prefix + args,
            cwd=ROOT,
            env=self.env,
            input=data,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
        if result.returncode:
            diagnostic = ROOT / ".local/phase8/last-operation-error.log"
            diagnostic.parent.mkdir(parents=True, exist_ok=True)
            diagnostic.write_bytes(result.stderr)
            diagnostic.chmod(0o600)
            raise RuntimeError("Docker operation failed; inspect private service diagnostics")
        return result.stdout

    def snapshot(self) -> bytes:
        return self.run(
            [
                "exec",
                "-T",
                "postgres",
                "psql",
                "-U",
                "eka",
                "-d",
                "eka",
                "-Atc",
                SNAPSHOT_SQL,
            ]
        ).strip()


def backup_stack(
    *, project: str, destination: Path, env_file: Path, test_profile: bool = False
) -> Path:
    if destination.exists():
        raise ValueError("Backup destination already exists; never overwrite")
    stack = Stack(project, env_file, test_profile=test_profile)
    running = stack.run(["ps", "--status", "running", "--services"]).decode().splitlines()
    writers = [name for name in ("api", "worker", "reconciler") if name in running]
    destination.mkdir(parents=True, mode=0o700)
    try:
        if writers:
            stack.run(["stop", *writers])
        values = {
            "postgres.dump": stack.run(
                [
                    "exec",
                    "-T",
                    "postgres",
                    "pg_dump",
                    "-U",
                    "eka",
                    "-d",
                    "eka",
                    "--format=custom",
                ]
            ),
            "snapshot.json": stack.snapshot(),
            "documents.tar": stack.run(
                [
                    "run",
                    "--rm",
                    "--no-deps",
                    "-T",
                    "--entrypoint",
                    "python",
                    "api",
                    "-c",
                    (
                        "import sys,tarfile; "
                        "a=tarfile.open(fileobj=sys.stdout.buffer,mode='w|'); "
                        "a.add('/data/documents',arcname='documents'); a.close()"
                    ),
                ]
            ),
        }
        for name, raw in values.items():
            path = destination / name
            path.write_bytes(raw)
            path.chmod(0o600)
        manifest = {
            "schema_version": 1,
            "project": project,
            "created_at": datetime.now(UTC).isoformat(),
            "quiesced_writers": writers,
            "files": {name: hashlib.sha256(raw).hexdigest() for name, raw in values.items()},
        }
        (destination / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        (destination / "manifest.json").chmod(0o600)
        validate_backup(destination)
        return destination / "manifest.json"
    finally:
        if writers:
            stack.run(["start", *writers])


def restore_stack(
    *, backup: Path, target_project: str, env_file: Path, test_profile: bool = False
) -> dict:
    validate_backup(backup)  # Always before any Docker mutation.
    stack = Stack(target_project, env_file, test_profile=test_profile, restore=True)
    docker = shutil.which("docker")
    result = subprocess.run(  # noqa: S603 - fixed argv, validated project, no shell
        [
            docker,
            "volume",
            "ls",
            "--filter",
            f"label=com.docker.compose.project={target_project}",
            "-q",
        ],
        capture_output=True,
        check=True,
        timeout=30,
    )
    validate_target(target_project, existing_volumes=result.stdout.decode().splitlines())
    stack.run(
        [
            "up",
            "-d",
            "--wait",
            "--wait-timeout",
            "180",
            "postgres",
            "redis",
            "milvus",
            "model-service",
        ]
    )
    stack.run(
        [
            "exec",
            "-T",
            "postgres",
            "pg_restore",
            "--exit-on-error",
            "--no-owner",
            "-U",
            "eka",
            "-d",
            "eka",
        ],
        data=(backup / "postgres.dump").read_bytes(),
    )
    if json.loads(stack.snapshot()) != json.loads((backup / "snapshot.json").read_text()):
        raise RuntimeError("Restored PG identity/hash/ACL snapshot differs")
    code = (
        "import sys,tarfile; "
        "a=tarfile.open(fileobj=sys.stdin.buffer,mode='r|'); "
        "a.extractall('/data',filter='data')"
    )
    stack.run(
        ["run", "--rm", "--no-deps", "-T", "--entrypoint", "python", "api", "-c", code],
        data=(backup / "documents.tar").read_bytes(),
    )
    # Exact restored bytes, independent of tar header/order differences.
    verify = (
        "import hashlib,json,pathlib; p=pathlib.Path('/data/documents'); "
        "print(json.dumps({str(x.relative_to(p)):hashlib.sha256(x.read_bytes())"
        ".hexdigest() for x in p.rglob('*') if x.is_file()},sort_keys=True))"
    )
    restored = json.loads(
        stack.run(
            [
                "run",
                "--rm",
                "--no-deps",
                "-T",
                "--entrypoint",
                "python",
                "api",
                "-c",
                verify,
            ]
        )
    )
    with tarfile.open(backup / "documents.tar") as archive:
        expected = {
            str(PurePosixPath(m.name).relative_to("documents")): hashlib.sha256(
                archive.extractfile(m).read()
            ).hexdigest()
            for m in archive
            if m.isfile()
        }
    if restored != expected:
        raise RuntimeError("Private binary restore differs")
    # Rebuild vectors into an explicit replacement collection; keep original data untouched.
    stack.run(
        [
            "run",
            "--rm",
            "--no-deps",
            "-T",
            "api",
            "python",
            "-m",
            "app.cli.rebuild",
            "--collection",
            "eka_restored_chunks",
        ]
    )
    return {
        "status": "PASS",
        "target_project": target_project,
        "pg_snapshot_match": True,
        "binary_hashes_match": True,
        "binary_count": len(restored),
        "replacement_collection": "eka_restored_chunks",
        "writers_started": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["backup", "restore"])
    parser.add_argument("--project", required=True)
    parser.add_argument("--env-file", type=Path, required=True)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--test-profile", action="store_true")
    args = parser.parse_args()
    try:
        if args.operation == "backup":
            result = {
                "status": "PASS",
                "manifest": str(
                    backup_stack(
                        project=args.project,
                        destination=args.directory,
                        env_file=args.env_file,
                        test_profile=args.test_profile,
                    )
                ),
            }
        else:
            result = restore_stack(
                backup=args.directory,
                target_project=args.project,
                env_file=args.env_file,
                test_profile=args.test_profile,
            )
        print(json.dumps(result))
        return 0
    except (
        ValueError,
        RuntimeError,
        OSError,
        subprocess.SubprocessError,
        tarfile.TarError,
    ):
        print(
            json.dumps(
                {
                    "status": "FAIL",
                    "reason": "Backup/restore failed; no sensitive exception content emitted",
                }
            )
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
