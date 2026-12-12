"""Offline source-contract probes; never evaluate TEST or call a provider."""

import asyncio
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from evaluation.research_ragas_v2 import (
    ResearchLLM,
    ToyEmbeddings,
    estimate_scope,
    metric_prompts,
    rubric_c,
)


def sample():
    return {
        "sample_id": "R0:dev-example",
        "question": "Theo chính sách, được nghỉ bao nhiêu ngày?",
        "answer": "Được nghỉ 12 ngày.",
        "reference": "Được nghỉ 12 ngày.",
        "expected_policy": "answer",
        "answer_status": "answered",
        "contexts": ["[S1] Chính sách:12 ngày.", "[S2] Thông tin khác."],
        "reference_contexts": ["Chính sách:12 ngày."],
    }


def test_cost_prompts_match_native_dev_call_counts():
    from ragas.metrics.collections import (
        AnswerAccuracy,
        AnswerRelevancy,
        ContextPrecision,
        ContextRecall,
        Faithfulness,
        InstanceSpecificRubrics,
    )

    async def check():
        row = sample()
        for name, metric, kwargs in [
            (
                "faithfulness",
                Faithfulness,
                dict(
                    user_input=row["question"],
                    response=row["answer"],
                    retrieved_contexts=row["contexts"],
                ),
            ),
            (
                "answer_relevancy",
                AnswerRelevancy,
                dict(user_input=row["question"], response=row["answer"]),
            ),
            (
                "context_precision",
                ContextPrecision,
                dict(
                    user_input=row["question"],
                    reference=row["reference"],
                    retrieved_contexts=row["contexts"],
                ),
            ),
            (
                "context_recall",
                ContextRecall,
                dict(
                    user_input=row["question"],
                    reference=row["reference"],
                    retrieved_contexts=row["contexts"],
                ),
            ),
            (
                "rubric_correctness",
                InstanceSpecificRubrics,
                dict(
                    rubrics=rubric_c(row),
                    user_input=row["question"],
                    response=row["answer"],
                    reference=row["reference"],
                    retrieved_contexts=row["contexts"],
                    reference_contexts=row["reference_contexts"],
                ),
            ),
            (
                "answer_accuracy_optional",
                AnswerAccuracy,
                dict(
                    user_input=row["question"], response=row["answer"], reference=row["reference"]
                ),
            ),
        ]:
            llm = ResearchLLM()
            constructor = {"llm": llm}
            if name == "answer_relevancy":
                constructor.update(embeddings=ToyEmbeddings(), strictness=3)
            if name == "answer_accuracy_optional":
                constructor["max_retries"] = 1
            await metric(**constructor).ascore(**kwargs)
            assert len(llm.prompts) == len(metric_prompts(row, name))

    asyncio.run(check())


def test_research_budget_does_not_hide_abstentions_or_wrong_refusals():
    answered = sample()
    wrong_refusal = {**sample(), "answer_status": "insufficient_evidence"}
    correct_refusal = {**wrong_refusal, "expected_policy": "abstain", "reference": None}
    budget = estimate_scope([answered, wrong_refusal, correct_refusal])
    assert budget["planned_rows"] == 3
    assert budget["per_metric"]["faithfulness"]["eligible_rows"] == 1
    assert budget["per_metric"]["context_recall"]["eligible_rows"] == 2
    assert budget["per_metric"]["rubric_correctness"]["eligible_rows"] == 3
    assert budget["per_metric"]["faithfulness"]["noncomparable_rows"] == 2
    assert budget["performance_scores_produced"] is False
    assert budget["max_requests_one_metric_retry"] == 2 * budget["initial_requests"]


def test_empty_faithfulness_and_context_recall_remain_nan():
    from ragas.metrics.collections import ContextRecall, Faithfulness

    async def check():
        llm = ResearchLLM(empty=True)
        f = await Faithfulness(llm=llm).ascore(
            user_input="Q", response="A", retrieved_contexts=["C"]
        )
        assert math.isnan(f.value) and len(llm.prompts) == 1
        r = await ContextRecall(llm=llm).ascore(
            user_input="Q", reference="A", retrieved_contexts=["C"]
        )
        assert math.isnan(r.value)

    asyncio.run(check())


