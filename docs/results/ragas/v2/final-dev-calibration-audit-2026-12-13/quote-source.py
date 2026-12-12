# ruff: noqa: E402
from __future__ import annotations

import os

os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["ALLOW_EXTERNAL_JUDGE"] = "false"
os.environ["ALLOW_EXTERNAL_LLM"] = "false"
import copy
import json
import math
import socket
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path.cwd()
sys.path.insert(0, str(root))
out = root / ".local/ragas_v2/final_audit"
out.mkdir(parents=True, exist_ok=True)


def blocked(*a, **k):
    raise AssertionError("Offline quote: no network or TEST scoring allowed")


socket.create_connection = blocked
socket.socket.connect = blocked
# Any accidental metric evaluation is forbidden; only prompt .to_string is used.
import ragas.metrics.collections as collections

from evaluation.ragas_contract import digest, disposition, read_rows, test_samples
from evaluation.ragas_v2.contracts import sha
from evaluation.ragas_v2.inputs import _allowed
from evaluation.research_ragas_v2 import enrich, metric_prompts

for name in [
    "Faithfulness",
    "ContextPrecision",
    "ContextRecall",
    "InstanceSpecificRubrics",
    "AnswerRelevancy",
]:
    getattr(collections, name).ascore = blocked
raw = test_samples(root)
questions = {q["id"]: q for q in read_rows(root / "data/benchmark/test/questions.jsonl")}
rows = enrich(raw, questions)
manifest = read_rows(root / "data/synthetic/generated/manifest.jsonl")
principals = json.loads((root / "data/benchmark/principals.json").read_text())
for row in rows:
    q = questions[row["question_id"]]
    assert (
        row["question"] == q["question"]
        and row["reference"] == q["gold_answer"]
        and row["expected_policy"] == q["expected_policy"]
    )
    refs = []
    for e in q["gold_evidence"]:
        m = next(
            m
            for m in manifest
            if m["fixture_id"] == e["fixture_id"] and m["version"] == e["version"]
        )
        _allowed(m, q, principals[q["principal_fixture"]], manifest)
        refs.append(
            json.dumps(
                {
                    **e,
                    "title": m["title"],
                    "effective_from": m["effective_from"],
                    "source_content_sha256": m["sha256"],
                },
                ensure_ascii=False,
                sort_keys=True,
            )
        )
    row["reference_contexts"] = refs
bindings = json.loads((out / "trace-bindings.json").read_text())
traces = read_rows(root / "runs/phase7_ragas_v2/phase7_ragas_dev_v2_luna_001/judge_traces.jsonl")
templates = {}
for b, tr in zip(bindings, traces, strict=True):
    templates.setdefault((b["metric"], b["event"]), tr["request"])
lookup = dict(
    faithfulness="faithfulness",
    context_recall="context_recall",
    correctness="rubric_correctness",
    answer_relevancy="answer_relevancy",
    context_precision="context_precision",
)
quotes = {}
for metric, research_name in lookup.items():
    eligible = []
    for row in rows:
        if row["answer_status"] == "error":
            continue
        if metric == "correctness":
            yes = True
        elif metric in ["context_recall", "context_precision"]:
            yes = bool(row["reference"])
        else:
            yes = disposition(row) == "eligible"
        if yes:
            eligible.append(row)
    sizes = []
    characters = 0
    input_prompt_bytes = 0
    prompt_hashes = []
    for row in eligible:
        prompts = metric_prompts(row, research_name)
        for i, prompt in enumerate(prompts):
            template_index = i if metric in ["faithfulness", "answer_relevancy"] else 0
            payload = copy.deepcopy(templates[metric, template_index])
            assert payload["model"] == "cx/gpt-6-luna"
            assert sum(m["role"] == "user" for m in payload["messages"]) == 1
            for m in payload["messages"]:
                if m["role"] == "user":
                    m["content"] = prompt
            sizes.append(len(json.dumps(payload, ensure_ascii=False).encode()))
            characters += len(prompt)
            input_prompt_bytes += len(prompt.encode())
            prompt_hashes.append(digest(prompt))
    calls = len(sizes)
    caps = math.ceil(sum(sizes) * 2 * 1.15 / 100000) * 100000
    quotes[metric] = dict(
        planned_rows=120,
        eligible_rows=len(eligible),
        noncomparable_rows=120 - len(eligible),
        eligible_by_mode=dict(Counter(r["mode"] for r in eligible)),
        initial_requests=calls,
        max_requests_one_metric_retry=2 * calls,
        serialized_payload_input_units_initial=sum(sizes),
        input_cap_two_attempts_plus15pct_rounded100k=caps,
        output_cap_two_attempts=2 * calls * 2048,
        local_embedding_texts_initial=len(eligible) * 4 if metric == "answer_relevancy" else 0,
        rough_native_prompt_tokens_chars4_to_chars2=[
            math.ceil(characters / 4),
            math.ceil(characters / 2),
        ],
        native_prompt_utf8_bytes=input_prompt_bytes,
        serialized_prompt_list_sha256=digest(prompt_hashes),
    )
