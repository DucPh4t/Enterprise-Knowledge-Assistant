"""Closed-label registries: each service is scraped separately, never shared memory."""

from __future__ import annotations

import os
import threading
import time
from dataclasses import dataclass
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from prometheus_client import CollectorRegistry, Counter, Gauge, generate_latest


@dataclass(frozen=True)
class OperationalSnapshot:
    queued_age_seconds: float
    running_jobs: int
    stale_lease_jobs: int
    cleanup_backlog: int
    unknown_generations: int
    pending_chat_age_seconds: float
    collected_at: datetime


class Metrics:
    def __init__(self) -> None:
        self.registry = CollectorRegistry()
        self.queued = Gauge(
            "ingestion_oldest_queued_age_seconds",
            "Age of oldest due queued job",
            registry=self.registry,
        )
        self.jobs = Gauge(
            "ingestion_jobs", "Running or stale-lease jobs", ["state"], registry=self.registry
        )
        self.cleanup = Gauge(
            "generation_cleanup_backlog",
            "Abandoned generations awaiting final sweep",
            registry=self.registry,
        )
        self.unknown = Gauge(
            "unknown_generation_count",
            "Unrecognized Milvus generations; cached reconciler scan",
            registry=self.registry,
        )
        self.pending = Gauge(
            "pending_chat_age_seconds", "Oldest pending assistant age", registry=self.registry
        )
        self.success = Gauge(
            "operational_collection_success",
            "Last operational collection succeeded",
            registry=self.registry,
        )
        self.collected = Gauge(
            "operational_collection_timestamp_seconds",
            "Last successful DB and index collection",
            registry=self.registry,
        )
        self.queues = Gauge(
            "model_service_queue_depth",
            "Waiting model requests by lane",
            ["lane"],
            registry=self.registry,
        )
        self.deadlocks = Counter(
            "db_deadlock_retries_total",
            "Actual bounded deadlock/serialization retries",
            registry=self.registry,
        )
        self.poll = Gauge(
            "worker_last_poll_success_timestamp_seconds",
            "Worker loop last successful poll, including idle",
            registry=self.registry,
        )
        self.loop = Gauge(
            "service_last_cycle_success_timestamp_seconds",
            "Last completed process loop cycle",
            registry=self.registry,
        )

    def publish_snapshot(self, snapshot: OperationalSnapshot) -> None:
        self.queued.set(snapshot.queued_age_seconds)
        self.jobs.labels("running").set(snapshot.running_jobs)
        self.jobs.labels("stale_lease").set(snapshot.stale_lease_jobs)
        self.cleanup.set(snapshot.cleanup_backlog)
        self.unknown.set(snapshot.unknown_generations)
        self.pending.set(snapshot.pending_chat_age_seconds)
        self.collected.set(snapshot.collected_at.timestamp())
        self.success.set(1)

    def collect_failed(self) -> None:
        self.success.set(
            0
        )  # Keep previous values and timestamp; outage is never a fabricated zero.

    def queue_depths(self, depths: dict[str, int]) -> None:
        if set(depths) != {"interactive", "ingest"} or any(v < 0 for v in depths.values()):
            raise ValueError("Only fixed model lanes and nonnegative depths are allowed")
        for lane, depth in depths.items():
            self.queues.labels(lane).set(depth)

    def render(self) -> bytes:
        return generate_latest(self.registry)


metrics = Metrics()


def record_deadlock_retry() -> None:
    metrics.deadlocks.inc()


def listener_port(role: str) -> int:
    if role not in {"worker", "reconciler"}:
        raise ValueError("Unknown service role")
    port = int(os.environ.get("EKA_METRICS_PORT", "9101" if role == "worker" else "9102"))
    if not 1 <= port <= 65535:
        raise ValueError("Metrics port outside range")
    return port


def start_private_listener(*, role: str = "worker") -> ThreadingHTTPServer:
    """Only attach to private Compose network; deployment never publishes this port."""

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path not in {"/metrics", "/health"}:
                self.send_error(404)
                return
            if self.path == "/health":
                alive = metrics.loop._value.get()  # process-local gauge, no IO/remote checks
                if not alive or time.time() - alive > 180:
                    self.send_error(503)
                    return
                body = b"ok"
            else:
                body = metrics.render()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; version=0.0.4; charset=utf-8")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_args: object) -> None:
            pass  # Never log raw request URLs.

    server = ThreadingHTTPServer(
        (os.environ.get("EKA_METRICS_BIND_HOST", "127.0.0.1"), listener_port(role)), Handler
    )
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server
