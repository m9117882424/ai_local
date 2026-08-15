#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

fail=0
for cmd in docker python3 openssl curl; do
  if ! command -v "$cmd" >/dev/null; then echo "MISSING: $cmd"; fail=1; fi
done

if command -v docker >/dev/null; then
  docker version >/dev/null || { echo "Docker daemon unavailable"; fail=1; }
  docker compose version || fail=1
fi

[[ -f .env ]] || { echo "MISSING: .env (run make init)"; fail=1; }
[[ -f config/litellm/config.generated.yaml ]] || { echo "MISSING: generated LiteLLM config (run make render)"; fail=1; }

if command -v nvidia-smi >/dev/null; then
  echo "GPU:"
  nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader || fail=1
else
  echo "GPU: not detected; cloud-only mode is still usable."
fi

if [[ -f .env ]]; then
  set -a; source .env; set +a
  if [[ -n "${WIALON_TOKEN:-}" ]]; then echo "Wialon credentials: configured"; else echo "Wialon credentials: not configured"; fi
  if [[ -n "${ARVENTO_USERNAME:-}" && -n "${ARVENTO_PIN1:-}" && -n "${ARVENTO_PIN2:-}" ]]; then echo "Arvento credentials: configured"; else echo "Arvento credentials: not configured"; fi
  if [[ -n "${GOOGLE_MAPS_SERVER_KEY:-}" ]]; then echo "Google Maps: configured"; else echo "Google Maps: not configured"; fi
  if [[ -n "${PETROL_API_BASE_URL:-}" ]]; then echo "Petrol: endpoint configured"; else echo "Petrol: adapter reserved, API contract not configured"; fi
fi

exit "$fail"
