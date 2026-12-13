"""Offline readiness and separately authorized dispatch. Credentials loaded last."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from datetime import UTC
from pathlib import Path

from evaluation.ragas.budget import ScopeQuota
from evaluation.ragas.contracts import GlobalStopError, atomic_json, sha
from evaluation.ragas.data import digest, load_test_human
from evaluation.ragas.gateway import BASE_URL, GuardedTransport
from evaluation.ragas.model import code_provenance, judge_llm

from .analysis import compare_human, paired_comparison
from .authorization import approval_draft, validate_test_approval
from .contracts import CAPS, METRICS, MODEL, ROOT
from .execution import TestRunState, execute_official, summarize, verify_trace_ledger
from .history import verify_retention
from .protocol import build_protocol
from .sources import source, verify_official_files

RUN_ID = "phase7_ragas_test_luna_001"
SCOPE_ID = "ragas-test-luna-001"


def usage_rollup(root, test_ledger=None):
    """Read existing DEV scopes, including the historical unresolved reservation; never edit."""
    dev = []
    for name in ("ragas-dev-v2-001", "ragas-dev-v2-luna-001"):
        path = root / "runs/phase7_ragas_v2/scopes" / (name + ".json")
        from .sources import read_json

        if not path.exists():
            path = source(
                root,
                "dev-quota-prior.json.gz"
                if name == "ragas-dev-v2-001"
                else "dev-quota-luna.json.gz",
            )
        data = read_json(path)
        dev.append(
            {
                "scope_id": name,
                "path": str(path.relative_to(root)),
                "sha256": sha(path),
                "requests": len(data["attempts"]),
                "input_units": data["input_units"],
                "output_units": data["output_units"],
                "unknown_requests": sum(a["status"] != "recorded" for a in data["attempts"]),
            }
        )
    test = {"requests": 0, "input_units": 0, "output_units": 0, "status": "NOT_RUN"}
    if test_ledger and test_ledger.exists():
        data = json.loads(test_ledger.read_text())
        test = {
            "requests": len(data["attempts"]),
            "input_units": data["input_units"],
            "output_units": data["output_units"],
            "status": "LEDGER_RECORDED",
            "sha256": sha(test_ledger),
        }
    totals = {
        k: sum(d[k] for d in dev) + test[k] for k in ("requests", "input_units", "output_units")
    }
    return {
        "accounting_scope": "DEVv2 lineage plus official TEST; original v1 pilot separate",
        "dev_scopes": dev,
        "test_scope": test,
        "cumulative": totals,
        "usd_cost": None,
        "billing": "Codex OAuth quota has no verified units-to-USD conversion; no paid fallback",
    }


def readiness(root, output):
    _, protocol = build_protocol(root)
    existing = output / "protocol.json"
    if existing.exists() and json.loads(existing.read_text()) != protocol:
        raise GlobalStopError(
            "Prepared fingerprint changed: preserve old preparation and use new directory"
        )
    atomic_json(existing, protocol)
    approval = output / "api-approval.pending.json"
    if not approval.exists():
        atomic_json(
            approval,
            approval_draft(
                protocol["config_hash"],
                protocol["config"]["source_hash"],
                protocol["config"]["selection_hash"],
            ),
        )
    atomic_json(output / "usage-rollup.json", usage_rollup(root))
    atomic_json(
        output / "readiness.json",
        {
            "status": "READY_FOR_FINAL_API_AUTHORIZATION",
            "test_api_approved": False,
            "api_calls_made": 0,
            "test_scoring_performed": False,
            "budget_approved": True,
            "caps": CAPS,
            "gates": {
                "T0_human_metric_selection": "PASS",
                "T1_source_bound_selection": "PASS",
                "T3_frozen120_and_protected282": "PASS",
                "T4_final_API_consent": "PENDING",
                "T5_execution": "NOT_RUN",
                "T6_TEST_metric_reliability": "NOT_RUN",
                "T7_human_comparison": "NOT_RUN",
                "T8_export_acceptance": "NOT_RUN",
            },
            "implementation_verification": (
                "See offline verification and independent-review reports for T2"
            ),
            "config_hash": protocol["config_hash"],
            "official_metrics": list(METRICS),
        },
    )
    return protocol


async def dispatch(root, cases, protocol, approval, key):
    """Internal dispatch after source/consent gates. Tests exercise it with synthetic cases only."""
    config = protocol["config"]
    validate_test_approval(
        approval,
        protocol["config_hash"],
        config["source_hash"],
        config["selection_hash"],
    )
    if approval["scope_id"] != SCOPE_ID:
        raise GlobalStopError("One fixed TEST scope; cannot reset cap with a new scope")
    base = root / "runs/phase7_ragas_test"
    directory = base / RUN_ID
    scope = base / "scopes" / (SCOPE_ID + ".json")
    if directory.exists() and any(directory.iterdir()) and not scope.exists():
        raise GlobalStopError("Existing TEST run without original quota ledger; audit required")
    with ScopeQuota(scope, approval, protocol["config_hash"], kind="test") as quota:
        quota.bind_run(RUN_ID)
        with TestRunState(directory, protocol["config_hash"]) as store:
            # Missing run metadata on a nonempty checkpoint is an integrity failure.
            meta = directory / "protocol.json"
            if meta.exists():
                old = json.loads(meta.read_text())
                if old["protocol"] != protocol or old["approval_sha256"] != digest(approval):
                    raise GlobalStopError("TEST run/source/approval fingerprint changed")
            else:
                if store.data["calls"] or store.results or quota.attempts:
                    raise GlobalStopError("Missing original run provenance")
                atomic_json(
                    meta,
                    {
                        "protocol": protocol,
                        "approval_sha256": digest(approval),
                        "provenance": code_provenance(),
                        "started_at": _now(),
                    },
                )
            verify_trace_ledger(directory, quota)
            import httpx
            from openai import AsyncOpenAI

            client = AsyncOpenAI(
                api_key=key,
                base_url=BASE_URL,
                max_retries=0,
                http_client=httpx.AsyncClient(
                    transport=GuardedTransport(
                        httpx.AsyncHTTPTransport(retries=0),
                        quota,
                        directory / "judge_traces.jsonl",
                        confirmed=True,
                        allowed=True,
                        model=MODEL,
                    ),
                    follow_redirects=False,
                    trust_env=False,
                    timeout=120,
                ),
            )
            try:
                await execute_official(cases, store, judge_llm(client, model=MODEL), quota)
            finally:
                await client.close()
                atomic_json(directory / "results.json", list(store.results.values()))
                atomic_json(
                    directory / "metrics.json",
                    summarize(cases, list(store.results.values())),
                )
                atomic_json(directory / "quota_snapshot.json", json.loads(scope.read_text()))
                atomic_json(directory / "usage-rollup.json", usage_rollup(root, scope))
                # Human scores never enter the judge payload or metric selection.
                human = load_test_human(root)
                atomic_json(
                    directory / "human-comparison.json",
                    compare_human(cases, list(store.results.values()), human),
                )
                atomic_json(
                    directory / "paired-comparison.json",
                    paired_comparison(cases, list(store.results.values())),
                )
                artifacts = {
                    p.name: sha(p)
                    for p in directory.iterdir()
                    if p.is_file() and p.name not in ("run.lock", "artifacts-manifest.json")
                }
                atomic_json(
                    directory / "artifacts-manifest.json",
                    {"finished_at": _now(), "files": artifacts},
                )


def _now():
    from datetime import datetime

    return datetime.now(UTC).isoformat()


async def execute(root, args):
    if (
        not args.confirm_api
        or os.environ.get("ALLOW_EXTERNAL_JUDGE", "false").lower() != "true"
        or os.environ.get("EKA_JUDGE_SYNTHETIC_ACK", "false").lower() != "true"
    ):
        raise GlobalStopError("Separate explicit TEST API flags required")
    cases, protocol = build_protocol(root)
    stored = json.loads((Path(args.prepared) / "protocol.json").read_text())
    if stored != protocol:
        raise GlobalStopError("Prepared TEST execution fingerprint changed")
    if not args.approval:
        raise GlobalStopError("Final TEST API approval artifact required")
    approval = json.loads(Path(args.approval).read_text())
    validate_test_approval(
        approval,
        protocol["config_hash"],
        protocol["config"]["source_hash"],
        protocol["config"]["selection_hash"],
    )
    # Both approval gates run before credential reads, HTTP/model-service client construction.
    from dotenv import dotenv_values

    key = {**dotenv_values(root / ".env"), **os.environ}.get("EKA_JUDGE_API_KEY")
    if not key:
        raise GlobalStopError("Judge credential missing; never print or send in chat")
    try:
        await dispatch(root, cases, protocol, approval, key)
    finally:
        verify_official_files(root)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode", choices=("audit", "audit-history", "readiness", "execute"), default="audit"
    )
    parser.add_argument("--prepared", type=Path)
    parser.add_argument("--approval", type=Path)
    parser.add_argument("--confirm-api", action="store_true")
    args = parser.parse_args(argv)
    if args.mode == "audit-history":
        from .history import verify_history

        print(json.dumps({"archive": verify_history(ROOT), "retention": verify_retention(ROOT)}))
        return
    if args.mode == "audit":
        from .audit import audit_official

        result = audit_official(ROOT)
        print(json.dumps(result))
        return
    if not args.prepared:
        raise GlobalStopError("Explicit preparation directory required")
    if args.mode == "readiness":
        result = readiness(ROOT, args.prepared)
        print(
            json.dumps(
                {
                    "status": "READY_FOR_FINAL_API_AUTHORIZATION",
                    "config_hash": result["config_hash"],
                    "api_calls_made": 0,
                }
            )
        )
    else:
        asyncio.run(execute(ROOT, args))
