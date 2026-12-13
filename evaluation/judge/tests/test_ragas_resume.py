import asyncio
import importlib

import pytest
from evaluation.judge.tests.helpers import ScriptedLLM


def test_completed_metrics_and_prefix_calls_are_not_repeated(tmp_path, official_root):
    state = importlib.import_module("evaluation.ragas.state")
    from evaluation.ragas.engine import execute_pending
    from evaluation.ragas.inputs import load_dev

    cases = load_dev(official_root)[:1]
    with state.RunState(tmp_path / "run", "same-config") as store:
        llm = ScriptedLLM()
        asyncio.run(execute_pending(cases, ["faithfulness"], store, llm, None))
        assert len(llm.prompts) == 2
    with state.RunState(tmp_path / "run", "same-config") as store:
        llm = ScriptedLLM()
        asyncio.run(execute_pending(cases, ["faithfulness"], store, llm, None))
        assert not llm.prompts and len(store.results) == 1
    with pytest.raises(RuntimeError, match="config"):
        state.RunState(tmp_path / "run", "changed-config")


def test_checkpoint_prefix_survives_cancellation(tmp_path):
    state = importlib.import_module("evaluation.ragas.state")
    from ragas.metrics.collections.faithfulness.util import StatementGeneratorOutput

    with state.RunState(tmp_path / "run", "hash") as store:
        inner = ScriptedLLM()
        llm = state.JournalLLM(inner, store)
        llm.set_operation("case", "faithfulness", 1)
        asyncio.run(llm.agenerate("prompt", StatementGeneratorOutput))
        assert len(inner.prompts) == 1
    with state.RunState(tmp_path / "run", "hash") as store:
        inner = ScriptedLLM()
        llm = state.JournalLLM(inner, store)
        llm.set_operation("case", "faithfulness", 1)
        result = asyncio.run(llm.agenerate("prompt", StatementGeneratorOutput))
        assert result.statements == ["probe"] and (not inner.prompts)


def test_scope_quota_cannot_reset_or_change_caps(tmp_path):
    from evaluation.ragas.budget import ScopeQuota

    approval = {
        "scope_id": "unit",
        "kind": "dev",
        "approved": True,
        "reviewer": "unit-test-only",
        "reviewed_at": "2026-12-12T00:00:00+00:00",
        "config_hash": "cfg",
        "caps": {"requests": 2, "input_units": 10000, "output_units": 4096},
    }
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        q.begin({"max_tokens": 2048, "messages": []})
        q.finish(
            {
                "model": "gpt-6-luna",
                "usage": {
                    "prompt_tokens": 100,
                    "completion_tokens": 20,
                    "completion_tokens_details": {"reasoning_tokens": 100},
                },
            }
        )
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        assert len(q.attempts) == 1 and q.output_units == 120
    with pytest.raises(RuntimeError):
        ScopeQuota(
            tmp_path / "scope.json",
            {
                **approval,
                "caps": {"requests": 20, "input_units": 10000, "output_units": 4096},
            },
            "cfg",
        )


def test_unknown_usage_blocks_resume_and_parallel_lease(tmp_path):
    from evaluation.ragas.budget import ScopeQuota
    from evaluation.ragas.state import RunState

    with RunState(tmp_path / "run", "cfg"), pytest.raises(RuntimeError, match="busy"):
        RunState(tmp_path / "run", "cfg")
    approval = {
        "scope_id": "unit",
        "kind": "dev",
        "approved": True,
        "reviewer": "unit-test-only",
        "reviewed_at": "2026-12-12T00:00:00+00:00",
        "config_hash": "cfg",
        "caps": {"requests": 3, "input_units": 10000, "output_units": 4096},
    }
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        q.begin({"max_tokens": 2048, "messages": []})
        q.finish(None)
    with pytest.raises(RuntimeError, match="usage"):
        ScopeQuota(tmp_path / "scope.json", approval, "cfg")


def test_cancelled_subcall_is_not_silently_redispatched(tmp_path):
    from evaluation.ragas.state import JournalLLM, RunState
    from ragas.metrics.collections.faithfulness.util import StatementGeneratorOutput

    class Cancelled(ScriptedLLM):
        async def agenerate(self, prompt, response_model):
            raise asyncio.CancelledError()

    with RunState(tmp_path / "run", "cfg") as store:
        journal = JournalLLM(Cancelled(), store)
        journal.set_operation("case", "faithfulness", 1)
        with pytest.raises(asyncio.CancelledError):
            asyncio.run(journal.agenerate("prompt", StatementGeneratorOutput))
    with pytest.raises(RuntimeError, match="unresolved"):
        RunState(tmp_path / "run", "cfg")


def test_scope_cannot_be_rebound_to_fresh_run(tmp_path):
    from evaluation.ragas.budget import ScopeQuota

    approval = {
        "scope_id": "unit",
        "kind": "dev",
        "approved": True,
        "reviewer": "unit-test",
        "reviewed_at": "2026-12-12T00:00:00+00:00",
        "config_hash": "cfg",
        "caps": {"requests": 2, "input_units": 10000, "output_units": 4096},
    }
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as quota:
        quota.bind_run("original")
    with (
        ScopeQuota(tmp_path / "scope.json", approval, "cfg") as quota,
        pytest.raises(RuntimeError),
    ):
        quota.bind_run("fresh")
