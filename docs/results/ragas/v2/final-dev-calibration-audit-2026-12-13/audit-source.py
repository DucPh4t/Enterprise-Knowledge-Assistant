# ruff: noqa: E402
from __future__ import annotations

import os

os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["ALLOW_EXTERNAL_JUDGE"] = "false"
os.environ["ALLOW_EXTERNAL_LLM"] = "false"
import asyncio
import hashlib
import json
import socket
import sys
from collections import defaultdict
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root))


# All subsequent work is local: fail before any network could be opened.
def no_network(*a, **k):
    raise AssertionError("Final DEV audit is offline only")


socket.create_connection = no_network
socket.socket.connect = no_network
from ragas.llms.base import InstructorBaseRagasLLM
from ragas.metrics.collections import ContextPrecision
from ragas.metrics.collections.context_precision.util import (
    ContextPrecisionInput,
    ContextPrecisionPrompt,
)

from evaluation.ragas_contract import digest, read_rows
from evaluation.ragas_v2.calibration import (
    annotation_maps,
    binary_stats,
    compare_dev,
    natural_human,
    validate_observations,
)
from evaluation.ragas_v2.contracts import METRICS, sha
from evaluation.ragas_v2.inputs import load_dev
from evaluation.ragas_v2.packets import (
    load_packet_rows,
    precision_key,
    preserve_prior_annotations,
    validate_annotations,
)

run = root / "runs/phase7_ragas_v2/phase7_ragas_dev_v2_luna_001"
review = root / "runs/phase7_ragas_v2/luna_post_review_001"
human_path = root / "runs/phase7_ragas_v2/human_review_004/annotations.jsonl"
out = root / ".local/ragas_v2/final_audit"
out.mkdir(parents=True, exist_ok=True)
cases = load_dev(root)
results = json.loads((run / "results.json").read_text())
by = {(r["case_id"], r["metric"]): r for r in results}
traces = read_rows(run / "judge_traces.jsonl")
quota = json.loads((run / "quota_snapshot.json").read_text())
recorded = json.loads((run / "protocol.json").read_text())
report = json.loads(
    (root / "docs/results/ragas/v2/human-review-004/calibration_comparison.json").read_text()
)
annotations = read_rows(human_path)
key = json.loads((review / "key.json").read_text())
validate_observations(cases, results)
audit = validate_annotations(load_packet_rows(review), annotations)
assert audit["fully_reviewed_n"] == 211
preserve_prior_annotations(read_rows(run / "annotations_post_review_pending.jsonl"), annotations)
human, labels, rub, refs = annotation_maps(audit, key, natural_human(root))
labels.update(rubric_approved_cases=sorted(rub), reference_reviewed_cases=sorted(refs))
recomputed = compare_dev(cases, results, human, labels, recorded["protocol_hash"])
for k in [
    "status",
    "metrics",
    "cohorts",
    "pairwise",
    "strata",
    "evidence_diagnostics",
    "source_cases_sha256",
    "rubric_human_review_complete",
    "reference_human_review_complete",
    "reference_claim_human_coverage_complete",
]:
    assert recomputed[k] == report[k], k
