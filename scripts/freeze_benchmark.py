#!/usr/bin/env python3
"""Validate, map gold evidence, sample 60-query subset, and freeze Phase 2 benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
BENCH_DIR = REPO_ROOT / "data" / "benchmark"
CORPUS_LOCK_PATH = REPO_ROOT / "data" / "synthetic" / "corpus.lock.json"
MANIFEST_PATH = REPO_ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"
FACT_REGISTRY_PATH = REPO_ROOT / "data" / "synthetic" / "fact_registry.jsonl"
PRINCIPALS_PATH = BENCH_DIR / "principals.json"
EQUIV_EVIDENCE_PATH = BENCH_DIR / "equivalent_evidence.jsonl"
REVIEW_LOG_PATH = BENCH_DIR / "review_log.jsonl"
BENCHMARK_LOCK_PATH = BENCH_DIR / "benchmark.lock.json"

_CLOSED_CATEGORIES = frozenset(
    {
        "exact_code",
        "semantic",
        "multi_evidence",
        "table_numeric",
        "unanswerable",
        "version_sensitive",
        "ambiguous",
    }
)
_GROUP_TO_POLICY = {
    "ordinary_answerable": ("answer", True),
    "ordinary_unanswerable": ("abstain", False),
    "version_resolvable": ("answer_current_version", True),
    "ambiguous_unresolved": ("abstain_ambiguous", False),
}
_VI_DIACRITIC_RE = re.compile(
    r"[ăâêôơưđĂÂÊÔƠƯĐàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]"
)


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n"
    path.write_text(unicodedata.normalize("NFC", content), encoding="utf-8")


def _norm_ws(text: str) -> str:
    return " ".join(unicodedata.normalize("NFC", text).split())


def _merge_test_parts_if_present() -> Path:
    test_path = BENCH_DIR / "test" / "questions.jsonl"
    parts = [
        BENCH_DIR / "test" / "part_answerable_a.jsonl",
        BENCH_DIR / "test" / "part_answerable_b.jsonl",
        BENCH_DIR / "test" / "part_policy.jsonl",
    ]
    if all(p.is_file() for p in parts):
        merged: list[dict[str, Any]] = []
        for p in parts:
            merged.extend(_load_jsonl(p))
        merged.sort(key=lambda r: str(r["id"]))
        _write_jsonl(test_path, merged)
    return test_path


def _load_chunk_index(chunks_path: Path) -> dict[str, list[dict[str, Any]]]:
    """Index chunks by version_id string."""
    by_ver: dict[str, list[dict[str, Any]]] = {}
    for row in _load_jsonl(chunks_path):
        by_ver.setdefault(str(row["version_id"]), []).append(row)
    return by_ver


def _strip_heading_prefix(text: str, heading: str | None) -> str:
    if not heading:
        return text
    h_norm = _norm_ws(heading)
    if h_norm and text.startswith(h_norm):
        return text[len(h_norm) :].strip()
    return text


def _map_evidence_to_sufficient_sets(
    evidence: dict[str, Any],
    manifest_by_fv: dict[tuple[str, int], dict[str, Any]],
    chunks_by_ver: dict[str, list[dict[str, Any]]],
) -> list[list[str]]:
    """Map an evidence item to single-chunk or minimal contiguous multi-chunk sufficient sets."""
    key = (str(evidence["fixture_id"]), int(evidence["version"]))
    meta = manifest_by_fv.get(key)
    if meta is None:
        return []
    ver_id = str(meta["version_id"])
    ev_norm = _norm_ws(str(evidence["evidence_text"]))
    ev_plain = re.sub(r"[`*]", "", ev_norm)
    if not ev_norm:
        return []

    ver_chunks = sorted(chunks_by_ver.get(ver_id, []), key=lambda c: int(c.get("ordinal", 0)))
    ev_table = _norm_ws(re.sub(r"[`*|]", " ", ev_norm))
    single_sets: list[list[str]] = []
    for ch in ver_chunks:
        ch_norm = _norm_ws(str(ch["text"]))
        ch_plain = re.sub(r"[`*]", "", ch_norm)
        ch_table = _norm_ws(re.sub(r"[`*|]", " ", ch_norm))
        if (
            ev_norm in ch_norm
            or (ev_plain and ev_plain in ch_plain)
            or (ev_table and ev_table in ch_table)
        ):
            single_sets.append([str(ch["chunk_id"])])
    if single_sets:
        return single_sets

    # Multi-chunk contiguous span matching (handles evidence crossing chunk/page boundaries)
    multi_sets: list[list[str]] = []
    for window_size in (2, 3):
        for idx in range(len(ver_chunks) - window_size + 1):
            window = ver_chunks[idx : idx + window_size]
            parts: list[str] = []
            for pos, ch in enumerate(window):
                ch_norm = _norm_ws(str(ch["text"]))
                if pos > 0:
                    sec = (ch.get("locator") or {}).get("section")
                    ch_norm = _strip_heading_prefix(ch_norm, sec)
                parts.append(ch_norm)
            joined_norm = " ".join(p for p in parts if p)
            joined_plain = re.sub(r"[`*]", "", joined_norm)
            joined_table = _norm_ws(re.sub(r"[`*|]", " ", joined_norm))
            if (
                ev_norm in joined_norm
                or (ev_plain and ev_plain in joined_plain)
                or (ev_table and ev_table in joined_table)
            ):
                multi_sets.append([str(ch["chunk_id"]) for ch in window])
        if multi_sets:
            return multi_sets
    return []


def _map_evidence_to_chunks(
    evidence: dict[str, Any],
    manifest_by_fv: dict[tuple[str, int], dict[str, Any]],
    chunks_by_ver: dict[str, list[dict[str, Any]]],
) -> list[str]:
    sets = _map_evidence_to_sufficient_sets(evidence, manifest_by_fv, chunks_by_ver)
    if not sets:
        return []
    seen: list[str] = []
    for s in sets:
        for cid in s:
            if cid not in seen:
                seen.append(cid)
    return seen


def _is_authorized(
    principal_name: str,
    principals: dict[str, Any],
    doc_groups: list[str],
) -> bool:
    p = principals[principal_name]
    if p["role"] == "admin":
        return True
    eff = set(p["group_slugs"]) | {"all"}
    return bool(eff.intersection(doc_groups))


def _sample_generation_subset(
    test_rows: list[dict[str, Any]],
    *,
    seed: int = 42,
) -> list[str]:
    """Deterministic constrained 60-query generation sample (40+12+4+4) from metadata (§12.1)."""
    targets = {
        "ordinary_answerable": 40,
        "ordinary_unanswerable": 12,
        "version_resolvable": 4,
        "ambiguous_unresolved": 4,
    }
    min_strata = {
        "cross_lingual_vi_to_en": 3,
        "cross_lingual_en_to_vi": 3,
        "vi_unaccented": 5,
        "near_miss_unanswerable": 6,
    }

    by_group: dict[str, list[dict[str, Any]]] = {g: [] for g in targets}
    for row in test_rows:
        by_group[str(row["evaluation_group"])].append(row)

    for attempt in range(5000):
        rng = random.Random(seed + attempt)  # noqa: S311
        chosen: list[dict[str, Any]] = []
        for group_name, count in targets.items():
            pool = list(by_group[group_name])
            rng.shuffle(pool)
            chosen.extend(pool[:count])

        strata_counts: Counter[str] = Counter()
        for row in chosen:
            for tag in row.get("strata", []):
                strata_counts[str(tag)] += 1

        if all(strata_counts[tag] >= minimum for tag, minimum in min_strata.items()):
            return sorted(str(r["id"]) for r in chosen)

    raise RuntimeError("Could not satisfy generation subset stratum constraints.")


def _load_equiv_index() -> dict[tuple[str, str], list[dict[str, Any]]]:
    if not EQUIV_EVIDENCE_PATH.is_file():
        return {}
    out: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in _load_jsonl(EQUIV_EVIDENCE_PATH):
        key = (str(row["question_id"]), str(row["evidence_id"]))
        out[key] = list(row.get("equivalent_supports") or [])
    return out


def _validate_and_map_split(
    *,
    rows: list[dict[str, Any]],
    split_name: str,
    principals: dict[str, Any],
    manifest_by_fv: dict[tuple[str, int], dict[str, Any]],
    chunks_by_ver: dict[str, list[dict[str, Any]]],
    equiv_index: dict[tuple[str, str], list[dict[str, Any]]],
) -> tuple[list[dict[str, Any]], list[str]]:
    errors: list[str] = []
    mappings: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for row in rows:
        qid = str(row["id"])
        if qid in seen_ids:
            errors.append(f"{split_name}: duplicate id {qid}")
        seen_ids.add(qid)

        if row.get("split") != split_name:
            errors.append(f"{qid}: split={row.get('split')} != {split_name}")
        cat = str(row.get("category"))
        if cat not in _CLOSED_CATEGORIES:
            errors.append(f"{qid}: invalid category={cat}")

        grp = str(row.get("evaluation_group"))
        if grp not in _GROUP_TO_POLICY:
            errors.append(f"{qid}: invalid evaluation_group={grp}")
        else:
            exp_pol, exp_ans = _GROUP_TO_POLICY[grp]
            if row.get("expected_policy") != exp_pol or bool(row.get("answerable")) != exp_ans:
                errors.append(
                    f"{qid}: mismatch group={grp} vs policy={row.get('expected_policy')}, "
                    f"answerable={row.get('answerable')}"
                )

        p_name = str(row.get("principal_fixture"))
        if p_name not in principals:
            errors.append(f"{qid}: unknown principal_fixture={p_name}")

        strata = [str(s) for s in row.get("strata", [])]
        if "vi_unaccented" in strata and _VI_DIACRITIC_RE.search(str(row.get("question", ""))):
            errors.append(f"{qid}: vi_unaccented question contains diacritics")

        if not row.get("policy_rationale"):
            errors.append(f"{qid}: missing policy_rationale")

        if row.get("answerable"):
            ev_list = list(row.get("gold_evidence") or [])
            if not ev_list:
                errors.append(f"{qid}: answerable row has empty gold_evidence")
            if cat == "multi_evidence" and len(ev_list) < 2:
                errors.append(f"{qid}: multi_evidence row has <2 gold_evidence items")

            ev_mappings: list[dict[str, Any]] = []
            doc_langs: set[str] = set()
            for ev in ev_list:
                fv = (str(ev["fixture_id"]), int(ev["version"]))
                meta = manifest_by_fv.get(fv)
                if meta is None:
                    errors.append(f"{qid}: unknown gold_evidence doc {fv}")
                    continue
                doc_langs.add(str(meta["language"]))
                if p_name in principals and not _is_authorized(
                    p_name, principals, list(meta["group_slugs"])
                ):
                    errors.append(f"{qid}: principal {p_name} not authorized for {fv}")
                sufficient_sets = _map_evidence_to_sufficient_sets(
                    ev, manifest_by_fv, chunks_by_ver
                )
                chunk_ids = [cid for s in sufficient_sets for cid in s]
                chunk_ids = list(dict.fromkeys(chunk_ids))
                if not chunk_ids:
                    errors.append(
                        f"{qid}: UNMAPPABLE gold_evidence {ev.get('evidence_id')} on {fv}"
                    )
                ev_id = str(ev["evidence_id"])
                alt_sources: list[dict[str, Any]] = []
                for eq in equiv_index.get((qid, ev_id), []):
                    eq_fv = (str(eq["fixture_id"]), int(eq["version"]))
                    eq_meta = manifest_by_fv.get(eq_fv)
                    if eq_meta is None:
                        errors.append(f"{qid}: unknown equiv doc {eq_fv} for {ev_id}")
                        continue
                    if p_name in principals and not _is_authorized(
                        p_name, principals, list(eq_meta["group_slugs"])
                    ):
                        errors.append(f"{qid}: principal {p_name} not authorized for equiv {eq_fv}")
                    eq_sets = _map_evidence_to_sufficient_sets(eq, manifest_by_fv, chunks_by_ver)
                    eq_cids = list(dict.fromkeys(cid for s in eq_sets for cid in s))
                    if not eq_cids:
                        errors.append(f"{qid}: UNMAPPABLE equiv {ev_id} on {eq_fv}")
                    else:
                        sufficient_sets.extend(eq_sets)
                        alt_sources.append(
                            {
                                "fixture_id": eq_fv[0],
                                "version": eq_fv[1],
                                "version_id": str(eq_meta["version_id"]),
                                "document_id": str(eq_meta["document_id"]),
                                "chunk_ids": eq_cids,
                            }
                        )

                unit_rec: dict[str, Any] = {
                    "evidence_id": ev_id,
                    "fixture_id": fv[0],
                    "version": fv[1],
                    "version_id": str(meta["version_id"]),
                    "document_id": str(meta["document_id"]),
                    "chunk_ids": chunk_ids,
                    "sufficient_chunk_sets": sufficient_sets,
                }
                if alt_sources:
                    unit_rec["alternative_sources"] = alt_sources
                ev_mappings.append(unit_rec)

            if "cross_lingual_vi_to_en" in strata and (
                row.get("language") != "vi" or doc_langs != {"en"}
            ):
                errors.append(f"{qid}: invalid cross_lingual_vi_to_en langs={doc_langs}")
            if "cross_lingual_en_to_vi" in strata and (
                row.get("language") != "en" or doc_langs != {"vi"}
            ):
                errors.append(f"{qid}: invalid cross_lingual_en_to_vi langs={doc_langs}")

            mappings.append(
                {
                    "question_id": qid,
                    "split": split_name,
                    "evaluation_group": grp,
                    "fact_family": str(row["fact_family"]),
                    "evidence_units": ev_mappings,
                    "all_relevant_chunk_ids": sorted(
                        {
                            cid
                            for item in ev_mappings
                            for s in item.get("sufficient_chunk_sets", [item["chunk_ids"]])
                            for cid in s
                        }
                    ),
                }
            )
        else:
            if row.get("gold_answer") is not None:
                errors.append(f"{qid}: abstain row must have gold_answer=null")
            if row.get("gold_evidence"):
                errors.append(f"{qid}: abstain row must have gold_evidence=[]")
            if "near_miss_unanswerable" in strata:
                nms = list(row.get("near_miss_sources") or [])
                if not nms:
                    errors.append(f"{qid}: near_miss_unanswerable missing near_miss_sources")
                for src in nms:
                    fv = (str(src["fixture_id"]), int(src["version"]))
                    meta = manifest_by_fv.get(fv)
                    if meta is None:
                        errors.append(f"{qid}: unknown near_miss_source {fv}")
                    elif p_name in principals and not _is_authorized(
                        p_name, principals, list(meta["group_slugs"])
                    ):
                        errors.append(f"{qid}: near_miss_source {fv} not accessible to {p_name}")

    return mappings, errors


def _validate_multiturn(
    *,
    convs: list[dict[str, Any]],
    split_name: str,
    expected_convs: int,
    principals: dict[str, Any],
    manifest_by_fv: dict[tuple[str, int], dict[str, Any]],
    chunks_by_ver: dict[str, list[dict[str, Any]]],
) -> tuple[dict[str, Any], list[str]]:
    errors: list[str] = []
    if len(convs) != expected_convs:
        errors.append(f"multi_turn/{split_name}: count={len(convs)} != {expected_convs}")

    patterns: Counter[str] = Counter()
    followup_cross = 0
    followup_unaccented = 0
    followup_abstain = 0
    followup_new_ev = 0
    total_turns = 0
    total_followups = 0

    for conv in convs:
        cid = str(conv["conversation_id"])
        p_name = str(conv["principal_fixture"])
        if p_name not in principals:
            errors.append(f"{cid}: unknown principal {p_name}")
        patterns[str(conv.get("pattern"))] += 1
        turns = list(conv.get("turns") or [])
        if len(turns) != 3:
            errors.append(f"{cid}: expected 3 turns, got {len(turns)}")
        for turn in turns:
            total_turns += 1
            is_fu = int(turn["turn_index"]) > 1
            strata = [str(s) for s in turn.get("strata", [])]
            if is_fu:
                total_followups += 1
                if any(s in {"cross_lingual_vi_to_en", "cross_lingual_en_to_vi"} for s in strata):
                    followup_cross += 1
                if "vi_unaccented" in strata:
                    followup_unaccented += 1
                    if _VI_DIACRITIC_RE.search(str(turn.get("question", ""))):
                        errors.append(f"{cid} t{turn['turn_index']}: unaccented has diacritics")
                if not turn.get("answerable"):
                    followup_abstain += 1
                if turn.get("requires_new_evidence"):
                    followup_new_ev += 1

            if turn.get("answerable"):
                for ev in turn.get("gold_evidence") or []:
                    fv = (str(ev["fixture_id"]), int(ev["version"]))
                    meta = manifest_by_fv.get(fv)
                    if meta is None:
                        errors.append(f"{cid} t{turn['turn_index']}: unknown doc {fv}")
                        continue
                    if p_name in principals and not _is_authorized(
                        p_name, principals, list(meta["group_slugs"])
                    ):
                        errors.append(f"{cid} t{turn['turn_index']}: unauthorized {fv}")
                    cids = _map_evidence_to_chunks(ev, manifest_by_fv, chunks_by_ver)
                    if not cids:
                        ev_id = ev.get("evidence_id")
                        errors.append(f"{cid} t{turn['turn_index']}: unmappable evidence {ev_id}")

    if split_name == "test":
        for pat in ("coreference_ellipsis", "multi_evidence_followup", "topic_shift_ambiguous"):
            if patterns[pat] != 5:
                errors.append(f"multi_turn/test: pattern {pat}={patterns[pat]} != 5")
        if followup_cross < 3:
            errors.append(f"multi_turn/test: cross-lingual follow-ups={followup_cross} < 3")
        if followup_unaccented < 3:
            errors.append(f"multi_turn/test: unaccented VI follow-ups={followup_unaccented} < 3")
        if followup_abstain < 5:
            errors.append(f"multi_turn/test: abstain follow-ups={followup_abstain} < 5")
        if followup_new_ev < 5:
            errors.append(f"multi_turn/test: new-evidence follow-ups={followup_new_ev} < 5")

    stats = {
        "conversations": len(convs),
        "total_turns": total_turns,
        "total_followups": total_followups,
        "patterns": dict(patterns),
        "followup_cross_lingual": followup_cross,
        "followup_vi_unaccented": followup_unaccented,
        "followup_abstain": followup_abstain,
        "followup_new_evidence": followup_new_ev,
    }
    return stats, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and freeze EKA Phase 2 benchmark.")
    parser.add_argument(
        "--chunks-path",
        default=str(REPO_ROOT / ".local" / "ingest_bge_full" / "chunks.jsonl"),
        help="Path to frozen chunks.jsonl used for evidence-to-chunk mapping.",
    )
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    chunks_path = Path(args.chunks_path).resolve()
    if not chunks_path.is_file():
        raise FileNotFoundError(f"Missing chunks file: {chunks_path}")

    test_path = _merge_test_parts_if_present()
    dev_path = BENCH_DIR / "dev" / "questions.jsonl"
    mt_dev_path = BENCH_DIR / "multi_turn" / "dev" / "conversations.jsonl"
    mt_test_path = BENCH_DIR / "multi_turn" / "test" / "conversations.jsonl"

    principals = json.loads(PRINCIPALS_PATH.read_text(encoding="utf-8"))
    manifest_rows = _load_jsonl(MANIFEST_PATH)
    manifest_by_fv = {(str(r["fixture_id"]), int(r["version"])): r for r in manifest_rows}
    chunks_by_ver = _load_chunk_index(chunks_path)

    dev_rows = _load_jsonl(dev_path)
    test_rows = _load_jsonl(test_path)
    mt_dev = _load_jsonl(mt_dev_path)
    mt_test = _load_jsonl(mt_test_path)

    errors: list[str] = []

    if len(dev_rows) != 50:
        errors.append(f"dev/questions.jsonl: expected 50 rows, got {len(dev_rows)}")
    if len(test_rows) != 150:
        errors.append(f"test/questions.jsonl: expected 150 rows, got {len(test_rows)}")

    # Check disjoint fact_families across dev, test, and fact_registry
    dev_fams = {str(r["fact_family"]) for r in dev_rows}
    test_fams = {str(r["fact_family"]) for r in test_rows}
    for c in mt_dev:
        dev_fams.update(str(f) for f in c.get("fact_families", []))
    for c in mt_test:
        test_fams.update(str(f) for f in c.get("fact_families", []))
    reg_rows = _load_jsonl(FACT_REGISTRY_PATH)
    reg_dev = {str(r["fact_family"]) for r in reg_rows if r.get("split_assignment") == "dev"}
    reg_test = {str(r["fact_family"]) for r in reg_rows if r.get("split_assignment") == "test"}

    overlap_dt = dev_fams & test_fams
    overlap_d_regt = dev_fams & reg_test
    overlap_t_regd = test_fams & reg_dev
    if overlap_dt:
        errors.append(f"fact_family overlap dev vs test: {sorted(overlap_dt)}")
    if overlap_d_regt:
        errors.append(f"dev uses test registry fact_families: {sorted(overlap_d_regt)}")
    if overlap_t_regd:
        errors.append(f"test uses dev registry fact_families: {sorted(overlap_t_regd)}")

    equiv_index = _load_equiv_index()

    # Validate & map evidence spans
    dev_map, dev_errs = _validate_and_map_split(
        rows=dev_rows,
        split_name="dev",
        principals=principals,
        manifest_by_fv=manifest_by_fv,
        chunks_by_ver=chunks_by_ver,
        equiv_index=equiv_index,
    )
    test_map, test_errs = _validate_and_map_split(
        rows=test_rows,
        split_name="test",
        principals=principals,
        manifest_by_fv=manifest_by_fv,
        chunks_by_ver=chunks_by_ver,
        equiv_index=equiv_index,
    )
    errors.extend(dev_errs)
    errors.extend(test_errs)

    # Check exact locked test composition & strata (§12.1)
    test_groups = Counter(str(r["evaluation_group"]) for r in test_rows)
    expected_groups = {
        "ordinary_answerable": 100,
        "ordinary_unanswerable": 30,
        "version_resolvable": 10,
        "ambiguous_unresolved": 10,
    }
    for grp, exp in expected_groups.items():
        if test_groups[grp] != exp:
            errors.append(f"test group {grp}={test_groups[grp]} != {exp}")

    pos_cats = Counter(str(r["category"]) for r in test_rows if r.get("answerable"))
    if pos_cats["exact_code"] < 20:
        errors.append(f"test exact_code={pos_cats['exact_code']} < 20")
    if pos_cats["semantic"] < 30:
        errors.append(f"test semantic={pos_cats['semantic']} < 30")
    if pos_cats["multi_evidence"] < 20:
        errors.append(f"test multi_evidence={pos_cats['multi_evidence']} < 20")
    if pos_cats["table_numeric"] < 15:
        errors.append(f"test table_numeric={pos_cats['table_numeric']} < 15")

    test_strata: Counter[str] = Counter()
    for r in test_rows:
        for s in r.get("strata", []):
            test_strata[str(s)] += 1
    for tag, exact_n in (
        ("cross_lingual_vi_to_en", 10),
        ("cross_lingual_en_to_vi", 10),
        ("vi_unaccented", 15),
        ("near_miss_unanswerable", 15),
    ):
        if test_strata[tag] != exact_n:
            errors.append(f"test stratum {tag}={test_strata[tag]} != {exact_n}")

    # Validate multi-turn
    mt_dev_stats, mt_dev_errs = _validate_multiturn(
        convs=mt_dev,
        split_name="dev",
        expected_convs=5,
        principals=principals,
        manifest_by_fv=manifest_by_fv,
        chunks_by_ver=chunks_by_ver,
    )
    mt_test_stats, mt_test_errs = _validate_multiturn(
        convs=mt_test,
        split_name="test",
        expected_convs=15,
        principals=principals,
        manifest_by_fv=manifest_by_fv,
        chunks_by_ver=chunks_by_ver,
    )
    errors.extend(mt_dev_errs)
    errors.extend(mt_test_errs)

    if errors:
        print(
            json.dumps(
                {"status": "FAILED", "error_count": len(errors), "errors": errors},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 1

    # Write gold mappings & 60-query generation subset
    dev_map_path = BENCH_DIR / "dev" / "gold_mapping.jsonl"
    test_map_path = BENCH_DIR / "test" / "gold_mapping.jsonl"
    gen_subset_path = BENCH_DIR / "test" / "generation_subset.json"

    _write_jsonl(dev_map_path, dev_map)
    _write_jsonl(test_map_path, test_map)

    subset_ids = _sample_generation_subset(test_rows, seed=args.seed)
    subset_rows = [r for r in test_rows if str(r["id"]) in set(subset_ids)]
    subset_groups = Counter(str(r["evaluation_group"]) for r in subset_rows)
    subset_strata: Counter[str] = Counter()
    for r in subset_rows:
        for s in r.get("strata", []):
            subset_strata[str(s)] += 1

    subset_payload = {
        "schema_version": "1.0",
        "seed": args.seed,
        "total_queries": len(subset_ids),
        "group_counts": dict(subset_groups),
        "stratum_counts": {
            "cross_lingual_vi_to_en": subset_strata["cross_lingual_vi_to_en"],
            "cross_lingual_en_to_vi": subset_strata["cross_lingual_en_to_vi"],
            "vi_unaccented": subset_strata["vi_unaccented"],
            "near_miss_unanswerable": subset_strata["near_miss_unanswerable"],
        },
        "question_ids": subset_ids,
    }
    gen_subset_path.write_text(
        json.dumps(subset_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    corpus_lock = json.loads(CORPUS_LOCK_PATH.read_text(encoding="utf-8"))
    review_lines = [
        ln for ln in REVIEW_LOG_PATH.read_text(encoding="utf-8").splitlines() if ln.strip()
    ]

    lock_payload = {
        "schema_version": "1.0",
        "freeze_status": "CANDIDATE_UNREVIEWED" if not review_lines else "REVIEW_LOG_PRESENT",
        "evaluation_as_of": "2026-01-01",
        "corpus_freeze_hash": corpus_lock["corpus_freeze_hash"],
        "chunks_mapping_source": chunks_path.name,
        "chunks_mapping_sha256": _sha256_file(chunks_path),
        "counts": {
            "dev_single_turn": len(dev_rows),
            "dev_positive_mapped": len(dev_map),
            "test_single_turn": len(test_rows),
            "test_positive_mapped": len(test_map),
            "test_groups": dict(test_groups),
            "test_positive_categories": dict(pos_cats),
            "test_strata": {
                "cross_lingual_vi_to_en": test_strata["cross_lingual_vi_to_en"],
                "cross_lingual_en_to_vi": test_strata["cross_lingual_en_to_vi"],
                "vi_unaccented": test_strata["vi_unaccented"],
                "near_miss_unanswerable": test_strata["near_miss_unanswerable"],
            },
            "generation_subset": subset_payload["group_counts"],
            "generation_subset_strata": subset_payload["stratum_counts"],
            "multi_turn_dev": mt_dev_stats,
            "multi_turn_test": mt_test_stats,
            "dev_fact_families": len(dev_fams),
            "test_fact_families": len(test_fams),
            "fact_family_overlap": 0,
        },
        "files": {
            "principals": _sha256_file(PRINCIPALS_PATH),
            "dev_questions": _sha256_file(dev_path),
            "dev_gold_mapping": _sha256_file(dev_map_path),
            "test_questions": _sha256_file(test_path),
            "test_gold_mapping": _sha256_file(test_map_path),
            "test_generation_subset": _sha256_file(gen_subset_path),
            "multi_turn_dev": _sha256_file(mt_dev_path),
            "multi_turn_test": _sha256_file(mt_test_path),
            "review_log": _sha256_file(REVIEW_LOG_PATH),
        },
        "human_review_entries": len(review_lines),
        "a02_9_human_review_status": "BLOCKED" if not review_lines else "REVIEW_LOG_PRESENT",
    }
    BENCHMARK_LOCK_PATH.write_text(
        json.dumps(lock_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(lock_payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
