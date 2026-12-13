from __future__ import annotations

import fcntl
import json
from pathlib import Path

from evaluation.ragas.data import digest

from ragas.llms.base import InstructorBaseRagasLLM

from .contracts import GlobalStopError, atomic_json


class Lease:
    def __init__(self, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.handle = path.open("a+")
        try:
            fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            self.handle.close()
            raise GlobalStopError("Evaluation scope/run busy") from exc

    def close(self):
        if not self.handle.closed:
            fcntl.flock(self.handle, fcntl.LOCK_UN)
            self.handle.close()


class RunState:
    def __init__(self, directory: Path, config_hash: str):
        self.path = directory / "checkpoint.json"
        self.lease = Lease(directory / "run.lock")
        try:
            if self.path.exists():
                self.data = json.loads(self.path.read_text())
                if self.data["config_hash"] != config_hash:
                    raise GlobalStopError("Resume config hash changed")
                if self.data.get("pending_calls"):
                    raise GlobalStopError(
                        "Checkpoint has unresolved provider operation; audit before resume"
                    )
            else:
                self.data = {
                    "config_hash": config_hash,
                    "results": {},
                    "calls": {},
                    "failures": {},
                    "pending_calls": {},
                }
                self.save()
        except BaseException:
            self.close()
            raise

    @property
    def results(self):
        return self.data["results"]

    def save(self):
        atomic_json(self.path, self.data)

    def close(self):
        self.lease.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


class JournalLLM(InstructorBaseRagasLLM):
    def __init__(self, inner, store: RunState, quota=None):
        self.inner, self.store, self.quota = inner, store, quota
        self.operation = None
        self.index = 0

    def set_operation(self, case, metric, attempt):
        self.operation = (case, metric, attempt)
        self.index = 0

    def failed_attempts(self, case, metric):
        return self.store.data["failures"].get(digest([case, metric]), [])

    def record_failure(self, case, metric, attempt, reason):
        failures = self.store.data["failures"].setdefault(digest([case, metric]), [])
        if not any(f["attempt"] == attempt for f in failures):
            failures.append({"attempt": attempt, "reason": reason})
            self.store.save()

    def generate(self, *args):
        raise GlobalStopError("Only async judge calls supported")

    async def agenerate(self, prompt, response_model):
        if self.operation is None:
            raise GlobalStopError("Missing persisted metric operation")
        if self.quota:
            self.quota.assert_safe()
        key = digest([self.operation, self.index, prompt, response_model.model_json_schema()])
        self.index += 1
        if key in self.store.data["calls"]:
            return response_model.model_validate(self.store.data["calls"][key])
        self.store.data.setdefault("pending_calls", {})[key] = list(self.operation)
        self.store.save()
        try:
            output = await self.inner.agenerate(prompt, response_model)
        except Exception as exc:
            if self.quota:
                self.quota.assert_safe()
            if isinstance(exc, GlobalStopError):
                raise
            self.store.data["pending_calls"].pop(key, None)
            self.store.save()
            raise
        if self.quota:
            self.quota.assert_safe()
        self.store.data["calls"][key] = output.model_dump()
        self.store.data["pending_calls"].pop(key, None)
        self.store.save()
        return output
