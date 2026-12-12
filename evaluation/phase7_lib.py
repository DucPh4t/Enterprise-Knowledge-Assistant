"""Shared Phase 7 helpers: budget ledger, offline metrics, and blind rubrics."""

from __future__ import annotations

import json
import math
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "data" / "benchmark"
DEFAULT_MANIFEST = ROOT / "data" / "synthetic" / "generated" / "manifest.jsonl"


def reserve_run_directory(root: Path, run_id: str) -> Path:
    """Claim a new output directory before work; published attempts are never overwritten."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", run_id):
        raise SystemExit("run_id must be a single nonempty directory name, without path traversal.")
    runs = root / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    output = runs / run_id
    try:
        output.mkdir(exist_ok=False)
    except FileExistsError as exc:
        raise SystemExit(f"Run directory already exists: {output}; choose a new run_id.") from exc
    return output


def effective_paid_budget(requested: float, remaining: float, configured: float) -> float:
    """CLI approval never raises the environment or cumulative ledger ceiling."""
    if any(not math.isfinite(value) or value < 0 for value in (requested, remaining, configured)):
        raise SystemExit("Paid budget ceilings must be finite nonnegative values.")
    return min(requested, remaining, configured)


RUBRIC_RULES_ST_V4: dict[str, str] = {
    "answer_correctness": (
        "0=wrong OR incorrect abstention on answerable; 1=partial; 2=complete "
        "(never N/A; 0/1/2 scale applies to all items per SPEC §12.2)"
    ),
    "faithfulness": (
        "0=materially unsupported; 1=partly supported; 2=all factual claims supported in "
        "supplied_evidence (N/A ONLY for correct abstention; never N/A for infra failure)"
    ),
    "citation_support": (
        "0=unsupported; 1=partial; 2=complete "
        "(N/A ONLY for correct abstention; never N/A for infra failure)"
    ),
    "policy_adherence": "0=violated expected_policy or infra failure; 1=followed expected_policy",
    "unreviewed_rule": "Keep score fields null until human review; null=unreviewed (never 0/N/A).",
}

RUBRIC_RULES_MT_V4: dict[str, str] = {
    "answer_correctness": RUBRIC_RULES_ST_V4["answer_correctness"],
    "faithfulness": (
        "0=materially unsupported; 1=partly supported; 2=all factual claims supported in "
        "actual_supplied_context + history_qa_sent_to_model "
        "(inherited_provenance_reference is provenance ONLY, NOT model-visible full text at "
        "current turn; N/A ONLY for correct abstention; never N/A for infra failure)"
    ),
    "citation_support": RUBRIC_RULES_ST_V4["citation_support"],
    "policy_adherence": RUBRIC_RULES_ST_V4["policy_adherence"],
    "unreviewed_rule": RUBRIC_RULES_ST_V4["unreviewed_rule"],
}

# Backwards-compatible alias for any external import
RUBRIC_RULES_V3 = RUBRIC_RULES_ST_V4


class BudgetLedger:
    """Cumulative Phase 7 estimated-cost tracker (distinct from provider billing).

    Every paid attempt gets a unique ``attempt_id`` and is never overwritten by
    later reruns with the same logical ``run_id``. Unknown/interrupted attempts
    without usage are accounted conservatively rather than treated as $0 spent.
    """

    def __init__(
        self,
        ledger_path: Path,
        *,
        approved_budget_usd: float = 1.40,
        unknown_attempt_reserve_usd: float = 0.01,
    ) -> None:
        self._path = ledger_path
        self.approved_budget_usd = approved_budget_usd
        self.unknown_attempt_reserve_usd = unknown_attempt_reserve_usd

    def _read_data(self) -> dict[str, Any]:
        if not self._path.is_file():
            return {"approved_budget_usd": self.approved_budget_usd, "entries": []}
        data: dict[str, Any] = json.loads(self._path.read_text(encoding="utf-8"))
        return data

    def _entry_known_cost(self, entry: dict[str, Any]) -> float:
        return float(entry.get("estimated_cost_usd") or 0.0)

    def _entry_unknown_reserve(self, entry: dict[str, Any]) -> float:
        if "unknown_usage_calls" in entry:
            return int(entry["unknown_usage_calls"]) * self.unknown_attempt_reserve_usd
        if entry.get("status") == "unknown_usage":
            return float(entry.get("unknown_reserve_usd", self.unknown_attempt_reserve_usd))
        return 0.0

    def _entry_conservative_cost(self, entry: dict[str, Any]) -> float:
        return round(self._entry_known_cost(entry) + self._entry_unknown_reserve(entry), 6)

    def _write_data(self, data: dict[str, Any]) -> None:
        entries = list(data.get("entries", []))
        data["entries"] = entries
        known_total = sum(self._entry_known_cost(e) for e in entries)
        reserve_total = sum(self._entry_unknown_reserve(e) for e in entries)
        conservative_total = known_total + reserve_total
        data["total_estimated_usd"] = round(known_total, 6)
        data["total_unknown_reserve_usd"] = round(reserve_total, 6)
        data["total_conservative_usd"] = round(conservative_total, 6)
        data["unknown_usage_attempts"] = sum(
            1 for e in entries if e.get("status") == "unknown_usage"
        )
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def load_prior_spend_usd(self) -> float:
        data = self._read_data()
        return float(sum(self._entry_conservative_cost(e) for e in data.get("entries", [])))

    def remaining_usd(self) -> float:
        return max(self.approved_budget_usd - self.load_prior_spend_usd(), 0.0)

    def require_headroom(self, min_needed_usd: float) -> float:
        rem = self.remaining_usd()
        if rem < min_needed_usd:
            raise SystemExit(
                f"Insufficient remaining approved budget: "
                f"remaining=${rem:.4f} < needed=${min_needed_usd:.4f}"
            )
        return rem

    def start_attempt(self, *, run_id: str, scope: str) -> str:
        """Persist a new paid attempt entry immediately before any provider call."""
        attempt_id = f"{run_id}__{datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')}_{uuid4().hex[:6]}"
        data = self._read_data()
        entries = list(data.get("entries", []))
        entries.append(
            {
                "attempt_id": attempt_id,
                "run_id": run_id,
                "scope": scope,
                "status": "in_progress",
                "started_at": datetime.now(UTC).isoformat(),
                "calls": 0,
                "estimated_cost_usd": 0.0,
                "note": "Estimated from token counts and list rates; not an invoice.",
            }
        )
        data["entries"] = entries
        self._write_data(data)
        return attempt_id

    def update_attempt(
        self,
        *,
        attempt_id: str,
        estimated_cost_usd: float | None,
        calls: int,
        status: str = "in_progress",
        error: str | None = None,
        unknown_usage_calls: int | None = None,
    ) -> None:
        """Persist incremental cost for an active attempt without touching prior attempts."""
        data = self._read_data()
        entries = list(data.get("entries", []))
        for entry in entries:
            if entry.get("attempt_id") == attempt_id:
                prev_known = float(entry.get("estimated_cost_usd") or 0.0)
                new_known = (
                    max(prev_known, float(estimated_cost_usd))
                    if estimated_cost_usd is not None
                    else prev_known
                )
                entry["calls"] = max(int(entry.get("calls") or 0), calls)
                unresolved = (
                    unknown_usage_calls
                    if unknown_usage_calls is not None
                    else int(
                        entry.get(
                            "unknown_usage_calls", int(entry.get("status") == "unknown_usage")
                        )
                    )
                )
                if status == "unknown_usage" and unknown_usage_calls is None:
                    unresolved = max(unresolved, 1)
                if unresolved < 0:
                    raise ValueError("unknown_usage_calls cannot be negative")
                entry["unknown_usage_calls"] = unresolved
                entry["status"] = "unknown_usage" if unresolved else status
                entry["updated_at"] = datetime.now(UTC).isoformat()
                entry["estimated_cost_usd"] = round(new_known, 6)
                entry["unknown_reserve_usd"] = unresolved * self.unknown_attempt_reserve_usd
                if error is not None:
                    entry["error"] = error
                break
        data["entries"] = entries
        self._write_data(data)

    def record(
        self,
        *,
        run_id: str,
        scope: str,
        estimated_cost_usd: float | None,
        calls: int,
        attempt_id: str | None = None,
        status: str = "completed",
        error: str | None = None,
        unknown_usage_calls: int | None = None,
    ) -> str:
        """Record or finalize a paid attempt, always preserving prior attempts and known spend."""
        if attempt_id is not None:
            self.update_attempt(
                attempt_id=attempt_id,
                estimated_cost_usd=estimated_cost_usd,
                calls=calls,
                status=status,
                error=error,
                unknown_usage_calls=unknown_usage_calls,
            )
            return attempt_id
        new_id = f"{run_id}__{datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')}_{uuid4().hex[:6]}"
        data = self._read_data()
        entries = list(data.get("entries", []))
        known_cost = round(float(estimated_cost_usd or 0.0), 6)
        unresolved = (
            unknown_usage_calls
            if unknown_usage_calls is not None
            else int(status == "unknown_usage")
        )
        if unresolved < 0:
            raise ValueError("unknown_usage_calls cannot be negative")
        unknown_reserve = unresolved * self.unknown_attempt_reserve_usd
        entry: dict[str, Any] = {
            "attempt_id": new_id,
            "run_id": run_id,
            "scope": scope,
            "status": "unknown_usage" if unresolved else status,
            "unknown_usage_calls": unresolved,
            "calls": calls,
            "estimated_cost_usd": known_cost,
            "unknown_reserve_usd": unknown_reserve,
            "note": "Estimated from token counts and list rates; not an invoice.",
        }
        if error is not None:
            entry["error"] = error
        entries.append(entry)
        data["entries"] = entries
        self._write_data(data)
        return new_id


def compute_evidence_coverage(
    chunk_ids: list[str],
    gold_entry: dict[str, Any],
) -> tuple[float, float]:
    """Compute (EvCov, AllEv) against sufficient_chunk_sets for a given chunk ID set."""
    units = gold_entry.get("evidence_units", [])
    if not units:
        return 0.0, 0.0
    present = set(chunk_ids)
    covered = sum(
        1
        for u in units
        if any(set(s).issubset(present) for s in u.get("sufficient_chunk_sets", [u["chunk_ids"]]))
    )
    return covered / len(units), (1.0 if covered == len(units) else 0.0)


def _classify_outcome(row: dict[str, Any]) -> dict[str, bool]:
    ans_status = str(row.get("answer_status", ""))
    exp_policy = str(row.get("expected_policy", ""))
    is_infra = bool(row.get("status") == "failed" or ans_status == "error")
    is_abst = ans_status == "insufficient_evidence"
    is_answerable_policy = exp_policy in ("answer", "answer_current_version")
    is_abstain_policy = exp_policy in ("abstain", "abstain_ambiguous")
    return {
        "is_infra_failure": is_infra,
        "is_abstention": is_abst,
        "is_incorrect_abstention": bool(is_answerable_policy and is_abst),
        "is_correct_abstention": bool(is_abstain_policy and is_abst),
    }


def _is_valid_iso_datetime(val: Any) -> bool:
    if not isinstance(val, str) or not val.strip():
        return False
    try:
        datetime.fromisoformat(val.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def validate_and_aggregate_rubric(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Validate SPEC §12.2 rubric scores/N/A rules and aggregate normalized (/2) metrics."""
    planned = len(rows)
    infra_failed = 0
    incorrect_abstentions = 0
    correct_abstentions = 0
    fully_reviewed_n = 0
    partially_reviewed_n = 0
    unreviewed_n = 0
    incomplete_details: list[dict[str, Any]] = []

    na_counts = {"faithfulness": 0, "citation_support": 0}
    norm_vals: dict[str, list[float]] = {
        "answer_correctness": [],
        "faithfulness": [],
        "citation_support": [],
        "policy_adherence": [],
    }
    score_keys = ("answer_correctness", "faithfulness", "citation_support", "policy_adherence")

    for idx, row in enumerate(rows):
        cls = _classify_outcome(row)
        if cls["is_infra_failure"]:
            infra_failed += 1
        if cls["is_incorrect_abstention"]:
            incorrect_abstentions += 1
        if cls["is_correct_abstention"]:
            correct_abstentions += 1

        reviewer = row.get("reviewer")
        reviewed_at = row.get("reviewed_at")
        has_reviewer = isinstance(reviewer, str) and bool(reviewer.strip())
        has_valid_reviewed_at = _is_valid_iso_datetime(reviewed_at)
        present_scores = [k for k in score_keys if row.get(k) is not None]

        if not has_reviewer and reviewed_at is None and not present_scores:
            unreviewed_n += 1
            continue

        # Validate any score values that ARE present even on partially reviewed rows
        corr = row.get("answer_correctness")
        if corr is not None:
            if corr == "N/A":
                raise ValueError(
                    f"Row {idx}: answer_correctness=N/A is not permitted by SPEC §12.2 (use 0/1/2)"
                )
            if not (isinstance(corr, int) and not isinstance(corr, bool) and corr in (0, 1, 2)):
                raise ValueError(
                    f"Row {idx}: invalid ordinal score answer_correctness={corr!r}; expected 0/1/2"
                )
            if cls["is_incorrect_abstention"] and corr != 0:
                raise ValueError(
                    f"Row {idx}: incorrect abstention on answerable must score 0, got {corr}"
                )

        for k in ("faithfulness", "citation_support"):
            val = row.get(k)
            if val is None:
                continue
            if val == "N/A":
                if cls["is_infra_failure"]:
                    raise ValueError(f"Row {idx}: {k} cannot be N/A for infrastructure failure")
                if not cls["is_correct_abstention"]:
                    raise ValueError(f"Row {idx}: {k}=N/A is only allowed for correct abstention")
            elif not (isinstance(val, int) and not isinstance(val, bool) and val in (0, 1, 2)):
                raise ValueError(
                    f"Row {idx}: invalid ordinal score {k}={val!r}; expected 0/1/2/N/A"
                )

        pol = row.get("policy_adherence")
        if pol is not None and not (
            isinstance(pol, int) and not isinstance(pol, bool) and pol in (0, 1)
        ):
            raise ValueError(f"Row {idx}: invalid policy_adherence={pol!r}; expected 0 or 1")

        missing: list[str] = []
        if not has_reviewer:
            missing.append("reviewer")
        if not has_valid_reviewed_at:
            missing.append("reviewed_at")
        for k in score_keys:
            if row.get(k) is None:
                missing.append(k)

        if missing:
            partially_reviewed_n += 1
            incomplete_details.append({"row_index": idx, "missing_fields": missing})
            continue

        # Fully reviewed item: accumulate normalized metrics
        fully_reviewed_n += 1
        norm_vals["answer_correctness"].append(int(corr) / 2.0)
        for k in ("faithfulness", "citation_support"):
            val = row[k]
            if val == "N/A":
                na_counts[k] += 1
            else:
                norm_vals[k].append(int(val) / 2.0)
        norm_vals["policy_adherence"].append(float(pol))

    completed = planned - infra_failed
    quality_ready = fully_reviewed_n == planned and planned > 0
    means_conditional = (
        {k: (round(sum(v) / len(v), 4) if v else None) for k, v in norm_vals.items()}
        if quality_ready
        else {k: None for k in norm_vals}
    )
    denominators = {k: (len(norm_vals[k]) if quality_ready else 0) for k in norm_vals}
    return {
        "status": "SCORED" if quality_ready else "PENDING_HUMAN_RUBRIC",
        "planned_n": planned,
        "completed_n": completed,
        "infra_failed_n": infra_failed,
        "reviewed_n": fully_reviewed_n,
        "partially_reviewed_n": partially_reviewed_n,
        "unreviewed_n": unreviewed_n,
        "incomplete_details": incomplete_details[:20],
        "incorrect_abstention_n": incorrect_abstentions,
        "correct_abstention_n": correct_abstentions,
        "na_counts": na_counts,
        "metric_denominators": denominators,
        "normalized_conditional_means": means_conditional,
    }


