from __future__ import annotations

import shutil
import subprocess

from .contracts import MODEL, ROOT, GlobalStopError


def judge_llm(client, model=MODEL):
    if model != MODEL:
        raise GlobalStopError("Only the official Luna judge is supported")
    import instructor

    from ragas.llms import llm_factory

    return llm_factory(
        model,
        provider="openai",
        adapter="instructor",
        client=client,
        mode=instructor.Mode.JSON,
        temperature=0,
        seed=42,
        max_tokens=2048,
        max_retries=0,
    )


def code_provenance():
    git = shutil.which("git")
    if not git:
        raise GlobalStopError("Git provenance unavailable")
    return {
        "code_commit": subprocess.check_output(  # noqa: S603 - resolved git binary and fixed arguments
            [git, "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip(),
        "git_dirty": bool(
            subprocess.check_output(  # noqa: S603 - resolved git binary and fixed arguments
                [git, "status", "--porcelain"], cwd=ROOT, text=True
            ).strip()
        ),
    }
