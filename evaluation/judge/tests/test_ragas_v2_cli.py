import json

import pytest


def test_live_disabled_before_any_client_or_capture_load(monkeypatch):
    import httpx

    from evaluation.run_ragas_v2 import main

    def blocked(*args, **kwargs):
        raise AssertionError("No network client allowed")

    monkeypatch.setenv("ALLOW_EXTERNAL_JUDGE", "false")
    monkeypatch.setattr(httpx, "AsyncClient", blocked)
    monkeypatch.setattr(httpx, "Client", blocked)
    with pytest.raises(RuntimeError, match="approval"):
        main(["execute", "--run-id", "unit"])


def test_five_metric_quota_and_full_factory_fingerprint(v2_root, monkeypatch):
    import evaluation.run_ragas_v2 as cli
    from evaluation.ragas_v2.inputs import load_dev

    cases = load_dev(v2_root)
    budget = cli.final_budget(cases)
    assert budget["initial_requests"] == 385 and budget["proposed_caps"]["requests"] == 770
    assert all(
        "answer_accuracy_optional" not in v["per_metric"] for v in budget["cohorts"].values()
    )
    fp = dict(
        fingerprint=dict(
            model="BAAI/bge-m3",
            revision="unit",
            dimension=1024,
            device="cpu",
            dtype="float32",
            normalized=True,
            base_url="http://127.0.0.1:8001",
        )
    )
    _, old = cli.protocol(cases, fp)
    original = cli.sha
    monkeypatch.setattr(
        cli, "sha", lambda p: "changed" if p.name == "run_ragas.py" else original(p)
    )
    _, new = cli.protocol(cases, fp)
    assert new != old


def test_no_test_mode_is_accidentally_enabled():
    from evaluation.run_ragas_v2 import main

    with pytest.raises(SystemExit):
        main(["test"])


def test_existing_blind_packet_is_never_overwritten(v2_root, tmp_path):
    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.packets import build_packets

    cases = load_dev(v2_root)
    out = tmp_path / "review"
    first = build_packets(cases, "cfg", out)
    assert build_packets(cases, "cfg", out) == first
    path = out / "controls_cf.jsonl"
    before = path.read_text()
    row = json.loads(before.splitlines()[0])
    row["grade"] = {"C": 2, "F": 2}
    path.write_text(json.dumps(row) + "\n")
    changed = path.read_bytes()
    with pytest.raises(ValueError):
        build_packets(cases, "cfg", out)
    assert path.read_bytes() == changed


def test_failed_metric_retry_budget_survives_resume(v2_root, tmp_path):
    import asyncio

    from evaluation.ragas_v2.inputs import load_dev
    from evaluation.ragas_v2.runner import execute_pending
    from evaluation.ragas_v2.state import RunState
    from evaluation.research_ragas_v2 import ResearchLLM, ToyEmbeddings

    case = load_dev(v2_root)[0]

    class Bad(ResearchLLM):
        async def agenerate(self, prompt, response_model):
            self.prompts.append(prompt)
            raise ValueError("unit parse failure")

    with RunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        asyncio.run(execute_pending([case], ["faithfulness"], store, inner, ToyEmbeddings()))
        assert len(inner.prompts) == 2
        # Crash window after attempt2 persisted but before result checkpoint.
        store.data["results"] = {}
        store.save()
    with RunState(tmp_path / "run", "cfg") as store:
        inner = Bad()
        asyncio.run(execute_pending([case], ["faithfulness"], store, inner, ToyEmbeddings()))
        assert not inner.prompts
        assert next(iter(store.results.values()))["attempts"] == 2
