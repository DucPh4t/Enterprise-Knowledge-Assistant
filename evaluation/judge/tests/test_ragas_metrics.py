import asyncio

import pytest
from evaluation.judge.tests.helpers import ScriptedLLM


def test_three_metrics_preserve_native_context_and_reference_scopes(official_root):
    from evaluation.ragas.inputs import load_dev
    from evaluation.ragas.metrics import score_case

    case = load_dev(official_root)[0]
    for metric in ("faithfulness", "context_recall", "correctness"):
        llm = ScriptedLLM()
        r = asyncio.run(score_case(case, metric, llm, None))
        assert r["status"] == "valid" and r["attempts"] == 1
        if metric == "faithfulness":
            assert case["reference_contexts"][0] not in llm.prompts[-1]
        if metric == "correctness":
            assert '"reference_contexts"' in llm.prompts[-1] and r["value"] == 0.5


@pytest.mark.parametrize("bad", [2, True, "1", -1])
def test_binary_schema_is_strict_before_coercion_with_one_retry(official_root, bad):
    from evaluation.ragas.inputs import load_dev
    from evaluation.ragas.metrics import score_case

    class Bad(ScriptedLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            return response_model(
                classifications=[{"statement": "unit", "reason": "unit", "attributed": bad}]
            )

    llm = Bad()
    r = asyncio.run(score_case(load_dev(official_root)[0], "context_recall", llm, None))
    assert r["status"] == "invalid" and r["value"] is None and len(llm.prompts) == 2


@pytest.mark.parametrize("metric", ["faithfulness", "context_recall"])
def test_empty_extraction_is_invalid_not_quality_zero(official_root, metric):
    from evaluation.ragas.inputs import load_dev
    from evaluation.ragas.metrics import score_case

    r = asyncio.run(score_case(load_dev(official_root)[0], metric, ScriptedLLM(empty=True), None))
    assert r["status"] == "invalid" and r["attempts"] == 2 and r["value"] is None


@pytest.mark.parametrize(
    "metric",
    ["context_precision", "answer_relevancy", "answer_accuracy", "factual_correctness"],
)
def test_excluded_metrics_never_reach_judge(official_root, metric):
    from evaluation.ragas.inputs import load_dev
    from evaluation.ragas.metrics import score_case

    llm = ScriptedLLM()
    with pytest.raises(ValueError):
        asyncio.run(score_case(load_dev(official_root)[0], metric, llm, None))
    assert not llm.prompts
