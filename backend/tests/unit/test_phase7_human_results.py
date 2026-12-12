"""Offline human-result contracts: completeness, pairing, N/A and propagation."""

from __future__ import annotations

import copy
import importlib
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))


def module():
    assert (ROOT / "evaluation/summarize_human_review.py").is_file(), "aggregator missing"
    return importlib.import_module("evaluation.summarize_human_review")


def row(**changes):
    value = dict(
        answer_status="answered",
        expected_policy="answer",
        reviewer="user",
        reviewed_at="2026-12-12T12:21:25+07:00",
        answer_correctness=2,
        faithfulness=2,
        citation_support=2,
        policy_adherence=1,
        conversation_id="c1",
        turn_index=1,
        blind_id="b1",
        notes=None,
    )
    value.update(changes)
    return value


def test_normalized_scores_na_and_all_planned_strict_success():
    result = module().aggregate_rows(
        [
            row(),
            row(answer_correctness=1, faithfulness=1, citation_support=1),
            row(
                expected_policy="abstain",
                answer_status="insufficient_evidence",
                faithfulness="N/A",
                citation_support="N/A",
            ),
            row(
                answer_status="error",
                answer_correctness=0,
                faithfulness=0,
                citation_support=0,
                policy_adherence=0,
            ),
        ]
    )
    assert result["normalized_conditional_means"] == {
        "answer_correctness": 0.625,
        "faithfulness": 0.5,
        "citation_support": 0.5,
        "policy_adherence": 0.75,
    }
    assert result["planned_n"] == 4
    assert result["completed_n"] == 3
    assert result["infra_failed_n"] == 1
    assert result["metric_denominators"]["faithfulness"] == 3
    assert result["na_counts"]["faithfulness"] == 1
    assert result["strict_success"] == {"numerator": 2, "denominator": 4, "rate": 0.5}


@pytest.mark.parametrize(
    "changes", [{"faithfulness": None}, {"reviewer": None}, {"faithfulness": "N/A"}]
)
def test_partial_or_illegitimate_na_blocks_aggregation(changes):
    with pytest.raises(ValueError):
        module().aggregate_rows([row(**changes)])


def test_propagation_conditions_on_previous_turn_and_reports_recovery():
    rows = [
        row(turn_index=1, answer_correctness=1),
        row(turn_index=2),
        row(turn_index=3, answer_correctness=1),
    ]
    out = module().failure_propagation(rows)
    assert out["strict_quality"]["numerator"] == 0
    assert out["strict_quality"]["conditional_denominator"] == 1
    assert out["strict_quality"]["recovery_count"] == 1
    assert out["strict_quality"]["rate"] == 0
    assert out["strict_quality"]["recovery_examples"][0]["to_turn"] == 2
    zero = module().failure_propagation([row(turn_index=i) for i in (1, 2, 3)])
    assert zero["strict_quality"]["rate"] is None
    assert zero["strict_quality"]["conditional_denominator"] == 0


def test_strict_failure_includes_partial_support_but_correctness_sensitivity_does_not():
    rows = [row(turn_index=1, faithfulness=1), row(turn_index=2, faithfulness=1), row(turn_index=3)]
    out = module().failure_propagation(rows)
    assert out["strict_quality"]["numerator"] == 1
    assert out["strict_quality"]["conditional_denominator"] == 2
    assert out["correctness_only"]["conditional_denominator"] == 0


def test_bootstrap_aligns_ids_independent_of_order_and_counts_na():
    a = [
        dict(pair_id="q1", cluster_id="f1", value=1),
        dict(pair_id="q2", cluster_id="f2", value=0.5),
        dict(pair_id="q3", cluster_id="f2", value=None),
    ]
    b = [
        dict(pair_id="q3", cluster_id="f2", value=1),
        dict(pair_id="q2", cluster_id="f2", value=0),
        dict(pair_id="q1", cluster_id="f1", value=0.5),
    ]
    first = module().paired_bootstrap(a, b)
    assert first == module().paired_bootstrap(a, list(reversed(b)))
    assert first["mean_diff"] == 0.5
    assert first["ci95_low"] == first["ci95_high"] == 0.5
    assert first["paired_n"] == 2
    assert first["planned_pairs"] == 3
    assert first["excluded_na_pairs"] == 1
    assert first["r3_na_n"] == 1
    assert first["r0_na_n"] == 0
    assert first["n_clusters"] == 2


