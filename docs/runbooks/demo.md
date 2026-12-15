# Local walkthrough: setup, login and source inspection

Three explicit modes keep application-flow checks separate from real-model use.
Run commands from the repository root. Use `localhost` consistently: auth origins
and cookies are exact. The application does not publish default login credentials.

| Mode | Project | Env file | Port | Models / generation |
|---|---|---|---:|---|
| `fake` | `eka-demo-fake` | `.local/demo-fake.env` |8080| Fake retrieval and fake generation |
| `local` | `eka-demo-local` | `.local/demo-local.env` |8081| Cached BGE retrieval and fake generation |
| `live` | `eka-demo-live` | `.local/demo-live.env` |8082| Cached BGE retrieval and separately authorized DeepSeek |

Projects use distinct database/index/document volumes, collection names and private
subnets. **Never point fake and real embeddings at the same Milvus collection or
reuse their index volumes.** Do not rename/mount an existing fake volume into a
real project. Use a new namespace and upload documents there; any migration of
existing real data needs the [verified rebuild/restore procedure](backup-restore.md).

## Prerequisites

Docker Engine/Desktop with Compose 2.24.4+, Python 3.12 and `make`; enough disk for
images, dependencies, volumes and, for real retrieval, pinned BGE weights. Runtime
images do not download models automatically. Initial image/dependency preparation
may need network; fake/local operation makes no external inference request.

Recorded real-stack measurements were warm idle mean 3.489 GiB and sampled retrieval
peak 4.492 GiB, with worker pressure and readable swap around 178 MiB. The prepared
model-cache footprint was 6.757 GiB; image sizes include shared layers and are reported
separately. These are **measurements, not minimum requirements or a cloud capacity
promise**. Allow additional disk/memory headroom; see the [resource report](../results/phase8/live/report.md).
Do not stop unrelated containers to resolve a local port/subnet conflict.

## Private environment

Choose `mode = 'fake'` for the first README walkthrough. Run again with `'local'`
only when preparing the separate real-retrieval project. `'live'` prepares a separate
configuration with external inference **still disabled**; it does not authorize a run.
This snippet generates secrets without printing them and refuses to overwrite an
existing env. Preserve credentials on subsequent restarts.

```sh
python3 - <<'PY'
from pathlib import Path
import os, secrets
mode = 'fake'  # One of: fake, local, live
ports = {'fake': 8080, 'local': 8081, 'live': 8082}
octets = {'fake': 241, 'local': 242, 'live': 243}
if mode not in ports:
    raise SystemExit('Choose fake, local or live')
private = Path('.local').resolve()
private.mkdir(exist_ok=True, mode=0o700)
os.chmod(private, 0o700)
values = {
    'EKA_PROJECT_NAME': 'eka-demo-' + mode,
    'EKA_POSTGRES_PASSWORD': secrets.token_urlsafe(32),
    'EKA_MINIO_PASSWORD': secrets.token_urlsafe(32),
    'JWT_SECRET': secrets.token_urlsafe(48),
    'EKA_WEB_PORT': str(ports[mode]),
    'EKA_DEPLOY_SUBNET': f'172.29.{octets[mode]}.0/24',
    'EKA_PROXY_IP': f'172.29.{octets[mode]}.254',
    'LLM_PROVIDER': 'deepseek' if mode == 'live' else 'fake',
    'ALLOW_EXTERNAL_LLM': 'false',
    'ALLOW_EXTERNAL_JUDGE': 'false',
    'DEEPSEEK_API_KEY': '',
    'EXTERNAL_LLM_SYNTHETIC_DATA_ACK': 'false',
    'EKA_DEPLOY_LLM_MODEL': 'deepseek-flash',
    'EKA_DEPLOY_LLM_THINKING_MODE': 'disabled',
    'EKA_MILVUS_COLLECTION': 'eka_demo_' + mode + '_chunks_v1',
    'ALLOWED_AUTH_ORIGINS': f'http://localhost:{ports[mode]}',
}
if mode != 'fake':
    values['EKA_MODEL_CACHE'] = str(private / 'model-cache')
lines = Path('infra/compose/deploy.env.example').read_text().splitlines()
seen = set()
for index, line in enumerate(lines):
    key = line.split('=', 1)[0]
    if '=' in line and key in values:
        lines[index] = key + '=' + values[key]
        seen.add(key)
lines += [key + '=' + value for key, value in values.items() if key not in seen]
fd = os.open(private / ('demo-' + mode + '.env'),
             os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as output:
    output.write('\n'.join(lines) + '\n')
print('Private mode-specific env created; no credentials printed.')
PY
```

