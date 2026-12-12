from __future__ import annotations

import json
import math

from pydantic import create_model, model_validator
from ragas.llms.base import InstructorBaseRagasLLM
from ragas.metrics.collections import (
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall,
    Faithfulness,
    InstanceSpecificRubrics,
)

from evaluation.research_ragas_v2 import rubric_c

from .contracts import GlobalStopError
from .inputs import eligibility


def _strict_tree(value):
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"verdict", "attributed", "noncommittal"} and (
                type(item) is not int or item not in (0, 1)
            ):
                raise ValueError("Intermediate binary must be an exact integer0/1")
            if key == "score" and (type(item) is not int or item not in (1, 3, 5)):
                raise ValueError("Rubric score must be1/3/5")
            _strict_tree(item)
    elif isinstance(value, list):
        for item in value:
            _strict_tree(item)
    return value


def strict_response_model(model):
    @model_validator(mode="before")
    def strict(cls, value):
        return _strict_tree(value)

    return create_model(model.__name__, __base__=model, __validators__={"strict_raw": strict})


class ValidatedLLM(InstructorBaseRagasLLM):
    def __init__(self, inner, observations):
        self.inner = inner
        self.observations = observations

    def generate(self, prompt, response_model):
        raise GlobalStopError("Only async metric execution is supported")

    async def agenerate(self, prompt, response_model):
        model = strict_response_model(response_model)
        output = await self.inner.agenerate(prompt, model)
        output = model.model_validate(output.model_dump())
        data = output.model_dump()
        self.observations.append(dict(schema=response_model.__name__, output=data))
        # Empty extraction is an invalid result, not quality0 or correct abstention.
        for key in ("statements", "classifications"):
            if key in data and not data[key]:
                raise ValueError("empty_extraction")
        # Native NLI must classify every input statement once, in the supplied order.
        if "statements" in data and data["statements"] and isinstance(data["statements"][0], dict):
            raw_input = prompt.rsplit("\ninput: ", 1)[-1].rsplit("\nOutput:", 1)[0]
            expected = json.loads(raw_input)["statements"]
            if [s["statement"] for s in data["statements"]] != expected:
                raise ValueError("NLI statement coverage/order mismatch")
        statements = data.get("classifications") or data.get("statements")
        if statements:
            strings = [s if isinstance(s, str) else s["statement"] for s in statements]
            if len(strings) != len(set(strings)) or any(not s.strip() for s in strings):
                raise ValueError("Duplicate/empty statements")
        return output


async def score_case(case, metric, llm, embeddings=None):
    e = eligibility(case, metric)
    result = dict(
        case_id=case["case_id"],
        cohort=case["cohort"],
        metric=metric,
        completed=True,
        source_sha256=case["source_sha256"],
        status="noncomparable",
        reason=e["reason"],
        value=None,
        attempts=0,
        intermediate=[],
    )
    if not e["eligible"]:
        return result
    failures = (
        llm.failed_attempts(case["case_id"], metric) if hasattr(llm, "failed_attempts") else []
    )
    if failures:
        result.update(status="invalid", reason=failures[-1]["reason"], attempts=len(failures))
    for attempt in range(len(failures) + 1, 3):
        result["attempts"] = attempt
        events = []
        wrapped = ValidatedLLM(llm, events)
        if hasattr(llm, "set_operation"):
            llm.set_operation(case["case_id"], metric, attempt)
        try:
            q, a, ctx = case["question"], case["answer"], case["contexts"]
            if metric == "faithfulness":
                score = await Faithfulness(llm=wrapped).ascore(
                    user_input=q, response=a, retrieved_contexts=ctx
                )
            elif metric == "answer_relevancy":
                score = await AnswerRelevancy(
                    llm=wrapped, embeddings=embeddings, strictness=3
                ).ascore(user_input=q, response=a)
            elif metric == "context_precision":
                score = await ContextPrecision(llm=wrapped).ascore(
                    user_input=q, reference=case["reference"], retrieved_contexts=ctx
                )
            elif metric == "context_recall":
                score = await ContextRecall(llm=wrapped).ascore(
                    user_input=q, reference=case["reference"], retrieved_contexts=ctx
                )
            else:
                score = await InstanceSpecificRubrics(llm=wrapped).ascore(
                    rubrics=rubric_c(case),
                    user_input=q,
                    response=a,
                    reference=case["reference"],
                    retrieved_contexts=ctx,
                    reference_contexts=case["reference_contexts"],
                )
            value = float(score.value)
            if metric == "answer_relevancy":
                result["raw_native_value"] = value
                result["generated_question_count"] = sum(
                    bool(e["output"].get("question", "").strip()) for e in events
                )
                result["noncommittal_flags"] = [e["output"].get("noncommittal") for e in events]
                if result["generated_question_count"] == 0:
                    raise ValueError("empty_generation")
            if metric == "correctness":
                if value not in (1, 3, 5):
                    raise ValueError("Invalid rubric scalar")
                result["raw_C"] = int((value - 1) / 2)
                value = (value - 1) / 4
            if (
                not math.isfinite(value)
                or not (-1.000001 if metric == "answer_relevancy" else 0) <= value <= 1.000001
            ):
                raise ValueError("Nonfinite/out-of-range metric")
            result.update(status="valid", value=value, reason=None)
            if metric == "answer_relevancy":
                result["role"] = "diagnostic_not_calibrated"
            return result
        except GlobalStopError:
            raise
        except Exception as exc:
            reason = (
                "empty_generation"
                if isinstance(exc, ValueError) and str(exc) == "empty_generation"
                else type(exc).__name__
            )
            result.update(status="invalid", reason=reason)
            if hasattr(llm, "record_failure"):
                llm.record_failure(case["case_id"], metric, attempt, type(exc).__name__)
        finally:
            result["intermediate"].append(dict(attempt=attempt, events=events))
    return result