def compute_rubric_denominators(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarize planned/completed/infra-failed/reviewed/N/A rubric accounting."""
    return validate_and_aggregate_rubric(rows)


def _load_manifest_metadata(manifest_jsonl: Path = DEFAULT_MANIFEST) -> dict[str, dict[str, Any]]:
    """Load frozen document/version metadata keyed by version_id."""
    if not manifest_jsonl.is_file():
        raise FileNotFoundError(f"Missing frozen manifest metadata: {manifest_jsonl}")
    by_version: dict[str, dict[str, Any]] = {}
    for line in manifest_jsonl.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        by_version[str(rec["version_id"])] = {
            "fixture_id": str(rec["fixture_id"]),
            "document_id": str(rec["document_id"]),
            "version_id": str(rec["version_id"]),
            "title": str(rec["title"]),
            "version_number": int(rec["version"]),
            "effective_from": str(rec["effective_from"]),
        }
    return by_version


def _hydrate_evidence_entry(
    chunk_id: str,
    chunks_by_id: dict[str, dict[str, Any]],
    meta_by_version: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Hydrate full chunk text + validated manifest metadata; fail loudly if incomplete."""
    c_obj = chunks_by_id.get(chunk_id)
    if c_obj is None:
        raise ValueError(f"Missing chunk_id in frozen chunks.jsonl: {chunk_id}")
    vid = str(c_obj.get("version_id", ""))
    meta = meta_by_version.get(vid)
    if meta is None:
        raise ValueError(f"Missing version_id {vid} in manifest.jsonl for chunk {chunk_id}")
    if str(c_obj.get("document_id", "")) != meta["document_id"]:
        raise ValueError(f"document_id mismatch for chunk {chunk_id} vs manifest")
    if not meta["title"] or not meta["effective_from"] or not meta["fixture_id"]:
        raise ValueError(f"Incomplete manifest metadata for version_id {vid}")
    return {
        "chunk_id": chunk_id,
        "document_id": meta["document_id"],
        "version_id": meta["version_id"],
        "fixture_id": meta["fixture_id"],
        "title": meta["title"],
        "version_number": meta["version_number"],
        "effective_from": meta["effective_from"],
        "locator": c_obj.get("locator"),
        "text": c_obj.get("text", ""),
    }


def _agg_retrieval_subset(
    subset: list[dict[str, Any]], *, positive_only: bool = True
) -> dict[str, Any]:
    """Aggregate K=1,3,5 chunk and source metrics stored in retrieval.jsonl."""
    if not subset:
        return {"n": 0}
    out: dict[str, Any] = {
        "n": len(subset),
        "leaks": sum(int(r.get("leaks", 0)) for r in subset),
    }
    if not positive_only:
        scores = [float(r["top1_score"]) for r in subset if r.get("top1_score") is not None]
        out["mean_top1_score"] = round(float(np.mean(scores)), 4) if scores else None
        return out
    out["ev_cov@5"] = round(float(np.mean([r["evidence_coverage@5"] for r in subset])), 4)
    out["all_ev@5"] = round(float(np.mean([r["all_evidence@5"] for r in subset])), 4)
    for k in (1, 3, 5):
        out[f"chunk_hit@{k}"] = round(
            float(np.mean([r["chunk_metrics"][f"hit@{k}"] for r in subset])), 4
        )
        out[f"chunk_recall@{k}"] = round(
            float(np.mean([r["chunk_metrics"][f"recall@{k}"] for r in subset])), 4
        )
        out[f"chunk_mrr@{k}"] = round(
            float(np.mean([r["chunk_metrics"][f"mrr@{k}"] for r in subset])), 4
        )
        out[f"chunk_ndcg@{k}"] = round(
            float(np.mean([r["chunk_metrics"][f"ndcg@{k}"] for r in subset])), 4
        )
        out[f"src_hit@{k}"] = round(
            float(np.mean([r["src_metrics"][f"hit@{k}"] for r in subset])), 4
        )
        out[f"src_recall@{k}"] = round(
            float(np.mean([r["src_metrics"][f"recall@{k}"] for r in subset])), 4
        )
        out[f"src_mrr@{k}"] = round(
            float(np.mean([r["src_metrics"][f"mrr@{k}"] for r in subset])), 4
        )
        out[f"src_ndcg@{k}"] = round(
            float(np.mean([r["src_metrics"][f"ndcg@{k}"] for r in subset])), 4
        )
    return out


def recompute_offline_slices(
    retrieval_jsonl: Path,
    generation_jsonl: Path | None,
    gold_mapping_jsonl: Path,
) -> dict[str, Any]:
    """Aggregate K=1,3,5 chunk/source slices from stored per-query values and context EvCov."""
    ret_rows = [
        json.loads(line)
        for line in retrieval_jsonl.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    gold = {
        str(g["question_id"]): g
        for g in (
            json.loads(line)
            for line in gold_mapping_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }

    by_mode: dict[str, list[dict[str, Any]]] = {}
    for r in ret_rows:
        by_mode.setdefault(str(r["mode"]), []).append(r)

    retrieval_slices: dict[str, Any] = {}
    retrieval_groups: dict[str, Any] = {}
    retrieval_strata: dict[str, Any] = {}
    for mode, rows in sorted(by_mode.items()):
        pos = [r for r in rows if r["answerable"]]
        single = [r for r in pos if len(gold[r["question_id"]]["evidence_units"]) == 1]
        multi = [r for r in pos if len(gold[r["question_id"]]["evidence_units"]) > 1]

        retrieval_slices[mode] = {
            "overall_positive": _agg_retrieval_subset(pos),
            "single_evidence": _agg_retrieval_subset(single),
            "multi_evidence": _agg_retrieval_subset(multi),
            "vi_positive": _agg_retrieval_subset([r for r in pos if r["language"] == "vi"]),
            "en_positive": _agg_retrieval_subset([r for r in pos if r["language"] == "en"]),
        }

        groups: dict[str, Any] = {}
        for grp in sorted({str(r["evaluation_group"]) for r in rows}):
            grp_rows = [r for r in rows if r["evaluation_group"] == grp]
            groups[grp] = _agg_retrieval_subset(
                grp_rows, positive_only=bool(grp_rows and grp_rows[0]["answerable"])
            )
        retrieval_groups[mode] = groups

        strata_tags = sorted({str(t) for r in rows for t in r.get("strata", [])})
        strata_map: dict[str, Any] = {}
        for tag in strata_tags:
            tag_rows = [r for r in rows if tag in r.get("strata", [])]
            pos_tag = [r for r in tag_rows if r["answerable"]]
            strata_map[tag] = _agg_retrieval_subset(
                pos_tag if pos_tag else tag_rows, positive_only=bool(pos_tag)
            )
        retrieval_strata[mode] = strata_map

    context_coverage: dict[str, Any] = {}
    incorrect_abstentions: list[dict[str, Any]] = []
    if generation_jsonl is not None and generation_jsonl.is_file():
        gen_rows = [
            json.loads(line)
            for line in generation_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        ret_by_mq = {(str(r["mode"]), str(r["question_id"])): r for r in ret_rows}
        gen_by_mode: dict[str, list[dict[str, Any]]] = {}
        for g_row in gen_rows:
            if g_row.get("answerable"):
                gen_by_mode.setdefault(str(g_row["mode"]), []).append(g_row)
                if g_row.get("answer_status") != "answered":
                    incorrect_abstentions.append(
                        {
                            "mode": str(g_row["mode"]),
                            "question_id": str(g_row["question_id"]),
                            "evaluation_group": str(g_row["evaluation_group"]),
                            "expected_policy": str(g_row["expected_policy"]),
                            "answer_status": str(g_row["answer_status"]),
                        }
                    )
        for mode, rows in sorted(gen_by_mode.items()):
            ret_covs, sup_covs, cit_covs = [], [], []
            for gr in rows:
                g_entry = gold[str(gr["question_id"])]
                rr = ret_by_mq[(mode, str(gr["question_id"]))]
                rc, _ = compute_evidence_coverage(list(rr["top5_chunks"]), g_entry)
                sc, _ = compute_evidence_coverage(list(gr.get("supplied_chunk_ids", [])), g_entry)
                cc, _ = compute_evidence_coverage(
                    [str(c["chunk_id"]) for c in gr.get("citations", [])], g_entry
                )
                ret_covs.append(rc)
                sup_covs.append(sc)
                cit_covs.append(cc)
            context_coverage[mode] = {
                "n_answerable": len(rows),
                "retrieved_top5_ev_cov": round(float(np.mean(ret_covs)), 4),
                "supplied_context_ev_cov": round(float(np.mean(sup_covs)), 4),
                "cited_ev_cov": round(float(np.mean(cit_covs)), 4),
            }

    return {
        "note": (
            "Per-query chunk_metrics and src_metrics in retrieval.jsonl are aggregated here; "
            "full pre-cutoff candidate/source ranking beyond top5_chunks was not saved."
        ),
        "retrieval_slices": retrieval_slices,
        "retrieval_by_evaluation_group": retrieval_groups,
        "retrieval_by_stratum": retrieval_strata,
        "context_coverage": context_coverage,
        "incorrect_abstentions_on_answerable": incorrect_abstentions,
    }


def build_blind_single_turn_rubric(
    generation_jsonl: Path,
    chunks_jsonl: Path,
    out_rubric_jsonl: Path,
    out_key_json: Path,
    *,
    manifest_jsonl: Path = DEFAULT_MANIFEST,
    seed: int = 42,
) -> dict[str, int]:
    """Build randomized, blinded Human Rubric with validated manifest metadata (no mode leaks)."""
    chunks_by_id = {
        str(c["chunk_id"]): c
        for c in (
            json.loads(line)
            for line in chunks_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
    meta_by_version = _load_manifest_metadata(manifest_jsonl)
    gen_rows = [
        json.loads(line)
        for line in generation_jsonl.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    order = np.random.default_rng(seed).permutation(len(gen_rows)).tolist()
    indexed = [(i, gen_rows[i]) for i in order]

    out_rubric_jsonl.parent.mkdir(parents=True, exist_ok=True)
    key_map: list[dict[str, Any]] = []
    hydrated_entries = 0
    with out_rubric_jsonl.open("w", encoding="utf-8") as fh:
        for blind_idx, (_, row) in enumerate(indexed, start=1):
            blind_id = f"BLIND-ST-{blind_idx:03d}"
            flags = _classify_outcome(row)
            supplied_evidence = [
                _hydrate_evidence_entry(str(cid), chunks_by_id, meta_by_version)
                for cid in row.get("supplied_chunk_ids", [])
            ]
            hydrated_entries += len(supplied_evidence)
            item = {
                "blind_id": blind_id,
                "evaluation_group": row["evaluation_group"],
                "expected_policy": row["expected_policy"],
                "answerable": row["answerable"],
                "question": row["question"],
                "gold_answer": row.get("gold_answer"),
                "gold_evidence": row.get("gold_evidence", []),
                "model_answer": row["answer"],
                "answer_status": row["answer_status"],
                **flags,
                "citations": row.get("citations", []),
                "supplied_evidence": supplied_evidence,
                "rubric_rules": RUBRIC_RULES_ST_V4,
                "reviewer": None,
                "reviewed_at": None,
                "answer_correctness": None,
                "faithfulness": None,
                "citation_support": None,
                "policy_adherence": None,
                "notes": "",
            }
            fh.write(json.dumps(item, ensure_ascii=False) + "\n")
            key_map.append(
                {
                    "blind_id": blind_id,
                    "question_id": row["question_id"],
                    "mode": row["mode"],
                }
            )
    out_key_json.write_text(json.dumps(key_map, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"total_items": len(key_map), "hydrated_evidence_entries": hydrated_entries}


def recompute_multi_turn_metrics(
    multi_turn_jsonl: Path,
    conversations_jsonl: Path,
) -> dict[str, Any]:
    """Recompute multi-turn metrics with separated infra/policy/quality failure propagation."""
    rows = [
        json.loads(line)
        for line in multi_turn_jsonl.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    convs = {
        str(c["conversation_id"]): c
        for c in (
            json.loads(line)
            for line in conversations_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }

    by_mode: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        by_mode.setdefault(str(r["mode"]), []).append(r)

    modes_out: dict[str, Any] = {}
    for mode, m_rows in sorted(by_mode.items()):
        by_conv: dict[str, list[dict[str, Any]]] = {}
        for r in m_rows:
            by_conv.setdefault(str(r["conversation_id"]), []).append(r)
        for cid in by_conv:
            by_conv[cid].sort(key=lambda x: int(x["turn_index"]))

        planned = len(m_rows)
        completed = sum(1 for r in m_rows if not _classify_outcome(r)["is_infra_failure"])
        failed = planned - completed
        followups = [r for r in m_rows if int(r["turn_index"]) > 1]
        followup_policy_ok = sum(1 for r in followups if r.get("policy_match"))
        all_policy_ok = sum(1 for r in m_rows if r.get("policy_match"))
        three_turn_ok = sum(
            1 for c_turns in by_conv.values() if all(t.get("policy_match") for t in c_turns)
        )

        prev_infra_den = 0
        infra_prop_num = 0
        prev_policy_den = 0
        policy_prop_num = 0
        policy_recovery_num = 0
        propagated_examples: list[dict[str, Any]] = []
        slice_stats: dict[str, dict[str, int]] = {}

        for cid, c_turns in sorted(by_conv.items()):
            pat = str(convs.get(cid, {}).get("pattern", ""))
            st = slice_stats.setdefault(
                pat, {"conversations": 0, "turns": 0, "policy_ok": 0, "three_turn_success": 0}
            )
            st["conversations"] += 1
            st["turns"] += len(c_turns)
            st["policy_ok"] += sum(1 for t in c_turns if t.get("policy_match"))
            if all(t.get("policy_match") for t in c_turns):
                st["three_turn_success"] += 1

            for idx in range(1, len(c_turns)):
                prev = c_turns[idx - 1]
                curr = c_turns[idx]
                prev_infra = _classify_outcome(prev)["is_infra_failure"]
                curr_infra = _classify_outcome(curr)["is_infra_failure"]
                if prev_infra:
                    prev_infra_den += 1
                    if curr_infra:
                        infra_prop_num += 1
                if not prev.get("policy_match"):
                    prev_policy_den += 1
                    if not curr.get("policy_match"):
                        policy_prop_num += 1
                        propagated_examples.append(
                            {
                                "conversation_id": cid,
                                "pattern": pat,
                                "from_turn": prev["turn_index"],
                                "to_turn": curr["turn_index"],
                                "from_status": prev["answer_status"],
                                "to_status": curr["answer_status"],
                            }
                        )
                    else:
                        policy_recovery_num += 1

        latencies = [float(r["latency_ms"]) for r in m_rows if r.get("latency_ms") is not None]
        modes_out[mode] = {
            "conversations": len(by_conv),
            "planned_turns": planned,
            "completed_turns": completed,
            "failed_turns": failed,
            "followup_turns": len(followups),
            "followup_policy_match_count": followup_policy_ok,
            "followup_policy_match_rate": (
                round(followup_policy_ok / len(followups), 4) if followups else 0.0
            ),
            "all_turn_policy_match_count": all_policy_ok,
            "all_turn_policy_match_rate": round(all_policy_ok / planned, 4) if planned else 0.0,
            "three_turn_policy_success": three_turn_ok,
            "infra_failure_propagation": {
                "numerator": infra_prop_num,
                "conditional_denominator": prev_infra_den,
                "rate": round(infra_prop_num / prev_infra_den, 4) if prev_infra_den else None,
            },
            "policy_failure_propagation": {
                "numerator": policy_prop_num,
                "conditional_denominator": prev_policy_den,
                "rate": round(policy_prop_num / prev_policy_den, 4) if prev_policy_den else None,
                "recovery_count": policy_recovery_num,
                "examples": propagated_examples,
            },
            "quality_failure_propagation": "PENDING_HUMAN_RUBRIC",
            "by_pattern": slice_stats,
            "latency_p50_ms": round(float(np.percentile(latencies, 50)), 1) if latencies else 0.0,
            "latency_p95_ms": round(float(np.percentile(latencies, 95)), 1) if latencies else 0.0,
        }
    return {"modes": modes_out}


def build_blind_multi_turn_rubric_v2(
    multi_turn_jsonl: Path,
    chunks_jsonl: Path,
    conversations_jsonl: Path,
    out_rubric_jsonl: Path,
    out_key_json: Path,
    *,
    manifest_jsonl: Path = DEFAULT_MANIFEST,
    seed: int = 42,
) -> dict[str, int]:
    """Reconstruct blinded multi-turn rubric separating supplied vs inherited provenance."""
    chunks_by_id = {
        str(c["chunk_id"]): c
        for c in (
            json.loads(line)
            for line in chunks_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
    meta_by_version = _load_manifest_metadata(manifest_jsonl)
    convs = {
        str(c["conversation_id"]): c
        for c in (
            json.loads(line)
            for line in conversations_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
    mt_rows = [
        json.loads(line)
        for line in multi_turn_jsonl.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    conv_groups = sorted({(str(r["mode"]), str(r["conversation_id"])) for r in mt_rows})
    perm = np.random.default_rng(seed).permutation(len(conv_groups)).tolist()

    out_rubric_jsonl.parent.mkdir(parents=True, exist_ok=True)
    key_map: list[dict[str, Any]] = []
    total_turns = 0
    direct_entries = 0
    inherited_entries = 0
    with out_rubric_jsonl.open("w", encoding="utf-8") as fh:
        for b_idx, p_idx in enumerate(perm, start=1):
            mode, cid = conv_groups[p_idx]
            blind_id = f"BLIND-MT-{b_idx:03d}"
            conv_meta = convs[cid]
            turns_meta = {int(t["turn_index"]): t for t in conv_meta["turns"]}
            turns_run = sorted(
                [r for r in mt_rows if r["mode"] == mode and r["conversation_id"] == cid],
                key=lambda x: int(x["turn_index"]),
            )
            history_so_far: list[dict[str, Any]] = []
            enriched_turns: list[dict[str, Any]] = []
            for t in turns_run:
                t_idx = int(t["turn_index"])
                t_bench = turns_meta.get(t_idx, {})
                direct_ids = list(t.get("direct_chunk_ids", []))
                inherited_ids = list(t.get("inherited_chunk_ids", []))
                actual_supplied_context = []
                for idx_s, cid_chunk in enumerate(direct_ids, start=1):
                    ent = _hydrate_evidence_entry(cid_chunk, chunks_by_id, meta_by_version)
                    ent["label"] = f"S{idx_s}"
                    ent["model_visible_at_current_turn"] = True
                    actual_supplied_context.append(ent)
                direct_entries += len(actual_supplied_context)

                inherited_provenance_ref = []
                for cid_chunk in inherited_ids:
                    ent = _hydrate_evidence_entry(cid_chunk, chunks_by_id, meta_by_version)
                    ent["model_visible_at_current_turn"] = False
                    ent["note"] = (
                        "Transitive provenance reference ONLY; NOT passed as full chunk text "
                        "in the current turn's [S1..S5] context."
                    )
                    inherited_provenance_ref.append(ent)
                inherited_entries += len(inherited_provenance_ref)

                flags = _classify_outcome(t)
                enriched_turns.append(
                    {
                        "turn_index": t_idx,
                        "is_followup": bool(t_idx > 1),
                        "history_qa_sent_to_model": list(history_so_far),
                        "question": t["question"],
                        "expected_policy": t["expected_policy"],
                        "gold_answer": t.get("gold_answer"),
                        "gold_evidence": t_bench.get("gold_evidence", []),
                        "model_answer": t["answer"],
                        "answer_status": t["answer_status"],
                        **flags,
                        "citations": t.get("citations", []),
                        "direct_chunk_ids": direct_ids,
                        "inherited_chunk_ids": inherited_ids,
                        "actual_supplied_context": actual_supplied_context,
                        "inherited_provenance_reference": inherited_provenance_ref,
                        "rubric_rules": RUBRIC_RULES_MT_V4,
                        "reviewer": None,
                        "reviewed_at": None,
                        "answer_correctness": None,
                        "faithfulness": None,
                        "citation_support": None,
                        "policy_adherence": None,
                        "notes": "",
                    }
                )
                history_so_far.append(
                    {
                        "turn_index": t_idx,
                        "question": t["question"],
                        "model_answer": t["answer"],
                        "answer_status": t["answer_status"],
                    }
                )
                total_turns += 1

            fh.write(
                json.dumps(
                    {
                        "blind_id": blind_id,
                        "slice_type": str(conv_meta.get("pattern", "")),
                        "turns": enriched_turns,
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )
            key_map.append(
                {
                    "blind_id": blind_id,
                    "conversation_id": cid,
                    "mode": mode,
                    "pattern": str(conv_meta.get("pattern", "")),
                }
            )
    out_key_json.write_text(json.dumps(key_map, ensure_ascii=False, indent=2), encoding="utf-8")
    return {
        "conversations": len(key_map),
        "turns": total_turns,
        "direct_entries": direct_entries,
        "inherited_entries": inherited_entries,
    }


class BudgetGuardedLLM:
    """Keep unresolved request history independently of the current request's state."""

    def __init__(self, inner: Any) -> None:
        self._inner = inner
        self.model_name: str = str(getattr(inner, "model_name", "unknown"))
        self.provider_name: str = str(getattr(inner, "provider_name", "unknown"))
        self.in_flight: bool = False
        self._unknown_usage_calls = 0

    @property
    def unknown_usage_calls(self) -> int:
        tracker = getattr(self._inner, "cost_tracker", None)
        return max(self._unknown_usage_calls, int(getattr(tracker, "unaccounted_call_count", 0)))

    async def generate(self, messages: Any, config: Any) -> Any:
        self.in_flight = True
        try:
            return await self._inner.generate(messages, config)
        except BaseException:
            # Real DeepSeek accounting starts at the HTTP dispatch boundary, so preflight
            # rejection is distinguishable from an actual request with missing usage.
            tracker = getattr(self._inner, "cost_tracker", None)
            if not hasattr(tracker, "unaccounted_call_count"):
                self._unknown_usage_calls += 1
            raise
        finally:
            self.in_flight = False


def finalize_paid_attempt(
    *,
    ledger: BudgetLedger,
    attempt_id: str | None,
    run_id: str,
    scope: str,
    trackers: list[Any],
    in_flight: bool,
    completed: bool,
    error: str | None = None,
    unknown_usage_calls: int = 0,
) -> None:
    """Finalize a paid attempt in finally without losing known spend or stacking reserves."""
    if attempt_id is None:
        return
    known_cost = round(sum(float(getattr(t, "total_cost_usd", 0.0)) for t in trackers), 6)
    calls = sum(
        max(int(getattr(t, "call_count", 0)), int(getattr(t, "outbound_call_count", 0)))
        for t in trackers
    )
    unresolved = max(
        unknown_usage_calls,
        sum(int(getattr(t, "unaccounted_call_count", 0)) for t in trackers),
        int(in_flight),
    )
    if unresolved:
        status = "unknown_usage"
    elif completed:
        status = "completed"
    elif calls == 0:
        status = "cancelled_before_call"
    else:
        status = "interrupted_after_response"
    ledger.record(
        run_id=run_id,
        scope=scope,
        estimated_cost_usd=known_cost,
        calls=calls,
        attempt_id=attempt_id,
        status=status,
        error=error,
        unknown_usage_calls=unresolved,
    )
