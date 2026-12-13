from datetime import datetime

from evaluation.ragas.budget import validate_approval
from evaluation.ragas.contracts import GlobalStopError
from evaluation.ragas.gateway import BASE_URL

from .contracts import CAPS, METRICS, MODEL, PROVIDER


def approval_draft(config_hash, sources_hash, selection_hash):
    return {
        "kind": "test",
        "approved": False,
        "budget_approved": True,
        "readiness_approved": False,
        "egress_approved": False,
        "reviewer": None,
        "reviewed_at": None,
        "scope_id": "ragas-test-luna-001",
        "config_hash": config_hash,
        "source_hash": sources_hash,
        "selection_hash": selection_hash,
        "model": MODEL,
        "provider": PROVIDER,
        "gateway": BASE_URL,
        "metrics": list(METRICS),
        "caps": CAPS.copy(),
        "no_paid_fallback": True,
        "synthetic_data_only": True,
    }


def validate_test_approval(approval, config_hash, sources_hash, selection_hash):
    validate_approval(approval, config_hash, kind="test")
    for flag in (
        "budget_approved",
        "readiness_approved",
        "egress_approved",
        "no_paid_fallback",
        "synthetic_data_only",
    ):
        if approval.get(flag) is not True:
            raise GlobalStopError("Final TEST readiness/egress authorization required")
    if (
        approval.get("scope_id") != "ragas-test-luna-001"
        or approval.get("model") != MODEL
        or approval.get("provider") != PROVIDER
        or approval.get("gateway") != BASE_URL
        or approval.get("metrics") != list(METRICS)
        or approval.get("source_hash") != sources_hash
        or approval.get("selection_hash") != selection_hash
        or approval.get("caps") != CAPS
    ):
        raise GlobalStopError("TEST model/route/metrics/source/caps mismatch")
    if datetime.fromisoformat(approval["reviewed_at"]).tzinfo is None:
        raise GlobalStopError("Timezone-aware final approval required")
