#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ -f .env ]]; then
  echo ".env already exists; not overwriting"
  exit 0
fi
cp .env.example .env

rand_hex() { openssl rand -hex "$1"; }
python3 - <<PY
from pathlib import Path
p=Path('.env')
s=p.read_text()
repls={
 'CHANGE_ME_DB_PASSWORD':'$(rand_hex 24)',
 'CHANGE_ME_MINIO_PASSWORD':'$(rand_hex 24)',
 'CHANGE_ME_LITELLM_KEY':'sk-fleet-$(rand_hex 24)',
 'CHANGE_ME_INTERNAL_KEY':'fleet-internal-$(rand_hex 24)',
}
for a,b in repls.items(): s=s.replace(a,b)
p.write_text(s)
PY
chmod 600 .env
./scripts/render-litellm-config.py
printf '\nCreated .env with random local secrets. Add API credentials manually.\n'
