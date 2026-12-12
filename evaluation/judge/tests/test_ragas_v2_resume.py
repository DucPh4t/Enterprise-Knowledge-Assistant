import asyncio
import importlib

import pytest

from evaluation.research_ragas_v2 import ResearchLLM, ToyEmbeddings


def test_completed_metrics_and_prefix_calls_are_not_repeated(tmp_path, v2_root):
    state = importlib.import_module("evaluation.ragas_v2.state")
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.runner import execute_pending

    cases = load_dev(v2_root)[:1]
    with state.RunState(tmp_path / "run", "same-config") as store:
        llm = ResearchLLM()
        asyncio.run(execute_pending(cases, ["faithfulness"], store, llm, ToyEmbeddings()))
        assert len(llm.prompts) == 2
    with state.RunState(tmp_path / "run", "same-config") as store:
        llm = ResearchLLM()
        asyncio.run(execute_pending(cases, ["faithfulness"], store, llm, ToyEmbeddings()))
        assert not llm.prompts and len(store.results) == 1
    with pytest.raises(RuntimeError, match="config"):
        state.RunState(tmp_path / "run", "changed-config")


def test_checkpoint_prefix_survives_cancellation(tmp_path):
    state = importlib.import_module("evaluation.ragas_v2.state")
    from ragas.metrics.collections.faithfulness.util import StatementGeneratorOutput

    with state.RunState(tmp_path / "run", "hash") as store:
        inner = ResearchLLM()
        llm = state.JournalLLM(inner, store)
        llm.set_operation("case", "faithfulness", 1)
        asyncio.run(llm.agenerate("prompt", StatementGeneratorOutput))
        assert len(inner.prompts) == 1
    with state.RunState(tmp_path / "run", "hash") as store:
        inner = ResearchLLM()
        llm = state.JournalLLM(inner, store)
        llm.set_operation("case", "faithfulness", 1)
        result = asyncio.run(llm.agenerate("prompt", StatementGeneratorOutput))
        assert result.statements == ["probe"] and not inner.prompts


def test_scope_quota_cannot_reset_or_change_caps(tmp_path):
    from evaluation.ragas_v2.budget import ScopeQuota

    approval = dict(
        scope_id="unit",
        kind="dev",
        approved=True,
        reviewer="unit-test-only",
        reviewed_at="2026-12-12T00:00:00+00:00",
        config_hash="cfg",
        caps=dict(requests=2, input_units=10000, output_units=4096),
    )
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        q.begin(dict(max_tokens=2048, messages=[]))
        q.finish(
            dict(
                model="gemini-4-hydrogen",
                usage=dict(
                    prompt_tokens=100,
                    completion_tokens=20,
                    completion_tokens_details=dict(reasoning_tokens=100),
                ),
            )
        )
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        assert len(q.attempts) == 1 and q.output_units == 120
    with pytest.raises(RuntimeError):
        ScopeQuota(
            tmp_path / "scope.json",
            {**approval, "caps": dict(requests=20, input_units=10000, output_units=4096)},
            "cfg",
        )


def test_unknown_usage_blocks_resume_and_parallel_lease(tmp_path):
    from evaluation.ragas_v2.budget import ScopeQuota
    from evaluation.ragas_v2.state import RunState

    with RunState(tmp_path / "run", "cfg"), pytest.raises(RuntimeError, match="busy"):
        RunState(tmp_path / "run", "cfg")
    approval = dict(
        scope_id="unit",
        kind="dev",
        approved=True,
        reviewer="unit-test-only",
        reviewed_at="2026-12-12T00:00:00+00:00",
        config_hash="cfg",
        caps=dict(requests=3, input_units=10000, output_units=4096),
    )
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as q:
        q.begin(dict(max_tokens=2048, messages=[]))
        q.finish(None)
    with pytest.raises(RuntimeError, match="usage"):
        ScopeQuota(tmp_path / "scope.json", approval, "cfg")


