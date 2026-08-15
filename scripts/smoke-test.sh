#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
set -a; source .env; set +a

check() {
  local name="$1" url="$2"
  if curl -fsS --max-time 10 "$url" >/dev/null; then
    echo "OK   $name"
  else
    echo "FAIL $name ($url)" >&2
    return 1
  fi
}

check "Qdrant" "http://127.0.0.1:${QDRANT_PORT:-6333}/healthz"
check "MinIO" "http://127.0.0.1:${MINIO_API_PORT:-9000}/minio/health/live"
check "Orchestrator" "http://127.0.0.1:${ORCHESTRATOR_PORT:-8010}/health"

curl -fsS --max-time 10 \
  -H "Authorization: Bearer ${LITELLM_MASTER_KEY}" \
  "http://127.0.0.1:${LITELLM_PORT:-4000}/v1/models" >/dev/null \
  && echo "OK   LiteLLM" || echo "WARN LiteLLM model endpoint unavailable"

if docker compose ps llama --status running | grep -q llama; then
  check "llama.cpp" "http://127.0.0.1:${LLAMA_PORT:-8080}/health"
fi

echo "MCP transport is bound at http://127.0.0.1:${MCP_PORT:-8000}/mcp"
