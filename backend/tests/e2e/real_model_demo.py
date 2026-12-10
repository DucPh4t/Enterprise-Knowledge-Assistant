"""Opt-in live manager upload→shared-model ingestion→validated chat evidence.

Run against `tests.e2e.server --port 8002 --real-models` with an offline,
cached-model sidecar on8001. Uses fixture credentials, never production data.
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from uuid import uuid4

import httpx

from app.core.config import REPO_ROOT


def main() -> None:
    started = time.monotonic()
    with httpx.Client(base_url="http://127.0.0.1:8002", timeout=180) as client:
        info = client.get("/__test/info").raise_for_status().json()
        assert info["models"]["shared_sidecar"] is True
        user = info["users"]["mgr_hr"]
        login = client.post(
            "/api/v1/auth/login",
            headers={"Origin": "http://localhost:5173"},
            json={"email": user["email"], "password": user["password"]},
        )
        login.raise_for_status()
        client.headers["Authorization"] = "Bearer " + login.json()["access_token"]
        document = (
            client.post(
                "/api/v1/documents",
                files={
                    "file": (
                        "Hội nhập thực nghiệm.md",
                        "# Hội nhập nhân viên mới\n\nDEMO_PHASE6_EVIDENCE: "
                        "Đào tạo hội nhập nhân viên mới hoàn tất trong bảy ngày đầu.".encode(),
                        "text/markdown",
                    ),
                },
                data={
                    "metadata": json.dumps(
                        {
                            "title": "Hội nhập nhân viên mới thực nghiệm",
                            "group_ids": [info["groups"]["g_hr"]],
                        }
                    )
                },
            )
            .raise_for_status()
            .json()
        )
        deadline = time.monotonic() + 120
        while True:
            job = client.get(f"/api/v1/jobs/{document['job_id']}").raise_for_status().json()
            if job["status"] in {"SUCCEEDED", "FAILED"}:
                break
            assert time.monotonic() < deadline, "Live model ingestion timed out"
            time.sleep(0.2)
        assert job["status"] == "SUCCEEDED", "Live model ingestion did not succeed"
        ingested = time.monotonic()
        conv = client.post("/api/v1/conversations", json={}).raise_for_status().json()
        frames: list[tuple[str, dict]] = []
        event = ""
        with client.stream(
            "POST",
            f"/api/v1/conversations/{conv['id']}/messages/stream",
            json={
                "question": "DEMO_PHASE6_EVIDENCE đào tạo hội nhập nhân viên mới hoàn tất khi nào?",
                "client_request_id": str(uuid4()),
            },
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line.startswith("event: "):
                    event = line[7:]
                elif line.startswith("data: "):
                    frames.append((event, json.loads(line[6:])))
        assert frames[0][0] == "meta" and frames[-1][0] == "done"
        assert not any(name == "error" for name, _ in frames)
        citations = next(data["items"] for name, data in frames if name == "citations")
        assert citations and citations[0]["document_id"] == document["document_id"]
        source = client.get(citations[0]["source_path"]).raise_for_status().json()
        assert "DEMO_PHASE6_EVIDENCE" in source["snippet"] and "bảy ngày" in source["snippet"]
        models = client.get("/__test/info").raise_for_status().json()["models"]
        assert models["embedding"] == "BAAI/bge-m3"
        assert models["reranker"] == "BAAI/bge-reranker-v2-m3"
        assert models["embedding_revision"] != "unknown"
        assert models["reranker_revision"] != "unknown"
        result = {
            "status": "PASS",
            "models": models,
            "document_id": document["document_id"],
            "version_id": document["version_id"],
            "event_order": [name for name, _ in frames],
            "ingestion_seconds": round(ingested - started, 3),
            "total_seconds": round(time.monotonic() - started, 3),
            "external_llm_calls": 0,
            "scope": "isolated synthetic fixture; real shared embedding/rerank, fake generator",
        }
    path: Path = REPO_ROOT / ".local/phase6/real-model-demo.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
