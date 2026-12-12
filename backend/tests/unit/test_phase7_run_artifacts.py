"""Protect published evaluation artifacts before loading models or making paid calls."""

from __future__ import annotations

import argparse
import asyncio
import importlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.mark.parametrize(
    "module_name",
    [
        "run_generation",
        "run_multi_turn",
        "run_multi_turn_prod",
        "run_security_and_latency_v2",
        "run_test_retrieval",
    ],
)
def test_existing_run_blocks_before_setup_and_preserves_output(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, module_name: str
) -> None:
    module = importlib.import_module(f"evaluation.{module_name}")
    run = tmp_path / "runs" / "published"
    run.mkdir(parents=True)
    evidence = run / "summary.json"
    evidence.write_text('{"immutable":true}\n')
    monkeypatch.setattr(module, "ROOT", tmp_path)
    monkeypatch.setattr(module, "_collect_code_provenance", lambda: {})

    def unexpected_setup() -> None:
        raise AssertionError("Frozen/model setup must not start for an existing run")

    monkeypatch.setattr(module, "verify_test_benchmark_lock", unexpected_setup)
    if hasattr(module, "get_settings"):
        monkeypatch.setattr(
            module, "get_settings", lambda: SimpleNamespace(allow_external_llm=True)
        )
    args = argparse.Namespace(
        run_id="published",
        llm="fake",
        modes="R0",
        confirm_paid_budget=False,
        max_cost_usd=0.5,
        security_only=False,
        latency_only=False,
    )
    with pytest.raises(SystemExit, match="already exists"):
        if module_name == "run_test_retrieval":
            monkeypatch.setattr(sys, "argv", [module_name, "--run-id", "published"])
            module.main()
        else:
            asyncio.run(module._run_async(args))
    assert evidence.read_text() == '{"immutable":true}\n'


def test_new_run_reservation_is_atomic_and_rejects_path_escape(tmp_path: Path) -> None:
    from evaluation.phase7_lib import reserve_run_directory

    path = reserve_run_directory(tmp_path, "fresh")
    assert path == tmp_path / "runs" / "fresh"
    assert path.is_dir()
    with pytest.raises(SystemExit, match="already exists"):
        reserve_run_directory(tmp_path, "fresh")
    for run_id in ("../outside", "/absolute", ".", "..", "a/b", ""):
        with pytest.raises(SystemExit, match="run_id"):
            reserve_run_directory(tmp_path, run_id)


@pytest.mark.parametrize(
    ("requested", "remaining", "configured", "expected"),
    [(2.0, 1.4, 0.001, 0.001), (0.5, 1.4, 5.0, 0.5), (2.0, 0.1, 5.0, 0.1)],
)
def test_paid_budget_never_exceeds_any_configured_ceiling(
    requested: float, remaining: float, configured: float, expected: float
) -> None:
    from evaluation.phase7_lib import effective_paid_budget

    assert effective_paid_budget(requested, remaining, configured) == expected


def test_paid_runner_tracker_uses_environment_ceiling() -> None:
    """Execute actual runner constructor expressions with a stricter environment cap."""
    import ast

    from evaluation.phase7_lib import effective_paid_budget

    from app.providers.llm import CostTracker

    for module_name in ("run_generation", "run_multi_turn_prod", "run_security_and_latency_v2"):
        path = ROOT / "evaluation" / f"{module_name}.py"
        tree = ast.parse(path.read_text())
        scope = {
            "args": SimpleNamespace(max_cost_usd=2.0, llm="deepseek"),
            "settings": SimpleNamespace(llm_max_cost_usd_per_run=0.001),
            "rem": 1.4,
            "rem_budget": 1.4,
            "effective_paid_budget": effective_paid_budget,
        }
        if module_name == "run_security_and_latency_v2":
            assignment = next(
                n
                for n in ast.walk(tree)
                if isinstance(n, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == "effective_cap" for t in n.targets)
            )
            scope["effective_cap"] = eval(  # noqa: S307
                compile(ast.Expression(assignment.value), str(path), "eval"), scope
            )
        constructors = [
            n
            for n in ast.walk(tree)
            if isinstance(n, ast.Call)
            and isinstance(n.func, ast.Name)
            and n.func.id == "CostTracker"
        ]
        paid = next(n for n in constructors if any(k.arg == "on_state_change" for k in n.keywords))
        cap = next(k.value for k in paid.keywords if k.arg == "max_cost_usd")
        actual = eval(compile(ast.Expression(cap), str(path), "eval"), scope)  # noqa: S307
        assert actual == 0.001, module_name
        from app.core.errors import ServiceUnavailableError

        with pytest.raises(ServiceUnavailableError):
            CostTracker(max_cost_usd=actual, min_call_headroom_usd=0.002).check_budget_before_call()
