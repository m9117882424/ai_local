# Fleet AI Platform

Provider-independent AI platform for software development, fleet/fuel analytics, BI, document processing, automation and research.

The first deployment target is a rented NVIDIA GPU host. The same repository can later run on an owned workstation/server.

## Current scope — v0.1 bootstrap

### AI core
- local GGUF inference through `llama.cpp` + CUDA;
- LiteLLM as the OpenAI-compatible model gateway;
- optional OpenAI and Anthropic routes configured only through environment variables;
- Qwen Code as the first interactive coding-agent host;
- MCP Hub for typed domain tools;
- Orchestrator API skeleton.

### Data foundation
- PostgreSQL + PostGIS;
- Redis;
- Qdrant for retrieval memory;
- MinIO for future artifacts;
- MDM tables for canonical vehicles/drivers/external IDs;
- versioned metric catalog;
- AI memory/decision tables and tool audit.

### Pilot integrations
Read-only tools are implemented for:
- Wialon: token login, unit search, unit lookup;
- Arvento: `GetVehicleInfo`, `GetNodes`, `GetVehicleStatusJSON`;
- Google Maps Platform: geocoding, reverse geocoding, route calculation.

Fuel is a single domain containing **Petrol, Shell and Turpak**. Their real API contracts are deliberately not invented; adapters are added only from verified provider documentation/traffic samples.

### Planned platform capabilities
- full-stack sites and dashboards (FastAPI/Next.js/React/TypeScript);
- Playwright visual/E2E testing;
- Metabase creation and management;
- OCR/document/Excel/PDF workflows;
- notifications, scheduler, rules and incidents;
- Traccar, 1C and enterprise adapters;
- news/research;
- forecasting/anomaly detection;
- market research/backtesting/paper trading;
- centralized Control Center.

See `docs/ARCHITECTURE.md` and `docs/ROADMAP.md`.

## Security first

The repository must contain **no credentials or production data**. `.env` is ignored. Provider tokens/PINs stay inside adapters and are never intentionally returned to an LLM.

The bootstrap binds administrative ports to `127.0.0.1`. Use SSH tunnels/Tailscale/WireGuard for remote access.

Read `docs/SECURITY.md` before adding write-capable tools.

## Pilot server

Recommended starting point:

```text
Ubuntu 24.04 LTS
NVIDIA A40 48 GB or RTX A6000 48 GB
12–16 vCPU
64 GB RAM or more
300–500 GB persistent NVMe
```

Cloud-only operation is also possible without local inference: start the core and route through OpenAI/Claude via LiteLLM.

## Quick deployment

Clone to the target server:

```bash
git clone https://github.com/m9117882424/ai_local.git /opt/fleet-ai
cd /opt/fleet-ai
```

Install Docker and, when an NVIDIA driver is already present, NVIDIA Container Toolkit:

```bash
sudo ./scripts/bootstrap-host.sh
```

Generate local secrets/config:

```bash
make init
nano .env
```

Run checks:

```bash
make validate
make preflight
```

Start the core without the local GPU model:

```bash
make up
make status
make smoke
```

Optional BI:

```bash
make up-bi
```

## Local coding model

Place a reviewed GGUF model at:

```text
models/model.gguf
```

or use:

```bash
./scripts/download-model.sh <huggingface-repo> <file.gguf> model.gguf
```

Then:

```bash
make up-local
curl http://127.0.0.1:8080/health
```

`LOCAL_CONTEXT_SIZE` starts at 65536 intentionally. We increase it only after measuring VRAM and throughput on the selected GPU.

## Cloud model routes

Add only locally in `.env`:

```dotenv
OPENAI_API_KEY=...
OPENAI_MODEL=<model available to the account>

ANTHROPIC_API_KEY=...
ANTHROPIC_MODEL=<model available to the account>
```

Then regenerate the gateway config:

```bash
make render
```

No OpenAI/Claude model name is hard-coded in the repository because provider catalogs change faster than platform code.

## Qwen Code

Install Qwen Code on the server or workstation:

```bash
npm i @qwen-code/qwen-code@latest -g
```

Generate user settings for the Fleet AI gateway and MCP Hub:

```bash
make qwen-config
```

The script prints the environment variable required for the LiteLLM master key. Start `qwen`, then inspect `/model` and `/mcp`.

## API credentials

Configure only in `.env`:

```dotenv
WIALON_TOKEN=...

ARVENTO_USERNAME=...
ARVENTO_PIN1=...
ARVENTO_PIN2=...

GOOGLE_MAPS_SERVER_KEY=...
```

For Google Maps, restrict the server key by server IP and enabled APIs.

## Useful commands

```bash
make init        # create .env and generated gateway config
make validate    # static checks/tests prerequisites
make preflight   # host/runtime checks
make up          # core services
make up-local    # core + local GPU inference profile
make up-bi       # core + Metabase profile
make up-all      # all current profiles
make status
make logs
make smoke
make down
```

## Repository layout

```text
.
├── AGENTS.md
├── QWEN.md
├── compose.yaml
├── config/
├── db/init/
├── docs/
├── knowledge/
├── models/              # ignored except .gitkeep
├── scripts/
├── services/
│   ├── mcp-hub/
│   ├── orchestrator/
│   └── dev-runner/
├── templates/project/
└── workspaces/          # ignored except .gitkeep
```

## First acceptance sequence

1. Core smoke test.
2. Wialon/Arvento read-only tool test.
3. Google Maps test.
4. Local model benchmark.
5. Coding-agent exam on a disposable copy/worktree of a real project.
6. Run the same task through local/OpenAI/Claude routes and record quality, time and cost.

Detailed criteria are in `docs/ACCEPTANCE_TESTS.md`.

[Документация проекта · 10 разделов](docs/README.md)