def test_bootstrap_rejects_unmatched_duplicate_or_mismatched_cluster_pairs():
    a = [dict(pair_id="q1", cluster_id="f1", value=1)]
    for b in (
        [dict(pair_id="q2", cluster_id="f1", value=1)],
        a + a,
        [dict(pair_id="q1", cluster_id="f2", value=1)],
    ):
        with pytest.raises(ValueError):
            module().paired_bootstrap(a, b)


def test_bootstrap_resamples_whole_clusters_and_weights_items():
    # Four co-clustered positive differences and one independent negative difference.
    a = [
        dict(pair_id=f"q{i}", cluster_id="f1" if i < 4 else "f2", value=1 if i < 4 else 0)
        for i in range(5)
    ]
    b = [
        dict(pair_id=f"q{i}", cluster_id="f1" if i < 4 else "f2", value=0 if i < 4 else 1)
        for i in range(5)
    ]
    result = module().paired_bootstrap(a, b)
    assert result["mean_diff"] == 0.6
    assert result["ci95_low"] == -1
    assert result["ci95_high"] == 1
    empty = module().paired_bootstrap([dict(a[0], value=None)], [b[0]])
    assert empty["mean_diff"] is None
    assert empty["ci95_low"] is None
    assert empty["paired_n"] == 0


def test_packet_validation_blocks_changed_content_event_mismatch_and_nonbijective_keys():
    original = row(
        question="original",
        answer_correctness=None,
        faithfulness=None,
        citation_support=None,
        policy_adherence=None,
        reviewer=None,
        reviewed_at=None,
    )
    scored = row(question="original")
    key = [dict(blind_id="b1", question_id="q1", mode="R0")]
    event = [
        dict(
            source_sha256="abc",
            event="human_scores_confirmed",
            reviewer="user",
            recorded_at=scored["reviewed_at"],
            scores=[
                dict(
                    blind_id="b1",
                    **{
                        k: scored[k]
                        for k in (
                            "answer_correctness",
                            "faithfulness",
                            "citation_support",
                            "policy_adherence",
                        )
                    },
                )
            ],
        )
    ]
    args = ([scored], [original], key, event)
    valid = module().validate_packet(*args, source_sha256="abc", multi_turn=False)
    assert valid[0]["question_id"] == "q1"
    changed_grade = copy.deepcopy(event)
    changed_grade[0]["scores"][0]["answer_correctness"] = 0
    for index, changed in [
        (0, [dict(scored, question="changed")]),
        (2, key + key),
        (2, []),
        (3, [dict(event[0], scores=[])]),
        (3, changed_grade),
        (3, [dict(event[0], source_sha256="different")]),
    ]:
        bad = copy.deepcopy(list(args))
        bad[index] = changed
        with pytest.raises(ValueError):
            module().validate_packet(*bad, source_sha256="abc", multi_turn=False)


def test_real_scored_inputs_preserve_ratings_and_expected_mode_denominators(tmp_path):
    """A clean checkout must reproduce the report from the committed bundle alone."""
    import shutil
    import tarfile

    shutil.copytree(ROOT / "data/benchmark", tmp_path / "data/benchmark")
    with tarfile.open(ROOT / "docs/results/phase7-review-bundle.tar.gz") as archive:
        members = [m for m in archive.getmembers() if m.name.startswith("runs/phase7")]
        archive.extractall(tmp_path, members=members, filter="data")
    result = module().build_summary(tmp_path)
    assert result["single_turn"]["R0"]["planned_n"] == 60
    assert result["single_turn"]["R3"]["planned_n"] == 60
    for mode in ("R0", "R3"):
        mt = result["multi_turn"][mode]
        assert mt["all_turns"]["planned_n"] == 45
        assert mt["followups"]["planned_n"] == 30
        assert mt["conversations"]["denominator"] == 15
    special = result["rating_preservation"]["BLIND-MT-003.3"]
    assert special == dict(
        answer_correctness=1, faithfulness=1, citation_support=1, policy_adherence=1
    )