Use a clean shell without conflicting exported deployment variables: Compose shell
environment takes precedence over `--env-file`. Never print/commit resolved Compose
configuration, tokens or private env values. The base example's release model and
thinking fields are required even when generation is explicitly fake.

## Fake retrieval and generation

```sh
make demo-up DEPLOY_ARGS='--env-file .local/demo-fake.env --project eka-demo-fake --test-profile'
docker compose --project-name eka-demo-fake --env-file .local/demo-fake.env \
  -f infra/compose/deploy.compose.yaml -f infra/compose/deploy.test.compose.yaml \
  --profile tools run --rm bootstrap-admin
```

Open **http://localhost:8080**. Bootstrap prompts for email, display name and password
(at least 12 characters); log in with those credentials. Existing accounts/passwords
are preserved by repeated bootstrap. `demo-up` builds, starts dependencies, migrates
and starts the application; it explicitly forces external LLM/judge inference off.
The test profile selects fake local models and clears the API key. Its deterministic
answers are application fixtures, not new quality measurements.

## Real BGE retrieval

First create `.local/demo-local.env` using the preparation above with `mode = 'local'`.
Prepare a dedicated HF_HOME containing `hub/` with both model snapshots. The
[historical evaluation revisions](../results/evaluation.md#frozen-design-and-provenance)
are BGE-M3 `5617a9f61b028005a4858fdac845db406aefb181` and reranker
`953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`. Providers load by model name and then
report the resolved cached revision; they do **not** pass an explicit `revision=`.
Matching these snapshots is an operator cache-preparation requirement, not a
provider-enforced pin. The check below refuses a different/missing `refs/main` or
snapshot; verify revisions before claiming reproduction of historical results.

If weights are already downloaded in the default Hugging Face cache, this optional
local copy uses hard links for data and preserves relative symlinks. It requires the
same filesystem and refuses to overwrite an existing model destination. It copies
only the two model directories, not a home directory or token store; no download occurs.
Change `source` if the cache lives elsewhere. On another filesystem, deliberately
prepare an independent dedicated cache rather than silently redownloading models.

```sh
python3 - <<'PY'
from pathlib import Path
import os, shutil
source = Path.home() / '.cache/huggingface/hub'
target = Path('.local/model-cache/hub')
revisions = {
    'models--BAAI--bge-m3': '5617a9f61b028005a4858fdac845db406aefb181',
    'models--BAAI--bge-reranker-v2-m3': '953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e',
}
names = tuple(revisions)
for name, revision in revisions.items():
    model = source / name
    ref = model / 'refs/main'
    snapshot = model / 'snapshots' / revision
    if not ref.is_file() or ref.read_text().strip() != revision:
        raise SystemExit('Source cache revision differs; no copy or download attempted')
    if not (snapshot / 'config.json').is_file() or not any(
        path.is_file() for pattern in ('*.safetensors', '*.bin')
        for path in snapshot.glob(pattern)
    ):
        raise SystemExit('Prepared snapshot incomplete; no copy or download attempted')
if any((target / name).exists() for name in names):
    raise SystemExit('Destination already exists; inspect it instead of overwriting')
target.mkdir(parents=True, exist_ok=True)
for name in names:
    shutil.copytree(source / name, target / name, symlinks=True, copy_function=os.link)
print('Dedicated cache prepared without downloading duplicate model weights.')
PY
make demo-up DEPLOY_ARGS='--env-file .local/demo-local.env --project eka-demo-local'
docker compose --project-name eka-demo-local --env-file .local/demo-local.env \
  -f infra/compose/deploy.compose.yaml --profile tools run --rm bootstrap-admin
```

Open **http://localhost:8081**. This mode uses real embeddings, BM25 and BGE reranking,
with explicit fake generation. A missing cache fails startup preparation; it does
not fall back to fake models. Upload the synthetic document in this new project
rather than copying a fake-model index.

## Live generation

This is an **operator boundary**, not a paid-call quick-start command. Neither the
README nor this guide authorizes a DeepSeek request. The completed release smoke
approval/ledger is closed; do not reopen or reset it. No Luna call is involved.

For a future approved run, create the distinct `.local/demo-live.env` (`mode = 'live'`)
and prepare the real-model cache. Record synthetic-data scope, maximum HTTP attempts
including retries, token reservations and USD cap before enabling traffic. Provision
the key privately, verify current model metadata/rates, and bind the runtime cost
configuration to that scope; the demo wrapper does not implement a new cumulative
smoke ledger. Use an explicitly approved direct-Compose procedure with required
migrations/bootstrap and `LLM_PROVIDER=deepseek`, the approved release model/thinking
settings, synthetic acknowledgment and external inference enabled. Never put keys
in argv, Docker build args or recorded terminal output.

`make demo-up` continues to force external inference off even if env flags say
otherwise. It cannot be used to bypass this boundary. Apply the
[deployment security guidance](deployment.md), including TLS for nonlocal access,
and [ADR0010](../adr/0010-explicit-deployment-deepseek-model.md). Mode 3 has its own index,
volumes, port 8082 and subnet; no automatic fake/real index conversion is provided.

## Inspect a synthetic source and answer

In the chosen offline mode:

1. Log in as the bootstrapped admin. Open **Tài liệu → Tải tài liệu lên**.
2. Upload `data/synthetic/sources/general/GEN-HBK-001_v2.md`, enter a title and select
   **All users**. Wait for **Sẵn sàng**; inspect the processing job if it fails.
   Do not upload superseded v1 as another independent active policy or call this
   manual document set the frozen benchmark index.
3. Open **Cuộc trò chuyện mới** and ask: “Khung giờ lõi (Core Hours) hằng ngày là từ
   mấy giờ đến mấy giờ?” The source's §2.1 says 10:00–16:00, including a flexible
   60-minute lunch break within 11:30–13:30. This is a verified source fact, not a
   promise of the fake provider's wording. Fake generation returns a deterministic
   context snippet; compare the actual response and its citation with the source.
4. Open the citation/source download and compare its supporting text. Metadata and
   progress can arrive first; answer events follow complete response validation and
   persistence, not provider token streaming.
5. Optionally create a regular user in **Quản lý người dùng** to inspect access to public
   documents. Do not explicitly assign the implicit `all` group. A real restricted
   ACL demo additionally requires a restricted group/document and verified sessions;
   do not claim that test was performed merely from the public walkthrough.

Health checks do not invoke inference. Choose the matching mode port:

```sh
curl --fail http://localhost:8080/api/v1/health/ready  # fake
# local mode: http://localhost:8081/api/v1/health/ready
```

## Stop, restart and record your own demo

Use the env/project/profile corresponding to the running mode:

```sh
make demo-down DEPLOY_ARGS='--env-file .local/demo-fake.env --project eka-demo-fake --test-profile'
# Real retrieval with fake generation:
make demo-down DEPLOY_ARGS='--env-file .local/demo-local.env --project eka-demo-local'
```

Shutdown preserves volumes. Repeat the same `demo-up` command to restart; preserve
the same private service/JWT secrets. Do not add `-v`/`--volumes` when retaining data.
Do not share index/database volumes between modes, even when vector dimensions match.

For a later manual macOS recording, press **Shift–Command–5** and select the browser
area. Keep password entry, env files, DevTools authorization headers and account
information out of frame. Label fake/model/provider modes honestly and distinguish
historical measurements from current manual operation. The owner will provide the
actual video/screenshots later; this guide adds no placeholder media link.
