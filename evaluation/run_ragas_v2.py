"""DEV v2: default prepare/offline only. Live execution requires separate human/API gates."""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import os
import re
import shutil
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"

from evaluation.ragas_contract import digest, read_rows  # noqa: E402
from evaluation.ragas_gateway import BASE_URL, JUDGE_MODEL_IDENTITIES, MODEL, GuardedTransport  # noqa: E402
from evaluation.ragas_v2.budget import ScopeQuota, validate_approval  # noqa: E402
from evaluation.ragas_v2.calibration import (  # noqa: E402
    CRITERIA,
    annotation_maps,
    compare_dev,
    natural_human,
)
from evaluation.ragas_v2.contracts import METRICS, GlobalStopError, atomic_json, sha  # noqa: E402
from evaluation.ragas_v2.embeddings import SidecarEmbeddings, smoke  # noqa: E402
from evaluation.ragas_v2.inputs import load_dev  # noqa: E402
from evaluation.ragas_v2.packets import (  # noqa: E402
    build_packets,
    load_packet_rows,
    validate_annotations,
    validate_review_directory,
)
from evaluation.ragas_v2.runner import execute_pending  # noqa: E402
from evaluation.ragas_v2.state import RunState  # noqa: E402
from evaluation.research_ragas_v2 import estimate_scope, rubric_c  # noqa: E402
from evaluation.run_ragas import judge_llm  # noqa: E402


def protocol(cases, smoke_report, judge_model=MODEL):
    if judge_model not in JUDGE_MODEL_IDENTITIES:
        raise GlobalStopError("Unsupported explicit judge model")
    import ragas.metrics.collections as metrics

    directory = Path(metrics.__file__).parent
    native = (
        "faithfulness",
        "answer_relevancy",
        "context_precision",
        "context_recall",
        "instance_specific_rubrics",
    )
    config = dict(
        schema=2,
        metrics=list(METRICS),
        criteria=CRITERIA,
        model=judge_model,
        gateway=BASE_URL,
        temperature=0,
        seed=42,
        max_tokens=2048,
        sdk_retries=0,
        instructor_retries=0,
        metric_attempts=2,
        relevance_strictness=3,
        source_cases_sha256=digest(cases),
        rubric_sha256=digest([rubric_c(c) for c in cases]),
        embedding=smoke_report["fingerprint"],
        packages={
            p: version(p) for p in ("ragas", "openai", "instructor", "httpx", "pydantic", "numpy")
        },
        code={
            str(p.relative_to(ROOT)): sha(p)
            for p in [
                Path(__file__),
                ROOT / "evaluation/ragas_gateway.py",
                ROOT / "evaluation/ragas_contract.py",
                ROOT / "evaluation/run_ragas.py",
                ROOT / "evaluation/research_ragas_v2.py",
                ROOT / "backend/app/model_service_main.py",
                ROOT / "backend/app/providers/embedding.py",
                *sorted((ROOT / "evaluation/ragas_v2").glob("*.py")),
                ROOT / "evaluation/judge/uv.lock",
            ]
        },
        native_sources={
            str(p.relative_to(directory)): sha(p)
            for name in native
            for p in sorted((directory / name).glob("*.py"))
        },
    )
    if config["packages"]["ragas"] != "0.4.4":
        raise GlobalStopError("Pinned Ragas0.4.4 required")
    return config, digest(config)


def final_budget(cases):
    # Cost serialization only; no metric execution. Excludes AnswerAccuracy completely.
    totals = {}
    calls = inputs = output = 0
    for cohort in ("natural_generation", "synthetic_control"):
        rows = [{**c, "sample_id": c["case_id"]} for c in cases if c["cohort"] == cohort]
        estimate = estimate_scope(
            rows,
            metrics=(
                "faithfulness",
                "answer_relevancy",
                "context_precision",
                "context_recall",
                "rubric_correctness",
            ),
        )
        estimate["per_metric"]["correctness"] = estimate["per_metric"].pop("rubric_correctness")
        totals[cohort] = estimate
        calls += estimate["max_requests_one_metric_retry"]
        input_est = max(
            estimate["core_estimated_input_reservation_units_with_one_retry"],
            2 * estimate["core_gateway_aware_input_tokens_range_initial"][1],
        )
        inputs += input_est
        output += estimate["core_output_reservation_units_with_one_retry"]
    return dict(
        status="PROPOSED_NOT_AUTHORIZED",
        cohorts=totals,
        proposed_caps=dict(
            requests=calls,
            input_units=math.ceil(inputs * 1.15 / 100000) * 100000,
            output_units=output,
        ),
        initial_requests=calls // 2,
        new_deepseek_requests=0,
        usd_estimate=None,
        additional_api_spend_so_far=0,
        note=(
            "New cumulative DEVv2 scope required; previous v1 approval is not "
            "reset. Input cap adds15% to max(serialized-payload estimate, reported-"
            "token scenario); not an OAuth-credit or invoice guarantee."
        ),
    )


