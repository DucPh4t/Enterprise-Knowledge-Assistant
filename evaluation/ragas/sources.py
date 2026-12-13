"""Pinned tracked official captures; independent of external historical archives."""

from __future__ import annotations

import gzip
import hashlib
import json

from .contracts import OFFICIAL, GlobalStopError, sha

MANIFEST = OFFICIAL + "/evidence-manifest.json"
MANIFEST_SHA = "3228d4712f56d9f35392dfe0ba69c4e73ef48012c79c073ae95094e72d552c76"


def raw_bytes(path):
    data = path.read_bytes()
    return gzip.decompress(data) if path.suffix == ".gz" else data


def read_json(path):
    return json.loads(raw_bytes(path))


def source(root, name):
    path = (root / OFFICIAL / "sources" / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise GlobalStopError("Official source path escapes checkout")
    return path


def verify_official_files(root):
    path = root / MANIFEST
    if not path.is_file() or sha(path) != MANIFEST_SHA:
        raise GlobalStopError("Pinned official evidence manifest changed")
    manifest = json.loads(path.read_text())
    for rel, row in manifest["files"].items():
        path = (root / rel).resolve()
        if (
            not path.is_relative_to(root.resolve())
            or not path.is_file()
            or sha(path) != row["sha256"]
        ):
            raise GlobalStopError("Official source integrity mismatch: " + rel)
        if hashlib.sha256(raw_bytes(path)).hexdigest() != row["uncompressed_sha256"]:
            raise GlobalStopError("Official uncompressed source differs: " + rel)
    return manifest
