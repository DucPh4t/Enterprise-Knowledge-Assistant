# Deployment profiles and safety

Phase8 targets a secured local Compose stack. No cloud publication, live-provider
call, TEST rerun, tag or merge is implied. [Approved implementation plan](../superpowers/plans/2026-12-13-phase8-deployment-observability.md).

Requirements: Docker Engine/Compose>=2.24.4 (`!override` in TLS profile), Python3.12,
Node24 for development, disk for images/model cache. Docker uses CPU/float32; macOS
MPS remains host-only. One sidecar loads BGE-M3/reranker; worker/seed only need the
tokenizer. Runtime application images contain no model weights, judge or secrets.

Prepare ignored `.local/deploy.env` from `infra/compose/deploy.env.example` with
private PG/MinIO/JWT secrets (JWT>=32bytes). Restrict directory0700/file0600. Do not
use placeholder passwords, include API keys in argv/build args, or commit the file.
Set `EKA_DEPLOY_LLM_MODEL=deepseek-flash` and `EKA_DEPLOY_LLM_THINKING_MODE=disabled`
for the approved release (both required, no fallback; [ADR0010](../adr/0010-explicit-deployment-deepseek-model.md)).
Historical host/benchmark defaults and explicitly supplied trackers are unchanged.
Known release Flash/Pro IDs use current peak-rate cost estimates; verify pricing
before later traffic. The closed Phase8 live harness used its own still-higher
conservative upper rates and per-attempt reservations. Do not reuse its
approval/ledger for later traffic.

Use `scripts/check_deploy_config.py` against resolved JSON kept **private**: Compose
config expands secrets, so never print/upload the full resolved config.

```sh
# Offline acceptance profile; explicitly synthetic/fake local models and LLM.
make demo-up DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy --test-profile'
# Admin bootstrap reads BOOTSTRAP_ADMIN_* env or prompts, never CLI arguments.
docker compose --project-name eka-deploy --env-file .local/deploy.env -f infra/compose/deploy.compose.yaml -f infra/compose/deploy.test.compose.yaml --profile tools run --rm bootstrap-admin
make demo-down DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy --test-profile'
```

`demo-down` preserves volumes. `demo-up` performs build→healthy dependencies→one-shot
migration→application startup. Admin bootstrap and corpus seed remain explicit.
Fake mode is not fallback: it requires development/test + fake provider + disabled
external LLM/judge. No live credentials are required or sent in this profile.

The [mode-specific walkthrough](demo.md) uses separate `eka-demo-fake`,
`eka-demo-local` and `eka-demo-live` projects, env files, collections, ports and
subnets. The `eka-deploy` commands above illustrate a single profile; do not switch
that same persistent project between fake and real embeddings. No fake/real index
compatibility has been established. Use a new namespace or the verified real-data
rebuild/restore procedure instead. Clear conflicting exported Compose variables
before using a private env file; shell values take precedence.

Real-model profile omits the test override. Prepare the existing pinned BGE cache
once and set `EKA_MODEL_CACHE` to its absolute dedicated HF_HOME path, or populate
the private named model-cache volume. Keep matching model revisions; do not mount
an entire home directory or auth token store. Offline flags prohibit automatic
weight downloads. Cache absence must be resolved before claiming live-model smoke
PASS. Model-service liveness intentionally does not warm the models; operational
metadata and actual inference failures distinguish cache readiness.

Optional corpus seed requires deterministic rendered manifest under
`data/synthetic/generated/`, prepared from the canonical frozen source with the
existing generator and hash validation. Never freeze/review/tune the benchmark
again as part of deployment. `seed --require-manifest` refuses missing input before
DB mutations. Rerunning seed preserves existing accounts/docs. Do not mount host
private storage over container storage or run host/container writers against the
same database with different filesystem roots.

## Nonlocal TLS

Use the TLS override with actual runtime certificate files (`cert.pem`,`key.pem`),
`EKA_PUBLIC_ORIGIN=https://...`, explicit proxy IP, non-placeholder secrets and
secure cookies (`REFRESH_COOKIE_SECURE=true` in the env applies to workers/tools
as well as API). `EKA_TLS_BIND` stays loopback unless an operator explicitly chooses
another interface. No nonlocal service is launched by ordinary offline tests.

```sh
docker compose --env-file .local/deploy.env -f infra/compose/deploy.compose.yaml -f infra/compose/deploy.tls.compose.yaml config --format json > .local/deploy-resolved.json
python3 scripts/check_deploy_config.py .local/deploy-resolved.json --nonlocal
```

Only web ingress is published. API/PG/Redis/Milvus/etcd/MinIO/model-service and
metrics remain private. Proxy passes `/api/` unchanged, disables SSE buffering/cache,
limits body22,020,096bytes, and permits application deadlines without premature
proxy timeout. The application still caps file payload20MiB. No forwarded client
header overrides the proxy-generated chain. Nginx access logs are disabled to avoid
query/credential disclosure; app logs use route templates and redaction.

[Operational references](https://docs.docker.com/compose/how-tos/startup-order) explain
health dependencies; [Nginx proxy documentation](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
explains buffering/timeouts. `/health/ready` checks PG/Milvus/Redis only, never a paid
LLM or model warmup.

## Observability

Optional `monitoring` profile runs Prometheus; `grafana` is separate and refuses a
password shorter than16characters. Neither publishes a host port. Use private
operator access, not a public proxy route; `/internal/metrics` and `/metrics` return
404 through Nginx. Host worker/reconciler use distinct loopback ports9101/9102; Compose explicitly
overrides9100 inside each private container network namespace. Scrape API, sidecar, worker, reconciler independently; labels
are fixed/low-cardinality, never prompt/user/file/UUID values.

The reconciler caches operational snapshots. Failed DB/index collection retains
previous values with success0/stale timestamp, not false zeros. Unknown-generation
scan is bounded10,000rows; reaching the cap reports incomplete rather than claiming
a zero. Worker health tracks successful polls, including idle. Alert proposals:
queued>300s with worker silence>60s; stale lease2m; cleanup15m; unknown generation;
pending chat>210s; queue cap16 for1m; deadlock retries; stale/missing collectors.
These are operational alert proposals, not changed benchmark/acceptance thresholds.

Optional [Grafana licensing](https://grafana.com/licensing/) and
[Redis7.4 terms](https://redis.io/legal/licenses/) remain separate from the repository
MIT license; see [third-party notices](../../THIRD_PARTY_NOTICES.md).

The final bounded live smoke was separately approved and is now complete;
[results/resources](../results/phase8/live/report.md). Any future live run needs a new
calls/tokens/USD scope, synthetic acknowledgment and runtime key. `demo-up`, `verify` and CI disable paid inference.
Never interpret a healthy fake stack as proof of live DeepSeek operation.

For the accepted release, follow the [start/login/manual recording guide](demo.md).
The owner will provide the actual portfolio video later; historical synthetic test
recording is retained separately and is not presented as a new live demo.
