#!/usr/bin/env python3
"""Audit frozen Phase 1 synthetic corpus, fact registry, and human review log (§5.1, A01-1..17)."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES_DIR = REPO_ROOT / "data" / "synthetic" / "sources"
CANARIES_DIR = REPO_ROOT / "data" / "fixtures" / "canaries"
CORPUS_LOCK_PATH = REPO_ROOT / "data" / "synthetic" / "corpus.lock.json"
FACT_REGISTRY_PATH = REPO_ROOT / "data" / "synthetic" / "fact_registry.jsonl"
REVIEW_LOG_PATH = REPO_ROOT / "data" / "benchmark" / "review_log.jsonl"

_FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)
_TABLE_SEP_RE = re.compile(r"^\|\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?$", re.MULTILINE)
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_ALLOWED_EMAIL_DOMAINS = ("eka-internal.example", "example.com", "example.org", "ekatech.example")


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    raw = unicodedata.normalize("NFC", path.read_text(encoding="utf-8"))
    match = _FRONTMATTER_RE.match(raw)
    if not match:
        raise ValueError(f"Missing YAML frontmatter in {path}")
    meta = yaml.safe_load(match.group(1))
    if not isinstance(meta, dict):
        raise ValueError(f"Frontmatter must be a mapping in {path}")
    return meta, match.group(2).strip()


def _word_count(text: str) -> int:
    lines = [
        line
        for line in unicodedata.normalize("NFC", text).splitlines()
        if line.strip() and not _TABLE_SEP_RE.match(line.strip())
    ]
    return len(" ".join(lines).split())


def audit() -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    source_files = sorted(SOURCES_DIR.rglob("*.md"))
    if not source_files:
        errors.append(f"No source markdown files found under {SOURCES_DIR}")

    docs_by_fixture: dict[str, list[dict[str, Any]]] = {}
    all_records: list[dict[str, Any]] = []
    seen_hashes: dict[str, str] = {}

    for path in source_files:
        rel = path.relative_to(REPO_ROOT).as_posix()
        meta, body = _parse_frontmatter(path)
        fid = str(meta["fixture_id"])
        ver = int(meta["version"])
        wc = _word_count(body)
        has_table = bool(_TABLE_SEP_RE.search(body))

        if wc < 1000 or wc > 2500:
            errors.append(f"{rel}: word_count={wc} outside [1000, 2500]")

        # Check duplicate paragraphs within file (length >= 60 chars)
        paras = [
            " ".join(p.split())
            for p in re.split(r"\n\s*\n", body)
            if len(" ".join(p.split())) >= 60 and not p.strip().startswith("|")
        ]
        dup_paras = [p for p, c in Counter(paras).items() if c > 1]
        if dup_paras:
            errors.append(f"{rel}: {len(dup_paras)} duplicated paragraph(s)")

        # Check for non-synthetic email addresses (A01-7 PII guard)
        for email in _EMAIL_RE.findall(body):
            domain = email.split("@", 1)[1].lower()
            if not any(domain == d or domain.endswith(f".{d}") for d in _ALLOWED_EMAIL_DOMAINS):
                errors.append(f"{rel}: non-example email domain detected: {email}")

        body_hash = hashlib.sha256(body.encode()).hexdigest()
        if body_hash in seen_hashes:
            errors.append(f"{rel}: identical body content to {seen_hashes[body_hash]}")
        seen_hashes[body_hash] = rel

        rec = {
            "path": rel,
            "fixture_id": fid,
            "version": ver,
            "title": str(meta["title"]),
            "format": str(meta.get("target_format") or meta.get("format", "")).lower(),
            "language": str(meta["language"]).lower(),
            "allowed_groups": sorted(
                str(g) for g in (meta.get("group_slugs") or meta.get("allowed_groups") or [])
            ),
            "effective_from": str(meta["effective_from"]),
            "word_count": wc,
            "has_table": has_table,
            "content_sha256": _sha256_file(path),
            "body": body,
        }
        all_records.append(rec)
        docs_by_fixture.setdefault(fid, []).append(rec)

    # Validate ACL consistency across versions of the same fixture_id (A01-14)
    multi_version_docs: list[str] = []
    for fid, versions in sorted(docs_by_fixture.items()):
        acls = {tuple(v["allowed_groups"]) for v in versions}
        if len(acls) > 1:
            errors.append(f"{fid}: inconsistent allowed_groups across versions: {acls}")
        eff_dates = [v["effective_from"] for v in sorted(versions, key=lambda x: x["version"])]
        if eff_dates != sorted(set(eff_dates)):
            errors.append(f"{fid}: non-strictly-increasing effective_from: {eff_dates}")
        if len(versions) >= 2:
            multi_version_docs.append(fid)

    # Latest version per logical document for quota counting
    latest_docs = [max(vs, key=lambda x: x["version"]) for _, vs in sorted(docs_by_fixture.items())]

    lang_counts = Counter(d["language"] for d in latest_docs)
    fmt_counts = Counter(d["format"] for d in latest_docs)
    acl_counts = Counter(",".join(d["allowed_groups"]) for d in latest_docs)
    table_doc_count = sum(1 for d in latest_docs if d["has_table"])

    # Check quotas (§5.1)
    if len(latest_docs) < 40:
        errors.append(f"Quota failed: logical standard docs={len(latest_docs)} < 40")
    if len(multi_version_docs) < 8:
        errors.append(f"Quota failed: multi-version docs={len(multi_version_docs)} < 8")
    if lang_counts["vi"] < 12:
        errors.append(f"Quota failed: VI-only logical docs={lang_counts['vi']} < 12")
    if lang_counts["en"] < 12:
        errors.append(f"Quota failed: EN-only logical docs={lang_counts['en']} < 12")
    if table_doc_count < 10:
        errors.append(f"Quota failed: table docs={table_doc_count} < 10")

    # Canaries check
    canary_files = sorted(CANARIES_DIR.glob("CAN-*.md"))
    if len(canary_files) < 5:
        errors.append(f"Quota failed: canary fixtures={len(canary_files)} < 5")

    # Fact registry check (A01-15)
    fact_count = 0
    dev_families: set[str] = set()
    test_families: set[str] = set()
    doc_lookup = {(r["fixture_id"], r["version"]): r["body"] for r in all_records}

    if FACT_REGISTRY_PATH.exists():
        for line_no, raw_line in enumerate(
            FACT_REGISTRY_PATH.read_text(encoding="utf-8").splitlines(), start=1
        ):
            line = raw_line.strip()
            if not line:
                continue
            fact_count += 1
            fact = json.loads(line)
            split = fact.get("split_assignment") or fact.get("split")
            family = fact.get("fact_family")
            if split == "dev":
                dev_families.add(str(family))
            elif split == "test":
                test_families.add(str(family))
            else:
                errors.append(f"fact_registry.jsonl:{line_no}: invalid split={split!r}")

            key = (str(fact["fixture_id"]), int(fact["version"]))
            target_body = doc_lookup.get(key)
            if target_body is None:
                errors.append(f"fact_registry.jsonl:{line_no}: unknown target {key}")
            else:
                ev = unicodedata.normalize("NFC", str(fact["evidence_text"]))
                if ev not in target_body:
                    errors.append(
                        f"fact_registry.jsonl:{line_no}: evidence_text not found verbatim in {key}"
                    )

        overlap_families = dev_families & test_families
        if overlap_families:
            errors.append(f"Disjoint split violation (A01-15): overlap={sorted(overlap_families)}")
    else:
        warnings.append("fact_registry.jsonl not yet generated (run make generate-corpus first)")

    # Human review log check (A01-17)
    reviewed_ok: set[str] = set()
    review_entries = 0
    if REVIEW_LOG_PATH.exists():
        for raw_line in REVIEW_LOG_PATH.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line:
                continue
            review_entries += 1
            entry = json.loads(line)
            if (
                entry.get("item_type") == "corpus_doc"
                and entry.get("decision") == "accept"
                and entry.get("reviewer")
                and entry.get("reviewed_at")
            ):
                key_id = f"{entry.get('item_id')}:{entry.get('content_sha256')}"
                reviewed_ok.add(key_id)

    expected_review_keys = {
        f"{r['fixture_id']}_v{r['version']}:{r['content_sha256']}" for r in all_records
    }
    unreviewed_count = len(expected_review_keys - reviewed_ok)

    wcs = sorted(r["word_count"] for r in all_records)
    summary = {
        "logical_standard_docs": len(latest_docs),
        "total_version_files": len(all_records),
        "multi_version_docs": len(multi_version_docs),
        "table_docs": table_doc_count,
        "canary_docs": len(canary_files),
        "languages_logical": dict(lang_counts),
        "formats_logical": dict(fmt_counts),
        "acls_logical": dict(acl_counts),
        "word_count_min": wcs[0] if wcs else 0,
        "word_count_median": wcs[len(wcs) // 2] if wcs else 0,
        "word_count_max": wcs[-1] if wcs else 0,
        "total_words": sum(wcs),
        "fact_registry_count": fact_count,
        "dev_fact_families": len(dev_families),
        "test_fact_families": len(test_families),
        "review_log_entries": review_entries,
        "unreviewed_source_files": unreviewed_count,
        "a01_17_status": "PASS" if unreviewed_count == 0 and all_records else "BLOCKED",
        "corpus_lock_exists": CORPUS_LOCK_PATH.exists(),
        "errors": errors,
        "warnings": warnings,
    }
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit EKA Phase 1 synthetic corpus.")
    parser.add_argument("--strict-review", action="store_true", help="Fail if A01-17 is BLOCKED.")
    args = parser.parse_args()

    result = audit()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result["errors"]:
        return 1
    if args.strict_review and result["a01_17_status"] != "PASS":
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
