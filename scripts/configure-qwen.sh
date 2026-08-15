#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
set -a; source .env; set +a

if ! command -v qwen >/dev/null 2>&1; then
  echo "Qwen Code is not installed. Install with: npm i @qwen-code/qwen-code@latest -g" >&2
  exit 1
fi

mkdir -p "$HOME/.qwen"
python3 - <<'PY'
import json, os
from pathlib import Path
models=[{
  "id":"local-coder",
  "name":"Fleet AI — Local Coder",
  "baseUrl":f"http://127.0.0.1:{os.getenv('LITELLM_PORT','4000')}/v1",
  "envKey":"FLEET_AI_KEY"
}]
if os.getenv("OPENAI_API_KEY") and os.getenv("OPENAI_MODEL"):
    models.append({"id":"openai-primary","name":"Fleet AI — OpenAI","baseUrl":f"http://127.0.0.1:{os.getenv('LITELLM_PORT','4000')}/v1","envKey":"FLEET_AI_KEY"})
if os.getenv("ANTHROPIC_API_KEY") and os.getenv("ANTHROPIC_MODEL"):
    models.append({"id":"claude-primary","name":"Fleet AI — Claude","baseUrl":f"http://127.0.0.1:{os.getenv('LITELLM_PORT','4000')}/v1","envKey":"FLEET_AI_KEY"})
settings={
  "modelProviders":{"openai":{"protocol":"openai","models":models}},
  "mcpServers":{"fleet-ai":{"httpUrl":f"http://127.0.0.1:{os.getenv('MCP_PORT','8000')}/mcp"}},
  "security":{"auth":{"selectedType":"openai"}},
  "model":{"name":"local-coder"},
}
p=Path.home()/".qwen"/"settings.json"
p.write_text(json.dumps(settings,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
p.chmod(0o600)
print(f"Qwen settings written to {p}")
PY
printf '\nBefore running qwen:\n  export FLEET_AI_KEY=%q\n' "$LITELLM_MASTER_KEY"
