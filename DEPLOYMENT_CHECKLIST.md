# Deployment checklist — Fleet AI v0.1

## Host
- [ ] Ubuntu 24.04 LTS or explicitly tested equivalent.
- [ ] GPU is visible in `nvidia-smi` for local mode.
- [ ] RAM >= 64 GB for 30B-class pilot.
- [ ] Persistent disk >= 300 GB.
- [ ] SSH keys configured; password SSH disabled where possible.

## Platform
- [ ] `sudo ./scripts/bootstrap-host.sh`
- [ ] `make init`
- [ ] `.env` permissions = 600.
- [ ] `./scripts/preflight.sh` passes.
- [ ] `make up` passes.
- [ ] `make smoke` passes.

## Credentials
- [ ] Wialon pilot token is least-privilege/read-only where possible.
- [ ] Arvento credentials tested.
- [ ] Google Maps server key has IP + API restrictions.
- [ ] OpenAI/Anthropic keys are optional and kept only in `.env`/secret store.
- [ ] Petrol/Shell/Turpak API contracts are added only from verified provider material.

## Local model
- [ ] GGUF provenance/license reviewed.
- [ ] Model copied to `models/model.gguf`.
- [ ] `make up-local` succeeds.
- [ ] `curl 127.0.0.1:8080/health` succeeds.
- [ ] Token speed and VRAM usage recorded.

## Agent
- [ ] Qwen Code installed.
- [ ] `make qwen-config` executed.
- [ ] `/mcp` shows Fleet AI server.
- [ ] `/model` shows expected routes.
- [ ] Fleet read-only acceptance test passes.
- [ ] Coding regression-test acceptance task passes.

## Security
- [ ] No database/API ports are exposed on 0.0.0.0.
- [ ] Remote access is via SSH tunnel/Tailscale/WireGuard.
- [ ] No secrets in Git history.
- [ ] No production write tools are enabled.