profiles = {}
for profile, metrics in [
    ("official_recommended", ["faithfulness", "context_recall", "correctness"]),
    (
        "official_plus_optional_AR_diagnostic",
        ["faithfulness", "context_recall", "correctness", "answer_relevancy"],
    ),
]:
    s = sum(quotes[m]["serialized_payload_input_units_initial"] for m in metrics)
    calls = sum(quotes[m]["initial_requests"] for m in metrics)
    profiles[profile] = dict(
        metrics=metrics,
        initial_requests=calls,
        max_requests=2 * calls,
        serialized_payload_input_units_initial=s,
        input_cap_two_attempts_plus15pct_rounded100k=math.ceil(s * 2 * 1.15 / 100000) * 100000,
        output_cap_two_attempts=2 * calls * 2048,
        rough_native_prompt_tokens_chars4_to_chars2=[
            sum(quotes[m]["rough_native_prompt_tokens_chars4_to_chars2"][i] for m in metrics)
            for i in (0, 1)
        ],
        new_generation_calls=0,
        remote_embedding_calls=0,
        usd_cost=None,
    )
# DEV observations are contextual planning evidence only, not used to change TEST quality criteria.
usage_by = defaultdict(lambda: dict(calls=0, input_units=0, prompt_tokens=0, output_units=0))
for b, tr in zip(bindings, traces, strict=True):
    d = usage_by[b["metric"]]
    u = tr["response"]["usage"]
    d["calls"] += 1
    d["input_units"] += max(
        len(json.dumps(tr["request"], ensure_ascii=False).encode()), u["prompt_tokens"]
    )
    d["prompt_tokens"] += u["prompt_tokens"]
    d["output_units"] += u["completion_tokens"] + u.get("completion_tokens_details", {}).get(
        "reasoning_tokens", 0
    )
quote = dict(
    status="COST_ONLY_PROPOSAL_NOT_TEST_EXECUTION_OR_APPROVAL",
    judge_model="cx/gpt-6-luna",
    judge_provider="codex",
    auth_type="oauth",
    planned_outputs=120,
    outputs_by_mode=dict(Counter(r["mode"] for r in rows)),
    disposition_by_mode={
        mode: dict(Counter(disposition(r) for r in rows if r["mode"] == mode))
        for mode in ["R0", "R3"]
    },
    per_metric=quotes,
    profiles=profiles,
    DEV_usage_planning_context=dict(usage_by),
    TEST_metric_ascore_calls=0,
    new_provider_requests=0,
    thresholds_changed=False,
    assumptions=[
        "Actual Luna Instructor envelopes and native prompt serialization are reused. "
        "Reference evidence includes title, effective date and source hash, as in DEV.",
        "Faithfulness NLI claims use the captured answer as a serialization placeholder. "
        "These are not predicted TEST statements; actual decomposition length is unknown.",
        "Input caps allow two attempts plus 15% headroom, rounded up to 100k. "
        "Provider tokenization and reasoning may vary. Cap exhaustion stops execution.",
        "Each dispatch reserves 2048 output units. Completion plus separately reported "
        "reasoning is reconciled conservatively.",
        "OAuth USD/credits conversion is unknown; no paid fallback. TEST needs its own "
        "approval and scope, and cannot reuse remaining DEV authorization.",
        "AR is an optional diagnostic requiring separate opt-in and budget. "
        "CP is inventory only and excluded from both proposed execution profiles.",
    ],
    source_hashes={
        str(p.relative_to(root)): sha(p)
        for p in [
            root / "runs/phase7_offline_analysis/blind_single_turn_rubric_v4.jsonl",
            root / "runs/phase7_offline_analysis/blind_single_turn_key_v4.json",
            root / "data/benchmark/test/questions.jsonl",
            root / "data/benchmark/benchmark.lock.json",
            root / "data/synthetic/corpus.lock.json",
            root / "data/synthetic/generated/manifest.jsonl",
        ]
    },
)
dev_policies = sorted(
    {
        row["expected_policy"]
        for row in read_rows(root / "runs/phase7_ragas_dev_generation_v1/ragas_samples.jsonl")
    }
)
test_policies = sorted({row["expected_policy"] for row in rows})
assert not set(test_policies) - set(dev_policies)
quote["expected_policy_variants_checked"] = dict(
    DEV=dev_policies,
    TEST=test_policies,
    new_variant_count=len(set(test_policies) - set(dev_policies)),
)
(out / "test-quote.json").write_text(json.dumps(quote, ensure_ascii=False, indent=2) + "\n")
print(
    json.dumps(
        dict(
            dispositions=quote["disposition_by_mode"],
            per_metric={
                m: {
                    k: v
                    for k, v in r.items()
                    if k
                    not in [
                        "serialized_prompt_list_sha256",
                        "rough_native_prompt_tokens_chars4_to_chars2",
                        "native_prompt_utf8_bytes",
                    ]
                }
                for m, r in quotes.items()
            },
            profiles=profiles,
        ),
        ensure_ascii=False,
        indent=2,
    )
)