bid_by_key = {
    t["precision_key"]: bid
    for bid, v in key.items()
    if v["kind"] == "context_precision"
    for t in v["targets"]
}
annotation_by_id = {r["item_id"]: r for r in annotations}
cursor = 0
cp_rows = []
all_bindings = []
trace_by_event = {}
for case in cases:
    for metric in METRICS:
        result = by[case["case_id"], metric]
        if result["status"] != "valid":
            continue
        assert result["attempts"] == 1
        for index, event in enumerate(result["intermediate"][-1]["events"]):
            tr = traces[cursor]
            cursor += 1
            trace_by_event[case["case_id"], metric, index] = tr
            assert tr["attempt"] == cursor and tr["http_status"] == 200
            assert (
                tr["request"]["model"] == "cx/gpt-6-luna"
                and tr["response"]["model"] == "gpt-6-luna"
            )
            parsed = json.loads(tr["response"]["choices"][0]["message"]["content"])
            assert parsed == event["output"], (case["case_id"], metric, index)
            assert (
                hashlib.sha256(json.dumps(tr["request"], sort_keys=True).encode()).hexdigest()
                == quota["attempts"][cursor - 1]["request_sha256"]
            )
            all_bindings.append(
                dict(
                    case_id=case["case_id"],
                    metric=metric,
                    event=index,
                    trace_attempt=cursor,
                    request_sha256=quota["attempts"][cursor - 1]["request_sha256"],
                )
            )
            if metric != "context_precision":
                continue
            pk = precision_key(case, index)
            truth = labels["context_precision"][pk]
            verdict = event["output"]["verdict"]
            prompt = ContextPrecisionPrompt().to_string(
                ContextPrecisionInput(
                    question=case["question"],
                    context=case["contexts"][index],
                    answer=case["reference"],
                )
            )
            user_prompts = [m["content"] for m in tr["request"]["messages"] if m["role"] == "user"]
            assert user_prompts == [prompt]
            cp_rows.append(
                dict(
                    occurrence_id=f"{case['case_id']}:rank{index + 1}",
                    blind_id=bid_by_key[pk],
                    precision_key=pk,
                    case_id=case["case_id"],
                    cohort=case["cohort"],
                    family=case["family"],
                    language=case["language"],
                    dev_partition=case["dev_partition"],
                    mutation=case.get("mutation"),
                    rank=index + 1,
                    question=case["question"],
                    reference=case["reference"],
                    context=case["contexts"][index],
                    principal=case["principal"],
                    as_of=case["evaluation_as_of"],
                    human_label=truth,
                    judge_verdict=verdict,
                    judge_reason=event["output"]["reason"],
                    disagreement=truth != verdict,
                    request_payload=tr["request"],
                    request_sha256=quota["attempts"][cursor - 1]["request_sha256"],
                    native_prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(),
                    trace_attempt=cursor,
                    response_id=tr["response"]["id"],
                    response_created=tr["response"]["created"],
                    response_model=tr["response"]["model"],
                    usage=tr["response"]["usage"],
                )
            )
assert cursor == len(traces) == 385 and len(cp_rows) == 110


def stats(rows):
    s = binary_stats([r["human_label"] for r in rows], [r["judge_verdict"] for r in rows])
    tn, fp = s["confusion"][0]
    fn, tp = s["confusion"][1]
    s.update(TN=tn, FP=fp, FN=fn, TP=tp)
    return s


def dedup(rows, ignore_label=False):
    groups = defaultdict(list)
    for r in rows:
        pk = r["precision_key"]
        if ignore_label:
            import re

            pk = digest(
                [
                    r["question"],
                    r["reference"],
                    re.sub(r"^\[S\d+\] ", "", r["context"]),
                    r["principal"],
                    r["as_of"],
                ]
            )
        groups[pk].append(r)
    conflicts = [
        dict(
            key=k,
            occurrences=[x["occurrence_id"] for x in rr],
            blind_ids=sorted({x["blind_id"] for x in rr}),
            predictions=[x["judge_verdict"] for x in rr],
        )
        for k, rr in groups.items()
        if len({r["judge_verdict"] for r in rr}) != 1
    ]
    assert all(len({x["human_label"] for x in rr}) == 1 for rr in groups.values()), (
        "Human label conflict"
    )
    resolved = [rr[0] for rr in groups.values() if len({r["judge_verdict"] for r in rr}) == 1]
    return dict(
        unique_keys=len(groups),
        conflicting_keys=len(conflicts),
        conflicts=conflicts,
        scored_keys=len(resolved),
        statistics=stats(resolved),
    ), resolved


stats_by = {}
for cohort in ["natural_generation", "synthetic_control", "pooled"]:
    rows = [r for r in cp_rows if cohort == "pooled" or r["cohort"] == cohort]
    dd, _ = dedup(rows)
    stats_by[cohort] = dict(
        occurrences=len(rows), occurrence_weighted=stats(rows), frozen_unique_key=dd
    )
    for a, b in [("agreement", "agreement"), ("f1", "f1"), ("macro_f1", "macro_f1")]:
        original = (
            report["metrics"]["context_precision"]
            if cohort == "pooled"
            else report["cohorts"][cohort]["context_precision"]
        )["comparison"][b]
        assert abs(dd["statistics"][a] - original) < 1e-12
semantic, _ = dedup(cp_rows, True)


# Replay only DEV recorded verdicts through the unchanged native implementation.
class Replay(InstructorBaseRagasLLM):
    def __init__(self, expected):
        self.expected = expected
        self.index = 0

    def generate(self, *a):
        raise AssertionError("async only")

    async def agenerate(self, prompt, response_model):
        row = self.expected[self.index]
        self.index += 1
        assert [
            m["content"] for m in row["request_payload"]["messages"] if m["role"] == "user"
        ] == [prompt]
        return response_model(verdict=row["judge_verdict"], reason=row["judge_reason"])


replay = []


