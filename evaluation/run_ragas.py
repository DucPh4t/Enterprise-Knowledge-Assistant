"""Ragas supplement. Default dry-run never instantiates a network client."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import math
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, get_args

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
# Ragas analytics/tracing are not part of an evaluation request or its quota.
os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["LANGSMITH_TRACING"] = "false"

from evaluation.ragas_contract import (  # noqa: E402
    METRICS,
    aggregate,
    compare_calibration,
    digest,
    disposition,
    load_test_human,
    prepare_dev_plan,
    read_rows,
    require_calibration,
    test_samples,
    validate_dev_capture,
)
from evaluation.ragas_gateway import BASE_URL, MODEL, GuardedTransport, QuotaLedger  # noqa: E402


def metrics_for(llm):
    from ragas.metrics.collections import FactualCorrectness, Faithfulness

    return {
        "faithfulness": Faithfulness(llm=llm),
        "factual_correctness": FactualCorrectness(
            llm=llm, mode="f1", atomicity="low", coverage="high"
        ),
    }


def judge_llm(client, model=MODEL):
    import instructor
    from ragas.llms import llm_factory

    return llm_factory(
        model,
        provider="openai",
        adapter="instructor",
        client=client,
        mode=instructor.Mode.JSON,
        temperature=0,
        seed=42,
        max_tokens=2048,
        max_retries=0,
    )


def config_and_hash() -> tuple[dict[str, Any], str]:
    from importlib.metadata import version

    config = dict(
        model=MODEL,
        base_url=BASE_URL,
        ragas_version=version("ragas"),
        openai_version=version("openai"),
        instructor_version=version("instructor"),
        metrics=list(METRICS),
        factual_mode="f1",
        atomicity="low",
        coverage="high",
        temperature=0,
        seed=42,
        max_tokens=2048,
        metric_attempts=2,
        sdk_retries=0,
        instructor_retries=0,
        structured_adapter="instructor.JSON",
        scope="single_turn_only",
        code_sha256={
            str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in [
                Path(__file__),
                ROOT / "evaluation/ragas_contract.py",
                ROOT / "evaluation/ragas_gateway.py",
                ROOT / "evaluation/judge/uv.lock",
                ROOT / "backend/app/generation/context.py",
            ]
        },
    )
    # Pin actual shipped metric prompts/code, not only a mutable model alias.
    import ragas.metrics.collections as collections

    directory = Path(collections.__file__).parent
    config["metric_package_sha256"] = {
        str(p.relative_to(directory)): hashlib.sha256(p.read_bytes()).hexdigest()
        for name in METRICS
        for p in sorted((directory / name).glob("*.py"))
    }
    return config, digest(config)


async def score_metric(scorer, name, sample):
    if name == "faithfulness":
        return await scorer.ascore(
            user_input=sample["question"],
            response=sample["answer"],
            retrieved_contexts=sample["contexts"],
        )
    return await scorer.ascore(response=sample["answer"], reference=sample["reference"])


async def dry_estimate(samples: list[dict[str, Any]]) -> dict[str, Any]:
    from ragas.llms.base import InstructorBaseRagasLLM

    prompts = []

    class DryLLM(InstructorBaseRagasLLM):
        def generate(self, prompt, response_model):
            raise RuntimeError("Dry-run is asynchronous only")

        async def agenerate(self, prompt, response_model):
            prompts.append(prompt)
            fields = response_model.model_fields
            if "claims" in fields:
                return response_model(claims=["Dry-run placeholder claim; not a judged fact."])
            annotation = fields["statements"].annotation
            if get_args(annotation) == (str,):
                return response_model(statements=["Dry-run placeholder claim; not a judged fact."])
            return response_model(
                statements=[dict(statement="Dry-run placeholder", reason="dry-run", verdict=1)]
            )

    scorers = metrics_for(DryLLM())
    eligible = [s for s in samples if disposition(s) == "eligible"]
    for sample in eligible:
        for name, scorer in scorers.items():
            await score_metric(scorer, name, sample)
    chars = sum(map(len, prompts))
    return dict(
        planned_outputs=len(samples),
        dispositions=dict(__import__("collections").Counter(disposition(s) for s in samples)),
        native_metric_candidates=len(eligible),
        traced_prompt_count=len(prompts),
        traced_prompt_characters=chars,
        rough_input_tokens=[math.ceil(chars / 4), math.ceil(chars / 2)],
        prompt_text_sha256=digest(prompts),
        maximum_requests_one_metric_retry=len(prompts) * 2,
        maximum_completion_tokens_one_metric_retry=len(prompts) * 2 * 2048,
        actual_invoice_usd=None,
        limits="Prompt-only character heuristic, NOT Gemini tokenizer or OAuth quota conversion. "
        "Intermediate claims are placeholders; live claim length/thinking/retries add usage. "
        "No scores produced; no inference or telemetry requests made.",
    )


def dev_cost_samples(plan):
    questions = {q["id"]: q for q in read_rows(ROOT / "data/benchmark/dev/questions.jsonl")}
    result = []
    for mode in plan["modes"]:
        for qid in plan["question_ids"]:
            q = questions[qid]
            result.append(
                dict(
                    sample_id=f"{mode}:{qid}",
                    split="dev",
                    question=q["question"],
                    expected_policy=q["expected_policy"],
                    answer_status="answered" if q["answerable"] else "insufficient_evidence",
                    answer=q["gold_answer"] or "Insufficient evidence",
                    reference=q["gold_answer"],
                    contexts=[e["evidence_text"] for e in q["gold_evidence"]],
                )
            )
    return result


async def run(args) -> None:
    config, config_hash = config_and_hash()
    plan = prepare_dev_plan()
    if args.samples:
        source = Path(args.samples)
        samples = read_rows(source)
        split = samples[0]["split"] if samples else ""
        if not samples or any(s["split"] != split for s in samples):
            raise ValueError("Empty or mixed split")
        if split == "dev":
            expected = {f"{m}:{q}" for m in plan["modes"] for q in plan["question_ids"]}
            if len(samples) != 24 or {s["sample_id"] for s in samples} != expected:
                raise ValueError("DEV outputs must match the predeclared pilot exactly")
        elif split != "test":
            raise ValueError("Unknown split")
    else:
        split = args.split
        samples = test_samples() if split == "test" else dev_cost_samples(plan)
    if args.compare_run:
        captured_files = validate_dev_capture(ROOT, Path(args.samples), samples)
        directory = Path(args.compare_run)
        manifest = json.loads((directory / "manifest.json").read_text())
        if manifest["judge_config_sha256"] != config_hash or manifest[
            "source_packet_sha256"
        ] != digest(samples):
            raise ValueError("Judge config or DEV source changed since scoring")
        if not args.human_scores or not args.human_key:
            raise ValueError("Human-scored DEV packet and blind key are required")
        report = compare_calibration(
            samples,
            read_rows(directory / "scores.jsonl"),
            read_rows(Path(args.human_scores)),
            json.loads(Path(args.human_key).read_text()),
            config_hash,
        )
        report["input_files"] = {
            name: {
                "path": str(path.resolve().relative_to(ROOT)),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            }
            for name, path in {
                "samples": Path(args.samples),
                "scores": directory / "scores.jsonl",
                "human": Path(args.human_scores),
                "key": Path(args.human_key),
                **captured_files,
            }.items()
        }
        Path(args.output).write_text(json.dumps(report, indent=2) + "\n")
        print("Comparison exported; human must inspect MAE/reliability before TEST is unlocked")
        return
    if not args.execute:
        report = dict(
            status="DRY_RUN_NOT_SCORED",
            judge_config=config,
            judge_config_sha256=config_hash,
            dev_plan=plan,
            cost_estimate=await dry_estimate(samples),
            dev_placeholder_note=(
                "DEV estimate uses gold as placeholder only. Real DEV generation + human scores "
                "required; never counted as an evaluation."
            ),
        )
        Path(args.output).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        print(f"Wrote {args.output}; zero inference requests")
        return
    if split == "dev" and not args.samples:
        raise ValueError("Cannot judge placeholder DEV answers; generate real DEV outputs first")
    if split == "dev":
        validate_dev_capture(ROOT, Path(args.samples), samples)
    if split == "test":
        if samples != test_samples():
            raise ValueError("TEST inputs differ from the accepted frozen packet")
        if not args.calibration:
            raise ValueError("TEST blocked until DEV human calibration is reviewed")
        require_calibration(json.loads(Path(args.calibration).read_text()), config_hash)
    human = load_test_human(ROOT) if split == "test" else {}
    from dotenv import dotenv_values

    env = {**dotenv_values(ROOT / ".env"), **os.environ}
    if not args.confirm_quota or env.get("ALLOW_EXTERNAL_JUDGE", "false").lower() != "true":
        raise ValueError("Explicit --confirm-quota and ALLOW_EXTERNAL_JUDGE=true required")
    if env.get("EKA_JUDGE_SYNTHETIC_ACK", "false").lower() != "true":
        raise ValueError("Explicit EKA_JUDGE_SYNTHETIC_ACK=true required")
    if not env.get("EKA_JUDGE_API_KEY"):
        raise ValueError("EKA_JUDGE_API_KEY missing; do not send credentials in chat")
    if min(args.max_requests, args.max_input_units, args.max_output_tokens) <= 0:
        raise ValueError("An explicit positive request/input/output cap is required")
    destination = ROOT / "runs" / args.run_id
    if not args.run_id or Path(args.run_id).name != args.run_id or args.run_id in (".", ".."):
        raise ValueError("New single-directory run_id required")
    destination.parent.mkdir(exist_ok=True)
    destination.mkdir(exist_ok=False)
    quota = QuotaLedger(
        destination / "quota_ledger.json",
        max_requests=args.max_requests,
        max_input_units=args.max_input_units,
        max_output_tokens=args.max_output_tokens,
    )
    import httpx
    from openai import AsyncOpenAI

    http = httpx.AsyncClient(
        transport=GuardedTransport(
            httpx.AsyncHTTPTransport(retries=0),
            quota,
            destination / "judge_traces.jsonl",
            confirmed=args.confirm_quota,
            allowed=True,
        ),
        follow_redirects=False,
        trust_env=False,
        timeout=120,
    )
    client = AsyncOpenAI(
        api_key=env["EKA_JUDGE_API_KEY"],
        base_url=BASE_URL,
        max_retries=0,
        http_client=http,
    )
    llm = judge_llm(client)
    scorers = metrics_for(llm)
    records = [
        dict(
            sample_id=s["sample_id"],
            mode=s.get("mode", s["sample_id"].split(":", 1)[0]),
            metric=name,
            disposition=disposition(s),
            score=None,
            error="NOT_RUN",
            attempts=0,
            completed=False,
        )
        for s in samples
        for name in METRICS
    ]
    provenance = dict(
        judge_config=config,
        judge_config_sha256=config_hash,
        split=split,
        started_at=datetime.now(UTC).isoformat(),
        source_packet_sha256=digest(samples),
        code_commit=subprocess.check_output(
            ["git", "rev-parse", "HEAD"],  # noqa: S607
            cwd=ROOT,
            text=True,
        ).strip(),
        git_dirty=bool(
            subprocess.check_output(
                ["git", "status", "--porcelain"],  # noqa: S607
                cwd=ROOT,
                text=True,
            ).strip()
        ),
    )
    (destination / "manifest.json").write_text(json.dumps(provenance, indent=2))
    try:
        for sample in samples:
            for name, scorer in scorers.items():
                item = next(
                    r
                    for r in records
                    if r["sample_id"] == sample["sample_id"] and r["metric"] == name
                )
                item["error"] = None
                if item["disposition"] == "eligible":
                    for attempt in range(2):
                        item["attempts"] = attempt + 1
                        try:
                            result = await score_metric(scorer, name, sample)
                            value = float(result.value)
                            if not math.isfinite(value) or not 0 <= value <= 1:
                                raise ValueError("Invalid/nonfinite metric result")
                            item["score"], item["error"] = value, None
                            break
                        except Exception as exc:
                            item["error"] = type(exc).__name__
                            # Quota/unknown identity failures are global stops, not parse retries.
                            if isinstance(exc, RuntimeError) or any(
                                a["status"] != "recorded" for a in quota.attempts
                            ):
                                raise
                item["completed"] = True
                with (destination / "scores.jsonl").open("a") as fh:
                    fh.write(json.dumps(item) + "\n")
    finally:
        await client.close()
        summary = dict(
            **provenance,
            finished_at=datetime.now(UTC).isoformat(),
            planned_metric_items=len(records),
            completed_metric_items=sum(r["completed"] for r in records),
            metrics=aggregate(records, human),
            per_mode={
                m: aggregate([r for r in records if r["mode"] == m], human) for m in ("R0", "R3")
            },
            status=(
                "INCOMPLETE"
                if any(not r["completed"] for r in records)
                else "PENDING_DEV_HUMAN_CALIBRATION"
                if split == "dev"
                else "SECONDARY_JUDGE_ONLY"
            ),
            human_review_confirmed=False,
            reviewer=None,
            reviewed_at=None,
        )
        (destination / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (destination / "all_planned_scores.jsonl").write_text(
            "".join(json.dumps(r) + "\n" for r in records)
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=("dev", "test"), default="dev")
    parser.add_argument("--samples")
    parser.add_argument("--output", default=".local/ragas_dry_run.json")
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--confirm-quota", action="store_true")
    parser.add_argument("--run-id")
    parser.add_argument("--calibration")
    parser.add_argument("--compare-run")
    parser.add_argument("--human-scores")
    parser.add_argument("--human-key")
    parser.add_argument("--max-requests", type=int, default=0)
    parser.add_argument("--max-input-units", type=int, default=0)
    parser.add_argument("--max-output-tokens", type=int, default=0)
    try:
        asyncio.run(run(parser.parse_args()))
    except Exception as exc:
        # Provider exceptions can contain raw upstream payloads; keep CLI output redacted.
        print(
            f"Evaluation stopped: {type(exc).__name__}. See redacted status/artifacts.",
            file=sys.stderr,
        )
        raise SystemExit(2) from None


if __name__ == "__main__":
    main()
