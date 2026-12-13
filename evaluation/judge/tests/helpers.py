"""Scripted outputs for regression only; never performance evidence or human annotation."""

from typing import get_args

from ragas.llms.base import InstructorBaseRagasLLM


class ScriptedLLM(InstructorBaseRagasLLM):
    def __init__(self, empty=False):
        self.prompts = []
        self.empty = empty

    def generate(self, *a):
        raise AssertionError("Async only")

    async def agenerate(self, prompt, response_model):
        self.prompts.append(prompt)
        fields = response_model.model_fields
        if "score" in fields:
            return response_model(score=3, feedback="Unit-only scripted output")
        if "classifications" in fields:
            return response_model(
                classifications=[]
                if self.empty
                else [{"statement": "probe", "reason": "unit", "attributed": 1}]
            )
        if get_args(fields["statements"].annotation) == (str,):
            return response_model(statements=[] if self.empty else ["probe"])
        return response_model(
            statements=[]
            if self.empty
            else [{"statement": "probe", "reason": "unit", "verdict": 1}]
        )