def code_provenance():
    git = shutil.which("git")
    if not git:
        raise GlobalStopError("Git provenance unavailable")
    return dict(
        code_commit=subprocess.check_output(  # noqa: S603 - resolved git; fixed arguments
            [git, "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip(),
        git_dirty=bool(
            subprocess.check_output(  # noqa: S603 - resolved git; fixed arguments
                [git, "status", "--porcelain"], cwd=ROOT, text=True
            ).strip()
        ),
    )


def reviewed_inputs(review_dir, annotation_path, cases, config_hash):
    validate_review_directory(cases, config_hash, review_dir)
    baseline = load_packet_rows(review_dir)
    audit = validate_annotations(baseline, read_rows(annotation_path))
    key = json.loads((review_dir / "key.json").read_text())
    human, labels, rubrics, refs = annotation_maps(audit, key, {})
    if set(human) != {
        c["case_id"] for c in cases if c["cohort"] == "synthetic_control"
    } or rubrics != {c["case_id"] for c in cases}:
        raise GlobalStopError("Actual rubric/control human review is incomplete")
    return audit, key, human, labels, rubrics, refs


async def execute(args):
    # Refuse before loading keys or constructing any network client.
    if (
        os.environ.get("ALLOW_EXTERNAL_JUDGE", "false").lower() != "true"
        or os.environ.get("EKA_JUDGE_SYNTHETIC_ACK", "false").lower() != "true"
        or not args.confirm_api
    ):
        raise GlobalStopError("Separate explicit model API approval/flags required")
    if not args.approval or not args.annotations:
        raise GlobalStopError("Human annotations and new scope approval required")
    prepared = Path(args.output_dir)
    cases = load_dev(ROOT)
    smoke_report = json.loads(Path(args.smoke_report).read_text())
    config, protocol_hash = protocol(cases, smoke_report, args.judge_model)
    stored = json.loads((prepared / "protocol.json").read_text())
    if stored["protocol_hash"] != protocol_hash:
        raise GlobalStopError("Prepared config hash changed")
    reviewed_inputs(prepared / "review", Path(args.annotations), cases, protocol_hash)
    execution_hash = digest([protocol_hash, sha(Path(args.annotations))])
    approval = json.loads(Path(args.approval).read_text())
    validate_approval(approval, execution_hash)
    if approval.get("route", {}).get("model", config["model"]) != config["model"]:
        raise GlobalStopError("Approved route/model mismatch")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", args.run_id or ""):
        raise GlobalStopError("Explicit safe run ID required")
    # Identity-bound local preflight is required before the first provider dispatch.
    if (
        smoke_report.get("status") != "PASS"
        or smoke_report.get("model_loaded_in_evaluator") is not False
    ):
        raise GlobalStopError("Real BGE smoke evidence missing")
    embedding = SidecarEmbeddings(expected=config["embedding"])
    embedding.embed_text("EKA DEVv2 local model identity preflight")
    with ScopeQuota(
        ROOT / "runs/phase7_ragas_v2/scopes" / (approval["scope_id"] + ".json"),
        approval,
        execution_hash,
    ) as quota:
        quota.bind_run(args.run_id)
        with RunState(ROOT / "runs/phase7_ragas_v2" / args.run_id, execution_hash) as store:
            import httpx
            from dotenv import dotenv_values
            from openai import AsyncOpenAI

            key = {**dotenv_values(ROOT / ".env"), **os.environ}.get("EKA_JUDGE_API_KEY")
            if not key:
                raise GlobalStopError("Local judge credential missing; never send in chat")
            destination = store.path.parent
            atomic_json(
                destination / "protocol.json",
                dict(
                    provenance=code_provenance(),
                    config=config,
                    protocol_hash=protocol_hash,
                    execution_hash=execution_hash,
                    annotation_sha256=sha(Path(args.annotations)),
                    annotation_path=str(Path(args.annotations).resolve().relative_to(ROOT)),
                ),
            )
            client = AsyncOpenAI(
                api_key=key,
                base_url=BASE_URL,
                max_retries=0,
                http_client=httpx.AsyncClient(
                    transport=GuardedTransport(
                        httpx.AsyncHTTPTransport(retries=0),
                        quota,
                        destination / "judge_traces.jsonl",
                        confirmed=True,
                        allowed=True,
                        model=config["model"],
                    ),
                    follow_redirects=False,
                    trust_env=False,
                    timeout=120,
                ),
            )
            try:
                await execute_pending(
                    cases,
                    METRICS,
                    store,
                    judge_llm(client, model=config["model"]),
                    embedding,
                    quota,
                )
            finally:
                await client.close()
                atomic_json(destination / "results.json", list(store.results.values()))
                atomic_json(
                    destination / "quota_snapshot.json",
                    json.loads(quota.path.read_text()),
                )


def compare(args):
    cases = load_dev(ROOT)
    _, protocol_hash = protocol(
        cases, json.loads(Path(args.smoke_report).read_text()), args.judge_model
    )
    run = Path(args.run_dir)
    recorded = json.loads((run / "protocol.json").read_text())
    if recorded["protocol_hash"] != protocol_hash:
        raise GlobalStopError("Comparison config differs from captured run")
    observations = json.loads((run / "results.json").read_text())
    pre_annotation = ROOT / recorded["annotation_path"]
    if sha(pre_annotation) != recorded["annotation_sha256"]:
        raise GlobalStopError("Pre-judge human annotations changed")
    checkpoint = json.loads((run / "checkpoint.json").read_text())
    if sorted(checkpoint["results"].values(), key=lambda r: (r["case_id"], r["metric"])) != sorted(
        observations, key=lambda r: (r["case_id"], r["metric"])
    ):
        raise GlobalStopError("Result/checkpoint mismatch")
    review = Path(args.review_dir) if args.review_dir else Path(args.output_dir) / "review"
    validate_review_directory(cases, protocol_hash, review, observations)
    baseline = load_packet_rows(review)
    audit = validate_annotations(baseline, read_rows(Path(args.annotations)))
    from evaluation.ragas_v2.packets import preserve_prior_annotations

    preserve_prior_annotations(read_rows(pre_annotation), read_rows(Path(args.annotations)))
    human, labels, rubrics, refs = annotation_maps(
        audit, json.loads((review / "key.json").read_text()), natural_human(ROOT)
    )
    labels.update(rubric_approved_cases=sorted(rubrics), reference_reviewed_cases=sorted(refs))
    report = compare_dev(cases, observations, human, labels, protocol_hash)
    if len(rubrics) != len(cases):
        report["status"] = "PENDING_HUMAN_CALIBRATION"
    roles = dict(
        protocol=run / "protocol.json",
        observations=run / "results.json",
        annotations=Path(args.annotations),
        pre_annotations=pre_annotation,
        review_manifest=review / "manifest.json",
        key=review / "key.json",
        checkpoint=run / "checkpoint.json",
        smoke=Path(args.smoke_report),
        quota=run / "quota_snapshot.json",
        judge_traces=run / "judge_traces.jsonl",
    )
    report["source_roles"] = {k: str(p.resolve().relative_to(ROOT)) for k, p in roles.items()}
    report["input_files"] = {
        str(p.resolve().relative_to(ROOT)): sha(p)
        for p in [*roles.values(), *sorted(review.glob("*.jsonl"))]
    }
    atomic_json(run / "calibration_comparison.json", report)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "mode",
        choices=["prepare", "smoke", "execute", "compare", "post-review"],
        nargs="?",
        default="prepare",
    )
    p.add_argument("--judge-model", choices=sorted(JUDGE_MODEL_IDENTITIES), default=MODEL)
    p.add_argument("--output-dir", default=str(ROOT / "runs/phase7_ragas_v2/prepared"))
    p.add_argument("--smoke-report", default=str(ROOT / ".local/ragas_v2/bge-offline-smoke.json"))
    p.add_argument("--annotations")
    p.add_argument("--approval")
    p.add_argument("--run-id")
    p.add_argument("--run-dir")
    p.add_argument("--confirm-api", action="store_true")
    p.add_argument("--review-dir")
    args = p.parse_args(argv)
    if args.mode == "execute":
        asyncio.run(execute(args))
        return
    if args.mode == "smoke":
        smoke(SidecarEmbeddings(), Path(args.smoke_report))
        return
    if args.mode == "compare":
        compare(args)
        return
    cases = load_dev(ROOT)
    smoke_report = json.loads(Path(args.smoke_report).read_text())
    config, h = protocol(cases, smoke_report, args.judge_model)
    out = Path(args.output_dir)
    if args.mode == "post-review":
        run = Path(args.run_dir)
        if json.loads((run / "protocol.json").read_text())["protocol_hash"] != h:
            raise GlobalStopError("Post-review config mismatch")
        build_packets(cases, h, out, json.loads((run / "results.json").read_text()))
        return
    out.mkdir(parents=True, exist_ok=True)
    if (out / "protocol.json").exists() and json.loads((out / "protocol.json").read_text())[
        "protocol_hash"
    ] != h:
        raise GlobalStopError("Prepared config changed; choose a new output directory")
    atomic_json(out / "protocol.json", dict(protocol_hash=h, config=config))
    atomic_json(out / "quota.proposed.json", final_budget(cases))
    build_packets(cases, h, out / "review")
    execution_hash = None
    if args.annotations:
        reviewed_inputs(out / "review", Path(args.annotations), cases, h)
        execution_hash = digest([h, sha(Path(args.annotations))])
    atomic_json(
        out / "api_approval.proposed.json",
        dict(
            approved=False,
            reviewer=None,
            reviewed_at=None,
            scope_id="ragas-dev-v2-001",
            kind="dev",
            config_hash=execution_hash,
            protocol_hash=h,
            caps=final_budget(cases)["proposed_caps"],
            note=(
                "NOT API APPROVAL. Human rubric/control grades must be completed first; "
                "offline prepare --annotations then binds the execution hash. "
                "Separate explicit user approval is required."
            ),
        ),
    )
    atomic_json(out / "preparation_provenance.json", code_provenance())
    print(
        "Prepared offline protocol, blank blind review and proposed quota. No "
        "API calls or calibration acceptance."
    )


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(
            f"Stopped: {type(exc).__name__}; review gates/status, no raw provider error printed.",
            file=sys.stderr,
        )
        raise SystemExit(2) from None
