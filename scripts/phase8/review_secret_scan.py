"""Reconcile every scanner finding with exact reviewed non-secret source lines.

No scanner rules/paths are disabled; new or changed findings fail closed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def reconcile(root: Path, findings: list[dict], reviewed: dict) -> dict:
    allowed = {
        (row["rule"], row["file"], row["line"], row["line_sha256"]): row
        for row in reviewed["entries"]
    }
    classified = []
    unknown = []
    for row in findings:
        raw = row["File"]
        rel = raw.removeprefix("/repo/").removeprefix("./")
        path = (root / rel).resolve()
        if not path.is_relative_to(root.resolve()):
            unknown.append({"rule": row["RuleID"], "reason": "OUTSIDE_CHECKOUT"})
            continue
        line = path.read_text().splitlines()[row["StartLine"] - 1]
        key = (row["RuleID"], rel, row["StartLine"], hashlib.sha256(line.encode()).hexdigest())
        if key not in allowed:
            unknown.append(
                {
                    "rule": row["RuleID"],
                    "file": rel,
                    "line": row["StartLine"],
                    "reason": "UNREVIEWED_OR_CHANGED_FINDING",
                }
            )
        else:
            classified.append(allowed[key])
    return {
        "status": "PASS" if not unknown else "FAIL",
        "raw_findings": len(findings),
        "reviewed_non_secret_findings": classified,
        "unresolved_findings": unknown,
        "scanner_findings_suppressed": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--findings", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    reviewed = json.loads(
        (args.root / "docs/results/phase8/security/secret-findings-review.json").read_text()
    )
    result = reconcile(args.root, json.loads(args.findings.read_text()), reviewed)
    args.report.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "status": result["status"],
                "raw_findings": result["raw_findings"],
                "unresolved": len(result["unresolved_findings"]),
            }
        )
    )
    return int(result["status"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
