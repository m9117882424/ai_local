#!/usr/bin/env python3
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = ROOT / ".env"
TEMPLATE = ROOT / "config" / "litellm" / "config.template.yaml"
OUTPUT = ROOT / "config" / "litellm" / "config.generated.yaml"


def load_env(path: Path) -> dict[str, str]:
    data = dict(os.environ)
    if not path.exists():
        return data
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        data.setdefault(k.strip(), v.strip())
    return data


def provider_block(alias: str, provider: str, model: str, key_env: str) -> str:
    return f"""
  - model_name: {alias}
    litellm_params:
      model: {provider}/{model}
      api_key: os.environ/{key_env}
"""


env = load_env(ENV_FILE)
text = TEMPLATE.read_text(encoding="utf-8")

openai_block = ""
if env.get("OPENAI_API_KEY") and env.get("OPENAI_MODEL"):
    openai_block = provider_block("openai-primary", "openai", env["OPENAI_MODEL"], "OPENAI_API_KEY")

anthropic_block = ""
if env.get("ANTHROPIC_API_KEY") and env.get("ANTHROPIC_MODEL"):
    anthropic_block = provider_block("claude-primary", "anthropic", env["ANTHROPIC_MODEL"], "ANTHROPIC_API_KEY")

text = text.replace("__OPENAI_BLOCK__", openai_block)
text = text.replace("__ANTHROPIC_BLOCK__", anthropic_block)
OUTPUT.write_text(text, encoding="utf-8")
print(f"Generated {OUTPUT}")
