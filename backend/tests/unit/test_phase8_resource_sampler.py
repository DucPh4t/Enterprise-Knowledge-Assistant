import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def module():
    spec = importlib.util.spec_from_file_location(
        "resource_sampler", ROOT / "scripts/phase8/resource_sampler.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_docker_memory_units_and_aggregate_are_not_peak_sum_of_unaligned_samples():
    mod = module()
    assert mod.memory_bytes("1.5GiB / 4GiB") == 1610612736
    assert mod.memory_bytes("512MiB / 4GiB") == 536870912
    rows = [
        {"sample": 1, "phase": "idle", "name": "api", "memory_bytes": 100, "cpu_percent": 1},
        {"sample": 1, "phase": "idle", "name": "model", "memory_bytes": 200, "cpu_percent": 2},
        {"sample": 2, "phase": "idle", "name": "api", "memory_bytes": 200, "cpu_percent": 3},
        {"sample": 2, "phase": "idle", "name": "model", "memory_bytes": 50, "cpu_percent": 4},
    ]
    result = mod.summarize(rows)["idle"]
    assert result["sampled_stack_peak_memory_bytes"] == 300
    assert result["stack_cpu_mean_percent_one_core_100"] == 5
    assert result["sample_count"] == 2
