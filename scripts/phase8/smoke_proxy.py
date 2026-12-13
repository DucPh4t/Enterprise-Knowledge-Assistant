"""Offline deployment acceptance using real HTTP proxy/auth/PG/index and fake providers.

Read credentials only from the private test env; never record tokens or responses containing them.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from uuid import uuid4

import httpx
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    env = dotenv_values(ROOT / ".local/phase8/deploy.env")
    origin = "http://localhost:" + str(env.get("EKA_WEB_PORT", "18080"))
    with httpx.Client(base_url=origin, timeout=60, headers={"Origin": origin}) as client:
        assert client.get("/healthz").status_code == 200
        assert client.get("/api/v1/health/ready").status_code == 200
        for path in ("/internal/metrics", "/metrics", "/api/internal/metrics"):
            assert client.get(path).status_code == 404
        login = client.post(
            "/api/v1/auth/login",
            json={
                "email": env["BOOTSTRAP_ADMIN_EMAIL"],
                "password": env["BOOTSTRAP_ADMIN_PASSWORD"],
            },
        )
        assert login.status_code == 200, login.status_code
        client.headers["Authorization"] = "Bearer " + login.json()["access_token"]
        groups = client.get("/api/v1/groups")
        assert groups.status_code == 200, groups.status_code
        body = groups.json()
        items = body.get("items", []) if isinstance(body, dict) else body
        all_group = next(x["id"] for x in items if x["slug"] == "all")
        upload = client.post(
            "/api/v1/documents",
            data={
                "metadata": json.dumps(
                    {"title": "Phase8 disposable policy", "group_ids": [all_group]}
                )
            },
            files={
                "file": (
                    "phase8-policy.md",
                    (
                        "# Annual leave\nEmployees receive fifteen days annual leave.\n" * 20
                    ).encode(),
                    "text/markdown",
                )
            },
        )
        assert upload.status_code == 202, upload.status_code
        document = upload.json()
        deadline = time.monotonic() + 120
        while True:
            state = client.get("/api/v1/documents/" + document["document_id"])
            assert state.status_code == 200
            doc = state.json()
            if doc.get("latest_version", {}).get("status") == "READY" or doc.get(
                "active_version_id"
            ):
                break
            assert time.monotonic() < deadline, doc.get("latest_version")
            time.sleep(1)
        conv = client.post("/api/v1/conversations", json={"title": "Phase8 acceptance"})
        assert conv.status_code == 201
        message = client.post(
            "/api/v1/conversations/" + conv.json()["id"] + "/messages/stream",
            json={
                "question": "How many annual leave days do employees receive?",
                "client_request_id": str(uuid4()),
                "retrieval_mode": "R3",
            },
        )
        assert message.status_code == 200, message.status_code
        events = [line[7:] for line in message.text.splitlines() if line.startswith("event: ")]
        assert (
            events[0] == "meta"
            and "progress" in events
            and events[-1] == "done"
            and "error" not in events
        ), events
        assert "citations" in events and "delta" in events
        assert message.headers["cache-control"] == "no-store"
        assert client.get("/login").headers["x-content-type-options"] == "nosniff"
        assert client.get("/conversations/deep-link").status_code == 200
        refresh = client.post("/api/v1/auth/refresh")
        assert refresh.status_code == 200
        assert client.post("/api/v1/auth/logout").status_code == 204
        receipt = {
            "status": "PASS",
            "profile": "fake-LLM/fake-local-models; real packaged HTTP/auth/PG/Milvus/worker",
            "origin": origin,
            "document_id": document["document_id"],
            "version_id": document["version_id"],
            "stream_events": events,
            "private_metrics_denied": True,
            "refresh_logout": True,
            "paid_api_calls": 0,
            "benchmark_run": False,
        }
        out = ROOT / ".superpowers/sdd/2026-12-13-phase8-deployment-observability/proxy-smoke.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(receipt, indent=2) + "\n")
        print(json.dumps(receipt))


if __name__ == "__main__":
    main()