def test_cancelled_subcall_is_not_silently_redispatched(tmp_path):
    from ragas.metrics.collections.faithfulness.util import StatementGeneratorOutput

    from evaluation.ragas_v2.state import JournalLLM, RunState

    class Cancelled(ResearchLLM):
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
    from evaluation.ragas_v2.budget import ScopeQuota

    approval = dict(
        scope_id="unit",
        kind="dev",
        approved=True,
        reviewer="unit-test",
        reviewed_at="2026-12-12T00:00:00+00:00",
        config_hash="cfg",
        caps=dict(requests=2, input_units=10000, output_units=4096),
    )
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as quota:
        quota.bind_run("original")
    with ScopeQuota(tmp_path / "scope.json", approval, "cfg") as quota, pytest.raises(RuntimeError):
        quota.bind_run("fresh")


def test_five_native_metrics_http_mock_quota_and_resume_together(v2_root, tmp_path):
    import httpx
    from openai import AsyncOpenAI

    from evaluation.ragas_gateway import BASE_URL, MODEL, GuardedTransport
    from evaluation.ragas_v2.budget import ScopeQuota
    from evaluation.ragas_v2.contracts import METRICS
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.runner import execute_pending
    from evaluation.ragas_v2.state import RunState
    from evaluation.run_ragas import judge_llm

    calls = []
    bodies = [
        dict(statements=["probe"]),
        dict(statements=[dict(statement="probe", reason="unit", verdict=1)]),
        *([dict(question="probe", noncommittal=0)] * 3),
        *([dict(verdict=1, reason="unit")] * 5),
        dict(classifications=[dict(statement="probe", reason="unit", attributed=1)]),
        dict(score=3, feedback="unit"),
    ]

    def handle(request):
        import json

        body = bodies[len(calls)]
        calls.append(request)
        return httpx.Response(
            200,
            json=dict(
                id="unit",
                object="chat.completion",
                created=0,
                model=MODEL,
                choices=[
                    dict(
                        index=0,
                        message=dict(role="assistant", content=json.dumps(body)),
                        finish_reason="stop",
                    )
                ],
                usage=dict(
                    prompt_tokens=100,
                    completion_tokens=20,
                    total_tokens=120,
                    completion_tokens_details=dict(reasoning_tokens=50),
                ),
            ),
        )

    approval = dict(
        scope_id="unit",
        kind="dev",
        approved=True,
        reviewer="unit-test-not-human-acceptance",
        reviewed_at="2026-12-12T00:00:00+00:00",
        config_hash="cfg",
        caps=dict(requests=20, input_units=1000000, output_units=10000),
    )

    async def check():
        with ScopeQuota(tmp_path / "quota.json", approval, "cfg") as quota:
            with RunState(tmp_path / "run", "cfg") as store:
                client = AsyncOpenAI(
                    api_key="unit-fake-credential",
                    base_url=BASE_URL,
                    max_retries=0,
                    http_client=httpx.AsyncClient(
                        transport=GuardedTransport(
                            httpx.MockTransport(handle),
                            quota,
                            tmp_path / "trace.jsonl",
                            confirmed=True,
                            allowed=True,
                        )
                    ),
                )
                try:
                    result = await execute_pending(
                        load_dev(v2_root)[:1],
                        METRICS,
                        store,
                        judge_llm(client),
                        ToyEmbeddings(),
                        quota,
                    )
                    assert len(result) == 5 and all(r["status"] == "valid" for r in result)
                    await execute_pending(
                        load_dev(v2_root)[:1],
                        METRICS,
                        store,
                        judge_llm(client),
                        ToyEmbeddings(),
                        quota,
                    )
                finally:
                    await client.close()
            assert len(quota.attempts) == 12 and quota.output_units == 840
        assert (
            len(calls) == 12
            and "unit-fake-credential" not in (tmp_path / "trace.jsonl").read_text()
        )

    asyncio.run(check())
