from __future__ import annotations

from evaluation.ragas_contract import digest

from .contracts import METRICS, GlobalStopError
from .metrics import score_case
from .state import JournalLLM


async def execute_pending(cases, metrics, store, inner_llm, embedding, quota=None):
    if any(m not in METRICS for m in metrics):
        raise GlobalStopError("Disabled metric")
    llm = JournalLLM(inner_llm, store, quota)
    for case in cases:
        for metric in metrics:
            key = digest([case["case_id"], metric])
            if key in store.results:
                old = store.results[key]
                if not old.get("completed") or old["source_sha256"] != case["source_sha256"]:
                    raise GlobalStopError("Invalid/changed completed metric checkpoint")
                continue
            result = await score_case(case, metric, llm, embedding)
            store.results[key] = result
            store.save()
    return list(store.results.values())