def test_answer_accuracy_can_mask_failed_direction_and_default_is_ten_calls():
    from ragas.metrics.collections import AnswerAccuracy

    class FailedFirstDirection(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            if not self.prompts:
                self.prompts.append(prompt)
                raise ValueError("mock invalid direction")
            return await super().agenerate(prompt, response_model)

    class AlwaysInvalid(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise ValueError("mock invalid")

    async def check():
        llm = FailedFirstDirection()
        result = await AnswerAccuracy(llm=llm, max_retries=1).ascore(
            user_input="Q", response="A", reference="R"
        )
        assert result.value == 1 and len(llm.prompts) == 2
        llm = AlwaysInvalid()
        result = await AnswerAccuracy(llm=llm).ascore(user_input="Q", response="A", reference="R")
        assert math.isnan(result.value) and len(llm.prompts) == 10

    asyncio.run(check())


def test_relevancy_uses_three_generations_and_has_unclipped_cosine():
    from ragas.metrics.collections import AnswerRelevancy

    class OppositeVectors(ToyEmbeddings):
        async def aembed_texts(self, texts, **kwargs):
            return [[-1.0, 0.0] for _ in texts]

    async def check():
        llm = ResearchLLM()
        result = await AnswerRelevancy(llm=llm, embeddings=OppositeVectors(), strictness=3).ascore(
            user_input="Q", response="A"
        )
        assert len(llm.prompts) == 3 and result.value == -1

    asyncio.run(check())


def test_context_precision_is_rank_sensitive_and_not_plain_precision():
    from ragas.metrics.collections import ContextPrecision

    metric = ContextPrecision(llm=ResearchLLM())
    assert metric._calculate_average_precision([1, 0]) == pytest.approx(1)
    assert metric._calculate_average_precision([0, 1]) == pytest.approx(0.5)
    assert metric._calculate_average_precision([0, 0]) == 0


def test_research_inventory_has_no_http_or_metric_execution_path(monkeypatch):
    import httpx
    from ragas.metrics import collections

    def blocked(*args, **kwargs):
        raise AssertionError("Research cost inventory must never dispatch/evaluate")

    monkeypatch.setattr(httpx, "Client", blocked)
    monkeypatch.setattr(httpx, "AsyncClient", blocked)
    for cls in (
        collections.Faithfulness,
        collections.AnswerRelevancy,
        collections.ContextPrecision,
        collections.ContextRecall,
        collections.InstanceSpecificRubrics,
        collections.AnswerAccuracy,
    ):
        monkeypatch.setattr(cls, "ascore", blocked)
    # Represents a TEST-cost row. Serialization is allowed; metric execution is not.
    result = estimate_scope([{**sample(), "sample_id": "BLIND-ST-COST", "split": "test"}])
    assert result["initial_requests"] == 2 + 3 + 2 + 1 + 1
    assert result["metric_ascore_called_on_test"] is False


def test_native_binary_and_rubric_outputs_need_intermediate_validation():
    from ragas.metrics.collections import ContextPrecision, InstanceSpecificRubrics

    class InvalidBinary(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            return response_model(verdict=2, reason="Invalid binary, accepted by int schema")

    class InvalidRubric(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            return response_model(score=999, feedback="Out of rubric range")

    async def check():
        c = await ContextPrecision(llm=InvalidBinary()).ascore(
            user_input="Q", reference="A", retrieved_contexts=["C"]
        )
        # A final scalar range check alone would miss the invalid verdict2.
        assert c.value == pytest.approx(1)
        c = await InstanceSpecificRubrics(llm=InvalidRubric()).ascore(
            rubrics=rubric_c(sample()), user_input="Q", response="A"
        )
        assert c.value == 999

    asyncio.run(check())


def test_control_drafts_are_separate_and_never_human_labels():
    import json
    from collections import Counter

    root = Path(__file__).resolve().parents[3]
    rows = [
        json.loads(line)
        for line in (root / "docs/results/ragas/v2/controls.proposed.jsonl")
        .read_text()
        .splitlines()
    ]
    assert len(rows) == 24 and len({row["sample_id"] for row in rows}) == 24
    assert Counter(row["mutation"] for row in rows) == {
        "partial_omission": 6,
        "wrong_numeric": 6,
        "hallucinated_addition": 6,
        "off_topic": 2,
        "context_reverse_order": 2,
        "context_support_removed": 2,
    }
    for row in rows:
        assert row["cohort"] == "synthetic_control"
        assert row["human_confirmation_required"] and not row["human_confirmed"]
        assert row["human_C"] is None and row["human_F"] is None and row["reviewer"] is None
        assert row["parent_sample_id"].startswith("R3:dev-")
        assert row["reference"] is not None
