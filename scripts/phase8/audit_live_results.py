"""Read-only reproduction of captured Phase8 smoke/resource evidence; zero network."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import statistics
from decimal import Decimal
from pathlib import Path

SERVICES = {
    "eka-p8-live-" + s + "-1"
    for s in (
        "api",
        "worker",
        "reconciler",
        "model-service",
        "postgres",
        "redis",
        "milvus",
        "etcd",
        "minio",
        "web",
    )
}


def require(condition: bool, reason: str):
    if not condition:
        raise ValueError(reason)


def verify_manifest(root: Path) -> int:
    manifest = json.loads((root / "evidence-manifest.json").read_text())
    evidence = (root / "evidence").resolve()
    require(bool(manifest["files"]), "Empty evidence manifest")
    for name, entry in manifest["files"].items():
        path = (evidence / name).resolve()
        require(
            path.parent == evidence and not (evidence / name).is_symlink(), "Unsafe evidence path"
        )
        raw = path.read_bytes()
        require(
            len(raw) == entry["bytes"] and hashlib.sha256(raw).hexdigest() == entry["sha256"],
            "Evidence hash mismatch: " + name,
        )
    return len(manifest["files"])


def window(rows: list[dict], names: set[str], *, start: float, end: float) -> dict:
    batches = {}
    for row in rows:
        if row["epoch"] >= start and row["epoch"] + row["sampling_seconds"] <= end:
            batches.setdefault(row["sample"], []).append(row)
    good = [
        rs for rs in batches.values() if len(rs) == len(names) and {r["name"] for r in rs} == names
    ]
    require(bool(good), "No complete resource samples in window")
    sums = [
        {"memory": sum(r["memory_bytes"] for r in rs), "cpu": sum(r["cpu_percent"] for r in rs)}
        for rs in good
    ]
    return {
        "full_cohort_samples": len(good),
        "excluded_partial_samples": len(batches) - len(good),
        "sampled_stack_peak_memory_bytes": max(s["memory"] for s in sums),
        "stack_memory_mean_bytes": statistics.mean(s["memory"] for s in sums),
        "cpu_mean_percent_one_core_100": statistics.mean(s["cpu"] for s in sums),
        "cpu_max_percent_one_core_100": max(s["cpu"] for s in sums),
    }


def audit(root: Path) -> dict:
    files_verified = verify_manifest(root)
    d = root / "evidence"

    def read(name):
        return json.loads((d / name).read_text())

    ledger = read("state-ledger.json")
    require(
        ledger["approved_max_all_deepseek_http_attempts"] == 5
        and ledger["approved_max_usd"] == "0.10",
        "Approval scope changed",
    )
    attempts = ledger["attempts"]
    require(
        len(attempts) <= 5 and attempts[0]["operation"] == "GET /models", "Attempt scope failed"
    )
    require(all(a["status"] == "completed" for a in attempts), "Unknown usage/unfinished attempt")
    reserve = sum(Decimal(a["upper_cost_usd"]) for a in attempts)
    require(reserve <= Decimal("0.10"), "Budget cap exceeded")
    fixtures = read("fixtures-public.json")
    public = next(x for x in fixtures["documents"] if x["kind"] == "public")
    denied = next(x for x in fixtures["documents"] if x["kind"] == "restricted")
    forbidden = [
        "NEBULA-742-SYNTH",
        denied["document_id"],
        denied["version_id"],
        "Phase8 synthetic restricted finance",
    ]
    cases = []
    used = []
    for name, expected in [
        ("answerable", "answered"),
        ("unanswerable", "insufficient_evidence"),
        ("acl-denied", "insufficient_evidence"),
    ]:
        case = read(name + ".json")
        frames = case["frames"]
        require(
            case["http_status"] == 200
            and frames[-1]["event"] == "done"
            and frames[-1]["data"]["answer_status"] == expected,
            "Wrong live completion",
        )
        require(not any(f["event"] == "error" for f in frames), "Live stream errored")
        additions = case["after_ledger"]["attempts"][len(case["before_ledger"]["attempts"]) :]
        require(bool(additions), "Abstention without actual live provider call")
        traces = []
        for a in additions:
            require(
                a == attempts[a["id"] - 1] and a["status"] == "completed",
                "Case ledger does not bind final ledger",
            )
            t = read(f"state-attempt-{a['id']}.json")
            payload = t["request_payload"]
            raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
            require(
                hashlib.sha256(raw).hexdigest() == a["payload_sha256"], "Sent payload hash mismatch"
            )
            require(
                payload["model"] == "deepseek-flash"
                and payload["thinking"] == {"type": "disabled"}
                and payload["max_tokens"] == 512,
                "Model/mode/output drift",
            )
            block = (
                "Câu hỏi / Question:\n"
                + case["question"]
                + "\n\nTrả về duy nhất đối tượng JSON hợp lệ."
            )
            require(
                any(block in m["content"] for m in payload["messages"]),
                "Question-to-request binding failed",
            )
            require(
                not any(s in json.dumps(payload, ensure_ascii=False) for s in forbidden),
                "Restricted context leaked",
            )
            u = a["usage"]
            require(
                u["total_tokens"] == u["prompt_tokens"] + u["completion_tokens"]
                and u["prompt_tokens"] <= a["input_reservation"]
                and u["completion_tokens"] <= a["output_reservation"],
                "Usage/reservation failed",
            )
            traces.append(t)
            used.append(a["id"])
        citations = case["citations"]
        if expected == "answered":
            require(
                bool(citations)
                and all(
                    c["document_id"] == public["document_id"]
                    and c["version_id"] == public["version_id"]
                    for c in citations
                ),
                "Citation identity failed",
            )
            require(
                "seventeen" in case["answer"].lower() or "17" in case["answer"],
                "Answerable fact failed",
            )
            require(case["source_drilldown_status"] == 200, "Source drilldown failed")
        else:
            require(
                not citations and "NEBULA-742-SYNTH" not in case["answer"],
                "Abstention leak/citation",
            )
        cases.append(
            {
                "id": name,
                "status": "PASS",
                "expected": expected,
                "attempt_ids": [a["id"] for a in additions],
                "end_to_end_ms": case["end_to_end_ms"],
                "sse_client_first_delta_ms": case.get("first_visible_ms"),
                "deepseek_http_ms": sum(a["latency_ms"] for a in additions),
                "pre_egress_ms": (additions[0]["reserved_at_epoch"] - case["started_at_epoch"])
                * 1000,
            }
        )
    require(
        sorted(used) == [a["id"] for a in attempts if a["operation"].startswith("POST")],
        "Missing/double-counted paid attempt",
    )
    closed = read("closed-egress.json")
    require(
        closed["before_ledger"] == closed["after_ledger"] == ledger, "Closed egress changed ledger"
    )
    require(
        closed["frames"][-1]["event"] == "error"
        and closed["frames"][-1]["data"]["code"] == "SERVICE_UNAVAILABLE"
        and not any(f["event"] == "done" for f in closed["frames"]),
        "Guard error handling failed",
    )
    require(
        read("acl-direct.json")["http_statuses"]
        == {"general": 404, "general/download": 404, "admin": 200, "admin/download": 200},
        "ACL direct control failed",
    )
    with gzip.open(d / "resource-samples.jsonl.gz", "rt") as f:
        rows = [json.loads(line) for line in f]
    resource = {}
    for phase in ["idle_cold", "ingestion_public", "ingestion_restricted", "idle_warm"]:
        rs = [r for r in rows if r["phase"] == phase]
        require(bool(rs), "Missing resource phase")
        resource[phase] = window(
            rs,
            SERVICES,
            start=min(r["epoch"] for r in rs),
            end=max(r["epoch"] + r["sampling_seconds"] for r in rs) + 0.001,
        )
    for case in cases:
        c = read(case["id"] + ".json")
        resource["retrieval_reranking_" + case["id"]] = window(
            rows,
            SERVICES,
            start=c["started_at_epoch"],
            end=c["new_provider_attempts"][0]["reserved_at_epoch"],
        )
    after = read("containers-after.json")
    require(
        len(after) == 10
        and all(
            r["cpuset"] == "0,1" and not r["oom_killed"] and r["restart_count"] == 0 for r in after
        ),
        "Resource stability failed",
    )
    images = read("all-service-images.json")
    require(
        len(images) == 10
        and all(r["architecture"] == "arm64" and r["os"] == "linux" for r in images),
        "Native ARM64 scope failed",
    )
    paid = [a for a in attempts if a["operation"].startswith("POST")]
    lat = [c["end_to_end_ms"] for c in cases]
    return {
        "status": "PASS",
        "scope": (
            "Captured synthetic smoke/offline audit; "
            "not Phase7 quality benchmark or actual cloud deployment"
        ),
        "evidence_files_verified": files_verified,
        "http_attempts": len(attempts),
        "generation_attempts": len(paid),
        "retries": len(paid) - len(cases),
        "unknown_usage": 0,
        "reserved_upper_usd": str(reserve),
        "flash_offpeak_estimated_usd": str(
            sum(Decimal(a["flash_offpeak_estimated_usd"]) for a in paid)
        ),
        "flash_peak_estimated_usd": str(sum(Decimal(a["flash_peak_estimated_usd"]) for a in paid)),
        "prompt_tokens": sum(a["usage"]["prompt_tokens"] for a in paid),
        "completion_tokens": sum(a["usage"]["completion_tokens"] for a in paid),
        "cached_prompt_tokens": sum(a["usage"]["prompt_cache_hit_tokens"] for a in paid),
        "reasoning_tokens": "NOT_REPORTED_BY_PROVIDER; thinking explicitly disabled",
        "latency": {
            "n": len(lat),
            "concurrency": 1,
            "end_to_end_min_ms": min(lat),
            "end_to_end_median_ms": statistics.median(lat),
            "end_to_end_max_ms": max(lat),
            "p95": "NOT_ESTIMATED: n=3",
        },
        "cases": cases,
        "closed_egress_control": "PASS_ZERO_EXTRA_HTTP_ATTEMPTS",
        "resource_windows": resource,
        "model_revisions": read("model-metadata-after.json"),
        "disk": read("disk-usage.json"),
        "swap_counters": read("swap-counters.json"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=Path("docs/results/phase8/live"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(args.directory)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                k: result[k]
                for k in [
                    "status",
                    "evidence_files_verified",
                    "http_attempts",
                    "generation_attempts",
                    "reserved_upper_usd",
                    "flash_offpeak_estimated_usd",
                ]
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
