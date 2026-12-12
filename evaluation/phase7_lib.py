"""Shared Phase 7 helpers: budget ledger, offline metrics, and blind rubrics."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "data" / "benchmark"

RUBRIC_RULES_V2: dict[str, str] = {
    "answer_correctness": (
        "0=wrong OR incorrect abstention on an answerable question; 1=partial; 2=complete "
        "(N/A ONLY if expected_policy is abstain/abstain_ambiguous and model correctly abstained; "
        "never N/A for infra failure)"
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
}


class BudgetLedger:
    """Cumulative Phase 7 estimated-cost tracker (distinct from provider billing).

    Every paid attempt gets a unique ``attempt_id`` and is never overwritten by
    later reruns with the same logical ``run_id``.
    """

    def __init__(self, ledger_path: Path, *, approved_budget_usd: float = 1.40) -> None:
        self._path = ledger_path
        self.approved_budget_usd = approved_budget_usd

    def _read_data(self) -> dict[str, Any]:
        if not self._path.is_file():
            return {"approved_budget_usd": self.approved_budget_usd, "entries": []}
        data: dict[str, Any] = json.loads(self._path.read_text(encoding="utf-8"))
        return data

    def _write_data(self, data: dict[str, Any]) -> None:
        entries = list(data.get("entries", []))
        data["entries"] = entries
        data["total_estimated_usd"] = round(
            sum(float(e.get("estimated_cost_usd", 0.0)) for e in entries), 6
        )
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def load_prior_spend_usd(self) -> float:
        data = self._read_data()
        return float(sum(float(e.get("estimated_cost_usd", 0.0)) for e in data.get("entries", [])))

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
        estimated_cost_usd: float,
        calls: int,
        status: str = "in_progress",
    ) -> None:
        """Persist incremental cost for an active attempt without touching prior attempts."""
        data = self._read_data()
        entries = list(data.get("entries", []))
        for entry in entries:
            if entry.get("attempt_id") == attempt_id:
                entry["calls"] = calls
                entry["estimated_cost_usd"] = round(estimated_cost_usd, 6)
                entry["status"] = status
                entry["updated_at"] = datetime.now(UTC).isoformat()
                break
        data["entries"] = entries
        self._write_data(data)

    def record(
        self,
        *,
        run_id: str,
        scope: str,
        estimated_cost_usd: float,
        calls: int,
        attempt_id: str | None = None,
        status: str = "completed",
    ) -> str:
        """Record or finalize a paid attempt, always preserving prior attempts."""
        if attempt_id is not None:
            self.update_attempt(
                attempt_id=attempt_id,
                estimated_cost_usd=estimated_cost_usd,
                calls=calls,
                status=status,
            )
            return attempt_id
        new_id = f"{run_id}__{datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')}_{uuid4().hex[:6]}"
        data = self._read_data()
        entries = list(data.get("entries", []))
        entries.append(
            {
                "attempt_id": new_id,
                "run_id": run_id,
                "scope": scope,
                "status": status,
                "calls": calls,
                "estimated_cost_usd": round(estimated_cost_usd, 6),
                "note": "Estimated from token counts and list rates; not an invoice.",
            }
        )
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


def compute_rubric_denominators(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Validate and summarize planned/completed/infra-failed/N/A rubric denominators."""
    planned = len(rows)
    infra_failed = sum(1 for r in rows if _classify_outcome(r)["is_infra_failure"])
    completed = planned - infra_failed
    incorrect_abstentions = sum(1 for r in rows if _classify_outcome(r)["is_incorrect_abstention"])
    correct_abstentions = sum(1 for r in rows if _classify_outcome(r)["is_correct_abstention"])
    # Per SPEC §12.2: N/A applies ONLY to correct abstentions (never infra/incorrect abstention)
    na_faithfulness = correct_abstentions
    na_citation_support = correct_abstentions
    na_correctness = correct_abstentions
    scored_correctness = [
        float(r["answer_correctness"])
        for r in rows
        if r.get("answer_correctness") not in (None, "N/A")
    ]
    return {
        "planned_n": planned,
        "completed_n": completed,
        "infra_failed_n": infra_failed,
        "incorrect_abstention_n": incorrect_abstentions,
        "correct_abstention_n": correct_abstentions,
        "na_correctness_n": na_correctness,
        "na_faithfulness_n": na_faithfulness,
        "na_citation_support_n": na_citation_support,
        "scored_correctness_n": len(scored_correctness),
        "mean_correctness_conditional": (
            round(sum(scored_correctness) / len(scored_correctness), 4)
            if scored_correctness
            else None
        ),
        "mean_correctness_e2e": (
            round(sum(scored_correctness) / planned, 4)
            if (planned > 0 and len(scored_correctness) + na_correctness == planned)
            else None
        ),
    }


