# Start, log in and record your own demo

This guide starts a local stack with real cached BGE retrieval and **explicit fake
generation**. It sends no DeepSeek/Luna request. This mode demonstrates application
flows; its deterministic answers are not new quality evidence. The previously
approved real Flash smoke is complete and its egress remains closed. Any future
live-provider demo requires a fresh calls/cost approval and separate operational
controls; do not reopen the old smoke ledger.

Requirements: Docker running, Python3.12, `make`, sufficient image/cache disk and
prepared BGE-M3/reranker weights. Read the [deployment runbook](deployment.md).
Use localhost consistently, including login, because origin/cookie checks are exact.

## One-time private preparation

From the repository root, this creates a new env file and refuses to overwrite an
existing one. Generated service secrets stay in that file and are not printed.
Existing `.local/deploy.env` users should preserve their service/JWT secrets and
explicitly set the offline/provider/cache values below instead of recreating it.

```sh
cd '/Users/nguyenducphat/Enterprise Knowledge Assistant (EKA)'
python3 - <<'PY'
from pathlib import Path
import os, secrets
root = Path.cwd()
private = root / '.local'
private.mkdir(exist_ok=True, mode=0o700)
os.chmod(private, 0o700)
values = {
    'EKA_POSTGRES_PASSWORD': secrets.token_urlsafe(32),
    'EKA_MINIO_PASSWORD': secrets.token_urlsafe(32),
    'JWT_SECRET': secrets.token_urlsafe(48),
    'LLM_PROVIDER': 'fake',
    'ALLOW_EXTERNAL_LLM': 'false',
    'ALLOW_EXTERNAL_JUDGE': 'false',
    'DEEPSEEK_API_KEY': '',
    'EKA_DEPLOY_LLM_MODEL': 'deepseek-flash',
    'EKA_DEPLOY_LLM_THINKING_MODE': 'disabled',
}
text = Path('infra/compose/deploy.env.example').read_text()
lines = [line.split('=', 1)[0] + '=' + values[line.split('=', 1)[0]]
         if '=' in line and line.split('=', 1)[0] in values else line
         for line in text.splitlines()]
lines.append('EKA_MODEL_CACHE=' + str(private / 'model-cache'))
fd = os.open(private / 'deploy.env', os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, 'w') as f:
    f.write('\n'.join(lines) + '\n')
print('Private offline env created; no credentials printed.')
PY
```

Reuse already downloaded weights without downloading a second model. On this Mac,
the following copies only the two Hub model directories into a dedicated HF_HOME,
using hard links for bytes and preserving internal symlinks. It requires the same
filesystem and refuses to overwrite existing destination model directories. If your
cache is elsewhere, change `source`; do not mount an entire home/token store.

```sh
python3 - <<'PY'
from pathlib import Path
import os, shutil
source = Path.home() / '.cache/huggingface/hub'
target = Path('.local/model-cache/hub')
target.mkdir(parents=True, exist_ok=True)
for name in ('models--BAAI--bge-m3', 'models--BAAI--bge-reranker-v2-m3'):
    if not (source / name).is_dir():
        raise SystemExit('Prepared source model cache missing; no download attempted')
    shutil.copytree(source / name, target / name, symlinks=True, copy_function=os.link)
print('Prepared dedicated cache; no network calls or duplicate weight download.')
PY
```

## Start and log in

```sh
make demo-up DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy'
docker compose --project-name eka-deploy --env-file .local/deploy.env -f infra/compose/deploy.compose.yaml --profile tools run --rm bootstrap-admin
open http://localhost:8080
```

Bootstrap prompts for email, display name and password; use a strong password and
keep it private. Log in with exactly that email/password. Existing accounts and
passwords are preserved if bootstrap is repeated. No published default credentials
exist. `demo-up` builds, starts dependencies, migrates, then starts the application;
it forces external inference/judge off even if the shell contains other settings.
If the shell exports deployment variables, clear conflicting values first so they
do not override the private env file. Readiness can be checked without inference:

```sh
curl --fail http://localhost:8080/api/v1/health/ready
```

A lightweight alternative for UI tests only adds `--test-profile` to both make
commands and `-f infra/compose/deploy.test.compose.yaml` to the bootstrap command.
That mode uses fake local models too; label it explicitly in any recording.

## Manual demo sequence

1. Log in as the bootstrapped admin; hide password entry from the recording.
2. Open **Tài liệu → Tải tài liệu lên**. Upload the existing synthetic source
   `data/synthetic/sources/general/GEN-HBK-001_v2.md`; set a title and select
   **All users** for this public synthetic demonstration. Wait for **Sẵn sàng**;
   open processing details if ingestion fails. Do not upload superseded v1 as
   another independent active policy or claim that this manual upload is the
   frozen Phase7 evaluation index.
3. Open **Cuộc trò chuyện mới**, ask a concrete question from the uploaded handbook,
   observe progress/stream delivery and open a citation/source download. With fake
   generation the answer is a deterministic context snippet, not DeepSeek output.
4. Demonstrate a clearly unsupported question and inspect the actual response;
   report what the offline provider does rather than editing a success into video.
5. Optional ACL demonstration: create a regular `user` in **Người dùng** without
   assigning the implicit `all` group. In a separate browser session, show access
   to the public document. Restricted group creation/membership is an admin API
   operation; do not claim an ACL-denial demonstration unless you actually prepare
   a restricted group/document and verify both sessions. Historical live ACL
   evidence remains in the acceptance report.
6. Show the accepted evaluation/limitations documents separately. Keep the boundary
   between historical measured results and this current manual demonstration clear.

On macOS press **Shift–Command–5**, choose the browser area and start/stop recording.
Do not capture the private env, tokens, DevTools network headers or real personal
information. The owner will supply the actual video later; no placeholder URL is
published by this release.

## Stop and restart

```sh
make demo-down DEPLOY_ARGS='--env-file .local/deploy.env --project eka-deploy'
# Later: repeat demo-up with the same env/project; do not regenerate passwords.
```

`demo-down` preserves database/documents/index volumes. Do not add `--volumes`/`-v`
or recreate secrets when you want to keep accounts and documents. A port8080 or
subnet conflict requires an explicit env change; do not stop unrelated containers.
Resource measurements include worker memory pressure/swap; allow adequate Docker
memory. Cloud2OCPU/12GB capacity is a forecast, not a guarantee.
