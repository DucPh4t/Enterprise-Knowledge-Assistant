from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from evaluation.ragas.data import digest
from evaluation.ragas.gateway import QuotaLedger

from .contracts import GlobalStopError, atomic_json
from .state import Lease


def validate_approval(approval, config_hash, kind="dev"):
    if (
        approval.get("approved") is not True
        or not str(approval.get("reviewer") or "").strip()
        or not approval.get("reviewed_at")
    ):
        raise GlobalStopError("Explicit human API approval missing")
    datetime.fromisoformat(approval["reviewed_at"])
    if approval.get("config_hash") != config_hash or approval.get("kind") != kind:
        raise GlobalStopError("Approval config/split mismatch")
    if not approval.get("scope_id") or Path(approval["scope_id"]).name != approval["scope_id"]:
        raise GlobalStopError("Invalid authorization scope ID")
    for key in ("requests", "input_units", "output_units"):
        if type(approval["caps"].get(key)) is not int or approval["caps"][key] <= 0:
            raise GlobalStopError("Explicit positive quota caps required")


class ScopeQuota(QuotaLedger):
    """One persisted, exclusively locked ledger per authorization, across run IDs."""

    def __init__(self, path: Path, approval, config_hash, kind="dev"):
        validate_approval(approval, config_hash, kind)
        self.path = path
        self.lease = Lease(path.with_suffix(".lock"))
        self.approval_hash = digest(approval)
        self.config_hash = config_hash
        self.fatal_reason = None
        self.bound_run_id = None
        self.max_requests = approval["caps"]["requests"]
        self.max_input_units = approval["caps"]["input_units"]
        self.max_output_tokens = approval["caps"]["output_units"]
        try:
            if path.exists():
                data = json.loads(path.read_text())
                if (
                    data["approval_hash"] != self.approval_hash
                    or data["config_hash"] != config_hash
                ):
                    raise GlobalStopError("Scope approval/config/caps cannot change or reset")
                self.attempts = data["attempts"]
                self.input_units = data["input_units"]
                self.output_units = data["output_units"]
                self.fatal_reason = data.get("fatal_reason")
                self.bound_run_id = data.get("bound_run_id")
            else:
                self.attempts = []
                self.input_units = self.output_units = 0
                self.save()
            self.assert_safe()
        except BaseException:
            self.close()
            raise

    def assert_safe(self):
        if self.fatal_reason:
            raise GlobalStopError(
                "Scope dispatch blocked; no retry or resume under this authorization"
            )
        if any(a["status"] != "recorded" for a in self.attempts):
            raise GlobalStopError("Unresolved usage/identity: no dispatch or resume")
        if self.input_units > self.max_input_units or self.output_units > self.max_output_tokens:
            raise GlobalStopError("Observed quota overrun: no further dispatch")

    def save(self):
        atomic_json(
            self.path,
            {
                "approval_hash": self.approval_hash,
                "config_hash": self.config_hash,
                "fatal_reason": self.fatal_reason,
                "bound_run_id": self.bound_run_id,
                "max_requests": self.max_requests,
                "max_input_units": self.max_input_units,
                "max_output_tokens": self.max_output_tokens,
                "attempts": self.attempts,
                "input_units": self.input_units,
                "output_units": self.output_units,
                "usd_cost": None,
                "note": (
                    "Conservative max(payload bytes,input tokens) and completion+reported "
                    "reasoning; unknown usage retains reservations; not OAuth credit/USD "
                    "conversion"
                ),
            },
        )

    def bind_run(self, run_id):
        if self.bound_run_id is not None and self.bound_run_id != run_id:
            raise GlobalStopError("Scope is already bound to another run; resume the original ID")
        self.bound_run_id = run_id
        self.save()

    def begin(self, payload):
        try:
            super().begin(payload)
        except RuntimeError as exc:
            self.fatal_reason = "quota_dispatch_blocked"
            self.save()
            raise GlobalStopError(str(exc)) from exc

    def close(self):
        self.lease.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
