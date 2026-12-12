import importlib.util
import json

import pytest


def module():
    assert importlib.util.find_spec("evaluation.ragas_v2.inputs"), "Missing DEV v2 input contract"
    from evaluation.ragas_v2 import inputs

    return inputs


def test_loads_immutable_natural_and_separate_controls(v2_root):
    inputs = module()
    cases = inputs.load_dev(v2_root)
    assert len(cases) == 48
    assert sum(c["cohort"] == "natural_generation" for c in cases) == 24
    assert sum(c["cohort"] == "synthetic_control" for c in cases) == 24
    assert all(c["reference_contexts"] for c in cases if c["reference"])
    assert all("human_C" not in c for c in cases)
    wrong = next(c for c in cases if c["case_id"] == "R0:dev-027")
    assert not inputs.eligibility(wrong, "faithfulness")["eligible"]
    assert inputs.eligibility(wrong, "context_recall")["eligible"]
    assert inputs.eligibility(wrong, "correctness")["eligible"]


def test_rejects_control_reference_or_context_mutation(v2_root, tmp_path):
    inputs = module()
    path = v2_root / "docs/results/ragas/v2/controls.proposed.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    for field, value in [("reference", "invented gold"), ("contexts", ["invented context"])]:
        changed = [dict(row) for row in rows]
        changed[0][field] = value
        candidate = tmp_path / f"{field}.jsonl"
        candidate.write_text("".join(json.dumps(row) + "\n" for row in changed))
        with pytest.raises(ValueError):
            inputs.load_dev(v2_root, candidate)


def test_acl_and_active_version_are_checked(v2_root):
    inputs = module()
    qs = {q["id"]: q for q in inputs.read_rows(v2_root / "data/benchmark/dev/questions.jsonl")}
    cases = inputs.load_dev(v2_root)
    c = next(c for c in cases if c["case_id"] == "R3:dev-001")
    ctx = c["contexts"][0]
    q = dict(qs["dev-001"], principal_fixture="employee_all")
    # Use a principal lacking Engineering regardless of fixture naming.
    with pytest.raises(ValueError, match="ACL"):
        inputs.authorized_contexts(
            v2_root, q, [ctx], principal={"role": "employee", "group_slugs": ["all"]}
        )


def test_unknown_metric_is_not_silently_enabled(v2_root):
    inputs = module()
    c = inputs.load_dev(v2_root)[0]
    with pytest.raises(ValueError, match="metric"):
        inputs.eligibility(c, "answer_accuracy")


def test_principal_fixture_cannot_be_changed_to_expand_acl(v2_root):
    inputs = module()
    path = v2_root / "data/benchmark/principals.json"
    original = path.read_bytes()
    changed = json.loads(original)
    changed["employee_eng"]["role"] = "admin"
    path.write_text(json.dumps(changed))
    try:
        with pytest.raises(ValueError, match="principals"):
            inputs.load_dev(v2_root)
    finally:
        path.write_bytes(original)
