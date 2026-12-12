import asyncio
import importlib

import pytest

from evaluation.research_ragas_v2 import ResearchLLM, ToyEmbeddings


def module():
    return importlib.import_module("evaluation.ragas_v2.metrics")


def test_five_metrics_and_scope_separation(v2_root):
    from evaluation.ragas_v2.contracts import METRICS
    from evaluation.ragas_v2.inputs import load_dev

    m = module()
    case = load_dev(v2_root)[0]

    async def check():
        for metric in METRICS:
            llm = ResearchLLM()
            result = await m.score_case(case, metric, llm, ToyEmbeddings())
            assert result["status"] == "valid", result
            assert result["completed"] and result["attempts"] == 1
            if metric == "faithfulness":
                assert case["reference_contexts"][0] not in llm.prompts[-1]
            if metric == "correctness":
                assert '"reference_contexts"' in llm.prompts[-1]
                assert result["value"] == 0.5

    asyncio.run(check())


@pytest.mark.parametrize("bad", [2, True, "1", -1])
def test_rejects_binary_before_coercion_and_does_only_one_metric_retry(v2_root, bad):
    from evaluation.ragas_v2.inputs import load_dev

    m = module()

    class Bad(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            return response_model(verdict=bad, reason="bad binary")

    result = asyncio.run(m.score_case(load_dev(v2_root)[0], "context_precision", Bad(), None))
    assert result["status"] == "invalid" and result["attempts"] == 2
    assert result["value"] is None


def test_global_stop_and_cancel_are_not_retried(v2_root):
    from evaluation.ragas_v2.contracts import GlobalStopError
    from evaluation.ragas_v2.inputs import load_dev

    m = module()

    class Stop(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise GlobalStopError("Unknown usage")

    llm = Stop()
    with pytest.raises(GlobalStopError):
        asyncio.run(m.score_case(load_dev(v2_root)[0], "faithfulness", llm, None))
    assert len(llm.prompts) == 1


def test_no_answer_accuracy_and_wrong_refusal_is_not_faithfulness_zero(v2_root):
    from evaluation.ragas_v2.inputs import load_dev

    m = module()
    case = next(c for c in load_dev(v2_root) if c["case_id"] == "R0:dev-027")
    result = asyncio.run(m.score_case(case, "faithfulness", ResearchLLM(), None))
    assert result["status"] == "noncomparable" and result["value"] is None
    assert result["reason"] == "incorrect_abstention"
    with pytest.raises(ValueError):
        asyncio.run(m.score_case(case, "answer_accuracy", ResearchLLM(), None))


def test_negative_relevancy_cosine_is_preserved(v2_root):
    from evaluation.ragas_v2.inputs import load_dev

    m = module()

    class Opposite(ToyEmbeddings):
        async def aembed_texts(self, texts, **kwargs):
            return [[-1.0, 0.0] for _ in texts]

    result = asyncio.run(
        m.score_case(load_dev(v2_root)[0], "answer_relevancy", ResearchLLM(), Opposite())
    )
    assert result["status"] == "valid" and result["value"] == -1


def test_empty_relevancy_collects_all_three_and_preserves_native_zero(v2_root):
    from evaluation.ragas_v2.inputs import load_dev

    m = module()

    class Empty(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            return response_model(question="", noncommittal=1)

    llm = Empty()
    result = asyncio.run(
        m.score_case(load_dev(v2_root)[0], "answer_relevancy", llm, ToyEmbeddings())
    )
    assert len(llm.prompts) == 6 and result["value"] is None
    assert result["raw_native_value"] == 0 and result["reason"] == "empty_generation"