async def replay_all():
    for case in cases:
        result = by[case["case_id"], "context_precision"]
        if result["status"] != "valid":
            continue
        rows = [r for r in cp_rows if r["case_id"] == case["case_id"]]
        llm = Replay(rows)
        metric = ContextPrecision(llm=llm)
        score = await metric.ascore(
            user_input=case["question"],
            reference=case["reference"],
            retrieved_contexts=case["contexts"],
        )
        assert llm.index == len(rows)
        # Independent AP formulation, equivalent to native epsilon denominator.
        vv = [r["judge_verdict"] for r in rows]
        human_vv = [r["human_label"] for r in rows]

        def ap(v):
            return sum(sum(v[: i + 1]) / (i + 1) for i, x in enumerate(v) if x) / (sum(v) + 1e-10)

        assert abs(score.value - result["value"]) < 1e-12 and abs(ap(vv) - score.value) < 1e-12
        replay.append(
            dict(
                case_id=case["case_id"],
                cohort=case["cohort"],
                mutation=case.get("mutation"),
                verdicts=vv,
                human_verdicts=human_vv,
                native_recorded=result["value"],
                native_replay=float(score.value),
                independent_AP=ap(vv),
                human_AP=ap(human_vv),
                absolute_AP_error=abs(ap(human_vv) - float(score.value)),
                noise_fraction=sum(not x for x in vv) / len(vv),
            )
        )


asyncio.run(replay_all())
assert len(replay) == 22
conflict = [r for r in cp_rows if r["blind_id"] == "B2-CP-036"]
assert len(conflict) == 2
comparisons = dict(
    payload_equal=conflict[0]["request_payload"] == conflict[1]["request_payload"],
    request_sha_equal=conflict[0]["request_sha256"] == conflict[1]["request_sha256"],
    native_prompt_sha_equal=conflict[0]["native_prompt_sha256"]
    == conflict[1]["native_prompt_sha256"],
    question_equal=conflict[0]["question"] == conflict[1]["question"],
    reference_equal=conflict[0]["reference"] == conflict[1]["reference"],
    context_equal=conflict[0]["context"] == conflict[1]["context"],
    rank=[r["rank"] for r in conflict],
    judge_verdict=[r["judge_verdict"] for r in conflict],
    settings={k: v for k, v in conflict[0]["request_payload"].items() if k != "messages"},
)
for p, h in recorded["config"]["code"].items():
    assert sha(root / p) == h, p
native_root = root / "evaluation/judge/.venv/lib/python3.12/site-packages/ragas/metrics/collections"
for p, h in recorded["config"]["native_sources"].items():
    assert sha(native_root / p) == h, p
output = dict(
    offline_only=True,
    new_API_requests=0,
    test_metric_executions=0,
    original_report_recomputed_exactly=True,
    annotation_validation=dict(
        planned=audit["planned_n"],
        confirmed=audit["fully_reviewed_n"],
        by_kind=audit["reviewed_by_kind"],
        optional_ungraded=audit["unreviewed_n"],
    ),
    trace_binding_calls=len(all_bindings),
    CP_occurrences=cp_rows,
    CP_stats=stats_by,
    semantic_label_stripped_dedup_diagnostic=semantic,
    disagreement_occurrences=[r for r in cp_rows if r["disagreement"]],
    conflict_036=dict(exact_comparisons=comparisons, occurrences=conflict),
    DEV_native_replay=replay,
    all_22_native_scores_reproduced=True,
    protected_protocol_sources_match=True,
)
(out / "audit-data.json").write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
(out / "trace-bindings.json").write_text(json.dumps(all_bindings, indent=2) + "\n")
# Compact full90 human-label catalogue, to read/review without judge output.
catalogue = []
for r in sorted(
    [r for r in annotations if r["kind"] == "context_precision"], key=lambda x: x["item_id"]
):
    p = r["payload"]
    text = p["context"]
    catalogue.append(
        f"\n{r['item_id']} HUMAN={r['grade']['useful']}\n"
        f"Q: {p['question']}\nREF: {p['reference']}\n{text}\n"
    )
(out / "human-context-catalogue.txt").write_text("".join(catalogue))
print(
    json.dumps(
        dict(
            CP_stats=stats_by,
            semantic_diagnostic={k: v for k, v in semantic.items() if k != "conflicts"},
            disagreements=[
                dict(
                    occurrence=r["occurrence_id"],
                    blind_id=r["blind_id"],
                    human=r["human_label"],
                    judge=r["judge_verdict"],
                    reason=r["judge_reason"],
                )
                for r in cp_rows
                if r["disagreement"]
            ],
            conflict_comparisons=comparisons,
            native_replays=len(replay),
        ),
        ensure_ascii=False,
        indent=2,
    )
)
