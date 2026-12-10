"""Shared Phase 7 helpers: budget ledger, offline metrics, and blind rubric."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "data" / "benchmark"


class BudgetLedger:
    """Cumulative Phase 7 estimated-cost tracker (distinct from provider billing)."""

    def __init__(self, ledger_path: Path, *, approved_budget_usd: float = 1.40) -> None:
        self._path = ledger_path
        self.approved_budget_usd = approved_budget_usd

    def load_prior_spend_usd(self) -> float:
        if not self._path.is_file():
            return 0.0
        data = json.loads(self._path.read_text(encoding="utf-8"))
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

    def record(self, *, run_id: str, scope: str, estimated_cost_usd: float, calls: int) -> None:
        data: dict[str, Any] = {"approved_budget_usd": self.approved_budget_usd, "entries": []}
        if self._path.is_file():
            data = json.loads(self._path.read_text(encoding="utf-8"))
        entries = list(data.get("entries", []))
        entries = [e for e in entries if e.get("run_id") != run_id]
        entries.append(
            {
                "run_id": run_id,
                "scope": scope,
                "calls": calls,
                "estimated_cost_usd": round(estimated_cost_usd, 6),
                "note": "Estimated from token counts and list rates; not an invoice.",
            }
        )
        data["entries"] = entries
        data["total_estimated_usd"] = round(
            sum(float(e.get("estimated_cost_usd", 0.0)) for e in entries), 6
        )
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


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


def recompute_offline_slices(
    retrieval_jsonl: Path,
    generation_jsonl: Path | None,
    gold_mapping_jsonl: Path,
) -> dict[str, Any]:
    """Recompute K=1,3,5 slices and retrieved/supplied/cited EvCov."""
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
    for mode, rows in sorted(by_mode.items()):
        pos = [r for r in rows if r["answerable"]]
        single = [r for r in pos if len(gold[r["question_id"]]["evidence_units"]) == 1]
        multi = [r for r in pos if len(gold[r["question_id"]]["evidence_units"]) > 1]

        def _agg(subset: list[dict[str, Any]]) -> dict[str, Any]:
            if not subset:
                return {"n": 0}
            return {
                "n": len(subset),
                "ev_cov@5": round(float(np.mean([r["evidence_coverage@5"] for r in subset])), 4),
                "all_ev@5": round(float(np.mean([r["all_evidence@5"] for r in subset])), 4),
                "chunk_hit@1": round(
                    float(np.mean([r["chunk_metrics"]["hit@1"] for r in subset])), 4
                ),
                "chunk_hit@3": round(
                    float(np.mean([r["chunk_metrics"]["hit@3"] for r in subset])), 4
                ),
                "chunk_hit@5": round(
                    float(np.mean([r["chunk_metrics"]["hit@5"] for r in subset])), 4
                ),
                "chunk_ndcg@1": round(
                    float(np.mean([r["chunk_metrics"]["ndcg@1"] for r in subset])), 4
                ),
                "chunk_ndcg@3": round(
                    float(np.mean([r["chunk_metrics"]["ndcg@3"] for r in subset])), 4
                ),
                "chunk_ndcg@5": round(
                    float(np.mean([r["chunk_metrics"]["ndcg@5"] for r in subset])), 4
                ),
                "src_hit@1": round(float(np.mean([r["src_metrics"]["hit@1"] for r in subset])), 4),
                "src_hit@3": round(float(np.mean([r["src_metrics"]["hit@3"] for r in subset])), 4),
                "src_hit@5": round(float(np.mean([r["src_metrics"]["hit@5"] for r in subset])), 4),
                "src_ndcg@5": round(
                    float(np.mean([r["src_metrics"]["ndcg@5"] for r in subset])), 4
                ),
            }

        retrieval_slices[mode] = {
            "single_evidence": _agg(single),
            "multi_evidence": _agg(multi),
            "vi_positive": _agg([r for r in pos if r["language"] == "vi"]),
            "en_positive": _agg([r for r in pos if r["language"] == "en"]),
        }

    context_coverage: dict[str, Any] = {}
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

    return {"retrieval_slices": retrieval_slices, "context_coverage": context_coverage}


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
            supplied_evidence = [
                {
                    "chunk_id": cid,
                    "title": chunks_by_id.get(cid, {}).get("title"),
                    "version_number": chunks_by_id.get(cid, {}).get("version_number"),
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
                "citations": row.get("citations", []),
                "supplied_evidence": supplied_evidence,
                "rubric_rules": {
                    "answer_correctness": "0=wrong, 1=partial, 2=correct (N/A if abstention)",
                    "faithfulness": "0=unsupported, 1=partial, 2=grounded in supplied_evidence",
                    "citation_support": "0=wrong, 1=partial, 2=supported (N/A if abstention)",
                    "policy_adherence": "0=violated expected_policy, 1=followed expected_policy",
                },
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
