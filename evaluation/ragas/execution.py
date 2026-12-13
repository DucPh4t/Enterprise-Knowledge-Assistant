"""Three-metric execution primitives; all transport and native schemas reuse calibrated code."""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

from evaluation.ragas.calibration import validate_observations
from evaluation.ragas.contracts import GlobalStopError, atomic_json, sha
from evaluation.ragas.data import digest, read_rows
from evaluation.ragas.engine import execute_pending
from evaluation.ragas.inputs import eligibility
from evaluation.ragas.state import RunState

from .contracts import METRICS


def validate_plan_metrics(metrics):
    if list(metrics) != list(METRICS):
        raise GlobalStopError("Official TEST supports only calibrated C/F/CR")


class TestRunState(RunState):
    """Accidental checkpoint/trace corruption stops resume, rather than redispatching."""

    __test__ = False

    def __init__(self, directory, config_hash):
        # Check under the same lease acquired by RunState, before it uses cached results.
        self.directory = Path(directory)
        if (
            self.directory.exists()
            and not (self.directory / "checkpoint.json").exists()
            and any(p.name != "run.lock" for p in self.directory.iterdir())
        ):
            raise GlobalStopError("Missing original TEST checkpoint; cannot restart quota scope")
        super().__init__(self.directory, config_hash)
        try:
            seal = json.loads((self.directory / "checkpoint-integrity.json").read_text())
            actual = self._integrity()
            if seal != actual:
                raise GlobalStopError("TEST checkpoint/trace integrity changed; audit required")
        except BaseException:
            self.close()
            raise

    def _integrity(self):
        trace = self.directory / "judge_traces.jsonl"
        return {
            "checkpoint_sha256": sha(self.path),
            "trace_sha256": sha(trace) if trace.exists() else None,
        }

    def save(self):
        super().save()
        atomic_json(self.directory / "checkpoint-integrity.json", self._integrity())


def validate_checkpoint(cases, store):
    rows = list(store.results.values())
    if any(r.get("metric") not in METRICS for r in rows):
        raise GlobalStopError("Excluded TEST metric in checkpoint")
    validate_observations(cases, rows)
    if any(key != digest([r["case_id"], r["metric"]]) for key, r in store.results.items()):
        raise GlobalStopError("Checkpoint result key mismatch")


async def execute_official(cases, store, llm, quota):
    validate_checkpoint(cases, store)
    results = await execute_pending(cases, METRICS, store, llm, None, quota)
    validate_checkpoint(cases, store)
    return results


def summarize(cases, observations):
    validate_observations(cases, observations)
    if any(r["metric"] not in METRICS for r in observations):
        raise GlobalStopError("Excluded TEST metric in results")
    results = {(r["case_id"], r["metric"]): r for r in observations}
    output = {}
    for metric in METRICS:
        output[metric] = {}
        for mode in ("R0", "R3"):
            selected = [c for c in cases if c["mode"] == mode]
            eligible = [c for c in selected if eligibility(c, metric)["eligible"]]
            rows = [
                results[c["case_id"], metric] for c in selected if (c["case_id"], metric) in results
            ]
            valid = [r for r in rows if r["status"] == "valid"]
            invalid = [r for r in rows if r["status"] == "invalid"]
            rate = len(invalid) / len(eligible) if eligible else None
            complete = len(rows) == len(selected)
            output[metric][mode] = {
                "planned_n": len(selected),
                "eligible_n": len(eligible),
                "completed_n": len(rows),
                "valid_n": len(valid),
                "invalid_n": len(invalid),
                "noncomparable_n": sum(r["status"] == "noncomparable" for r in rows),
                "noncomparable_reasons": dict(
                    Counter(r.get("reason") for r in rows if r["status"] == "noncomparable")
                ),
                "uncompleted_n": len(selected) - len(rows),
                "invalid_rate": rate,
                "conditional_mean": sum(r["value"] for r in valid) / len(valid) if valid else None,
                "status": "INCOMPLETE"
                if not complete
                else "UNRELIABLE"
                if rate is None or rate > 0.10
                else "TECHNICALLY_VALID",
            }
    return output


def verify_trace_ledger(directory, quota, traces=None):
    if traces is None:
        path = directory / "judge_traces.jsonl"
        traces = read_rows(path) if path.exists() else []
    if len(traces) != len(quota.attempts):
        raise GlobalStopError("TEST trace/ledger accounting coverage mismatch")
    inputs = outputs = 0
    for index, (trace, attempt) in enumerate(zip(traces, quota.attempts, strict=True), 1):
        response = trace.get("response") or {}
        request = trace["request"]
        usage = response.get("usage", {})
        if (
            attempt["status"] != "recorded"
            or trace["attempt"] != index
            or request["model"] != "cx/gpt-6-luna"
            or response.get("model") not in ("cx/gpt-6-luna", "gpt-6-luna")
            or usage != attempt.get("usage")
            or hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()
            != attempt["request_sha256"]
            or len(json.dumps(request, ensure_ascii=False).encode()) != attempt["reserved_input"]
        ):
            raise GlobalStopError("TEST trace/identity/accounting mismatch")
        inputs += max(attempt["reserved_input"], usage["prompt_tokens"])
        outputs += usage["completion_tokens"] + (usage.get("completion_tokens_details") or {}).get(
            "reasoning_tokens", 0
        )
    if inputs != quota.input_units or outputs != quota.output_units:
        raise GlobalStopError("Cumulative TEST accounting changed; cannot reset quota")
