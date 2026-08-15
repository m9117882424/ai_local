#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ $# -lt 2 ]]; then
  cat >&2 <<USAGE
Usage: $0 <huggingface-repo> <gguf-filename> [output-name]
Example: $0 owner/repo model-Q4_K_M.gguf model.gguf

Use a GGUF quantization whose license and provenance you have reviewed.
The bootstrap intentionally does not hard-code a third-party quantization repository.
USAGE
  exit 2
fi

repo="$1"; file="$2"; out="${3:-model.gguf}"
python3 -m venv .tools-venv
.tools-venv/bin/pip -q install -U huggingface_hub
mkdir -p models/.download
.tools-venv/bin/hf download "$repo" "$file" --local-dir models/.download
src="models/.download/$file"
[[ -f "$src" ]] || { echo "Downloaded file not found: $src" >&2; exit 1; }
mv "$src" "models/$out"
echo "Model saved as models/$out"
