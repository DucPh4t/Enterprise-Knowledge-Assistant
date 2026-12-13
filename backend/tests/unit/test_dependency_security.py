"""Dependency replacement is real removal, never a vulnerability scanner ignore."""

from __future__ import annotations

import importlib.metadata
import json
import subprocess
import sys

import pytest


def require_safe_codec():
    with pytest.raises(importlib.metadata.PackageNotFoundError):
        importlib.metadata.version("orjson")
    import meteorjson
    import orjson

    assert orjson is meteorjson
    assert orjson.dumps is meteorjson.dumps
    assert orjson.loads is meteorjson.loads
    return orjson


def test_unsafe_distribution_is_absent_and_native_codec_is_patched_fork():
    codec = require_safe_codec()
    assert importlib.metadata.version("pymilvus") == "2.6.18"
    assert importlib.metadata.version("meteorjson") == "3.13.0"
    assert importlib.metadata.version("meteorjson-orjson") == "0.1.0"
    assert codec.__name__ == "meteorjson"


@pytest.mark.parametrize("order", ["orjson_first", "pymilvus_first", "meteorjson_first"])
def test_fresh_python_startup_resolves_safe_codec_before_any_sdk_import(order):
    require_safe_codec()
    imports = {
        "orjson_first": "import orjson; import pymilvus; import meteorjson",
        "pymilvus_first": "import pymilvus; import orjson; import meteorjson",
        "meteorjson_first": "import meteorjson; import pymilvus; import orjson",
    }
    code = (
        imports[order]
        + """;
from pymilvus.client import prepare,entity_helper,abstract,search_result
assert orjson is meteorjson
assert prepare.orjson is meteorjson and entity_helper.orjson is meteorjson
assert abstract.orjson is meteorjson and search_result.orjson is meteorjson
assert orjson.loads(orjson.dumps({'vi':'đúng','n':1}))=={'vi':'đúng','n':1}
"""
    )
    result = subprocess.run(  # noqa: S603 - fixed Python executable and test-only scripts
        [sys.executable, "-c", code], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr


def test_safe_codec_rejects_released_memoryview_and_preserves_collision_keys():
    codec = require_safe_codec()
    view = memoryview(b'{"x":1}')
    view.release()
    with pytest.raises((codec.JSONDecodeError, ValueError)):
        codec.loads(view)
    # Public upstream regression example; only reached after safe-fork identity check.
    raw = b'{"admin":false,"group:tkim2bobgfja6gmln7n":true}'
    expected = json.loads(raw)
    assert codec.loads(raw) == expected
    assert codec.loads(b'{"admin":false}') == {"admin": False}
    assert codec.loads(raw) == expected


def test_schema_index_and_user_scalar_json_roundtrip_preserves_semantics():
    codec = require_safe_codec()
    from pymilvus.client import entity_helper

    cases = [
        {"tokenizer": "standard", "filter": ["lowercase", "asciifolding"]},
        {"index_type": "FLAT", "metric_type": "COSINE", "params": {}},
        {"schema": "field", "max_length": 16384},
        {
            "vi": 'Tiếng Việt: đ / "quotes" \\ slash',
            "nested": [[1, 2], [3, 4]],
            "float": 0.125,
            "bool": True,
            "nil": None,
        },
    ]
    for case in cases:
        raw = entity_helper.convert_to_json(case)
        assert isinstance(raw, bytes)
        assert codec.loads(raw) == case == json.loads(raw)
    with pytest.raises((codec.JSONDecodeError, ValueError)):
        codec.loads(b"{invalid")


def test_secret_review_rejects_new_or_changed_findings(tmp_path):
    import importlib.util
    from pathlib import Path

    root = Path(__file__).resolve().parents[3]
    spec = importlib.util.spec_from_file_location(
        "secret_review", root / "scripts/phase8/review_secret_scan.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    (tmp_path / "probe.txt").write_text("new secret-like fixture")
    findings = [{"RuleID": "generic-api-key", "File": "probe.txt", "StartLine": 1}]
    result = mod.reconcile(tmp_path, findings, {"entries": []})
    assert result["status"] == "FAIL" and len(result["unresolved_findings"]) == 1
    assert result["scanner_findings_suppressed"] == 0


def test_advisory_audit_covers_every_deployed_dependency_group():
    import re
    from pathlib import Path

    root = Path(__file__).resolve().parents[3]
    docker = (root / "backend/Dockerfile").read_text()
    workflow = (root / ".github/workflows/security-scans.yml").read_text()
    deployed = set(re.findall(r"--group\s+(\w+)", docker))
    audited = set(re.findall(r"--group\s+(\w+)", workflow))
    assert deployed <= audited


def test_deployed_pillow_uses_official_fixed_release_and_basic_codec_is_compatible():
    import io

    from PIL import Image

    assert importlib.metadata.version("pillow") == "13.0.0"
    image = Image.new("RGB", (3, 2), (1, 2, 3))
    output = io.BytesIO()
    image.save(output, format="PNG")
    output.seek(0)
    with Image.open(output) as decoded:
        assert decoded.size == (3, 2) and decoded.getpixel((0, 0)) == (1, 2, 3)


@pytest.mark.parametrize("size", [63, 64, 127, 128, 511, 512, 1023])
def test_patched_serializer_handles_boundary_arrays_and_float64_without_corruption(size):
    codec = require_safe_codec()
    import numpy as np

    mixed = ["x" * size, -(2**62), 1.7976931348623157e308, 0.0]
    assert codec.loads(codec.dumps(mixed)) == mixed
    nested = [1]
    for _ in range(30):
        nested = [nested]
    assert codec.loads(codec.dumps(nested)) == nested
    floats = np.array(
        [1.7976931348623157e308, -1.7976931348623157e308, 1.2345678901234567] * size,
        dtype=np.float64,
    )
    assert codec.loads(codec.dumps(floats, option=codec.OPT_SERIALIZE_NUMPY)) == floats.tolist()