def _agg_retrieval_subset(
    subset: list[dict[str, Any]], *, positive_only: bool = True
) -> dict[str, Any]:
    """Aggregate K=1,3,5 chunk and source metrics for a retrieval subset."""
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
    """Recompute K=1,3,5 chunk/source slices, strata, and retrieved/supplied/cited EvCov."""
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
            "Chunk/source Hit, Recall, MRR, nDCG at K=1,3,5 recomputed from retrieval.jsonl; "
            "candidate ranking beyond K=5 was not saved in phase7_test_retrieval."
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
    seed: int = 42,
) -> dict[str, int]:
    """Build randomized, blinded Human Rubric with full supplied chunk texts (no mode leaks)."""
    chunks_by_id = {
        str(c["chunk_id"]): c
        for c in (
            json.loads(line)
            for line in chunks_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
    gen_rows = [
        json.loads(line)
        for line in generation_jsonl.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    order = np.random.default_rng(seed).permutation(len(gen_rows)).tolist()
    indexed = [(i, gen_rows[i]) for i in order]

    out_rubric_jsonl.parent.mkdir(parents=True, exist_ok=True)
    key_map: list[dict[str, Any]] = []
    with out_rubric_jsonl.open("w", encoding="utf-8") as fh:
        for blind_idx, (_, row) in enumerate(indexed, start=1):
            blind_id = f"BLIND-ST-{blind_idx:03d}"
            flags = _classify_outcome(row)
            supplied_evidence = [
                {
                    "chunk_id": cid,
                    "title": chunks_by_id.get(cid, {}).get("title"),
                    "version_number": chunks_by_id.get(cid, {}).get("version_number"),
                    "effective_from": chunks_by_id.get(cid, {}).get("effective_from"),
                    "locator": chunks_by_id.get(cid, {}).get("locator"),
                    "text": chunks_by_id.get(cid, {}).get("text", ""),
                }
                for cid in row.get("supplied_chunk_ids", [])
            ]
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
                "rubric_rules": RUBRIC_RULES_V2,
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
    return {"total_items": len(key_map)}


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
    seed: int = 42,
) -> dict[str, int]:
    """Reconstruct complete blinded multi-turn rubric with full supplied+gold evidence & history."""
    chunks_by_id = {
        str(c["chunk_id"]): c
        for c in (
            json.loads(line)
            for line in chunks_jsonl.read_text(encoding="utf-8").splitlines()
            if line.strip()
        )
    }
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
                seen_ids: list[str] = []
                for x in [*direct_ids, *inherited_ids]:
                    if x not in seen_ids:
                        seen_ids.append(x)
                supplied_evidence = []
                for cid_chunk in seen_ids:
                    c_obj = chunks_by_id.get(cid_chunk, {})
                    is_dir = cid_chunk in direct_ids
                    is_inh = cid_chunk in inherited_ids
                    prov = (
                        "direct+inherited"
                        if (is_dir and is_inh)
                        else ("direct" if is_dir else "inherited")
                    )
                    supplied_evidence.append(
                        {
                            "chunk_id": cid_chunk,
                            "provenance": prov,
                            "title": c_obj.get("title"),
                            "version_number": c_obj.get("version_number"),
                            "effective_from": c_obj.get("effective_from"),
                            "locator": c_obj.get("locator"),
                            "text": c_obj.get("text", ""),
                        }
                    )
                flags = _classify_outcome(t)
                enriched_turns.append(
                    {
                        "turn_index": t_idx,
                        "is_followup": bool(t_idx > 1),
                        "history": list(history_so_far),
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
                        "supplied_evidence": supplied_evidence,
                        "rubric_rules": RUBRIC_RULES_V2,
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
    return {"conversations": len(key_map), "turns": total_turns}
