#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python3 -m compileall -q services
python3 - <<'PY'
from pathlib import Path
required=[
 '.env.example','compose.yaml','README.md','AGENTS.md','QWEN.md',
 'services/mcp-hub/app/server.py','services/orchestrator/app/main.py',
 'db/init/003_master_data.sql','config/litellm/config.template.yaml',
 'docs/ARCHITECTURE.md','docs/SECURITY.md','docs/ACCEPTANCE_TESTS.md'
]
missing=[p for p in required if not Path(p).exists()]
if missing: raise SystemExit(f"Missing: {missing}")
print("Required files: OK")
PY

if command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
  if [[ ! -f .env ]]; then cp .env.example .env.validation; ENVFILE=.env.validation; else ENVFILE=.env; fi
  # Compose interpolation/static config check. Replace placeholders in a temporary env if necessary.
  if [[ "$ENVFILE" == ".env.validation" ]]; then
    sed -i 's/CHANGE_ME_DB_PASSWORD/testdbpass/g; s/CHANGE_ME_MINIO_PASSWORD/testminiopass/g; s/CHANGE_ME_LITELLM_KEY/sk-test/g; s/CHANGE_ME_INTERNAL_KEY/test-internal/g' "$ENVFILE"
    docker compose --env-file "$ENVFILE" config -q
    rm -f "$ENVFILE"
  else
    docker compose config -q
  fi
  echo "Docker Compose config: OK"
else
  echo "Docker Compose validation skipped (docker unavailable)."
fi
