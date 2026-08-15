# Fleet AI Platform architecture

## Goal

Build a provider-independent AI engineering and analytics platform that can develop and test software, query fleet/fuel systems, create dashboards/reports, process documents, monitor operations and run research workflows while keeping credentials and production writes behind controlled adapters.

## Logical architecture

```text
Users / Control Center / Qwen Code / API clients
                     |
               Orchestrator
                     |
        +------------+-------------+
        |                          |
   Model Gateway                 MCP Hub
        |                          |
 Local models / OpenAI / Claude   +-- Fleet: Wialon / Arvento / Traccar
                                   +-- Fuel: Petrol / Shell / Turpak
                                   +-- Geo: Google Maps / PostGIS
                                   +-- BI: PostgreSQL / Metabase
                                   +-- Dev: Git / Docker / Playwright / shell sandbox
                                   +-- Docs: OCR / Excel / PDF
                                   +-- Research: web / news
                                   +-- Market: data / backtest / forecast
                                   +-- Notifications / scheduler
                     |
                 Data layer
        PostgreSQL/PostGIS + Qdrant + Redis + MinIO
```

## Core design decisions

### 1. Model Gateway
All LLM traffic goes through one OpenAI-compatible gateway. Local models, OpenAI/Codex-class models and Claude can be swapped/routed without changing domain adapters.

### 2. MCP/Tool boundary
Agents never receive Wialon tokens, Arvento PINs, Google API keys or fuel-provider credentials. The adapter owns authentication and returns normalized data.

### 3. MDM before analytics
A vehicle can have IDs in Wialon, Arvento, Traccar, Petrol, Shell, Turpak and 1C. `core.vehicle_external_ids` maps them to one canonical vehicle. Plate text is an attribute, not the universal primary key.

### 4. Metric catalog
Mileage, efficiency, idle time, useful work and fuel consumption are versioned definitions. Dashboards, Excel exports, Metabase and agents should reference the same metric definition.

### 5. Data pipeline layers

```text
raw -> staging -> core -> analytics
```

- `raw`: immutable-ish source payloads / ingestion tables.
- `staging`: normalized and quality-checked source data.
- `core`: canonical entities and business facts.
- `analytics`: query-optimized marts/views/materialized views.

### 6. Memory is retrieval, not autonomous weight training
The agent accumulates approved decisions, incidents, fixes and project knowledge. Automatic fine-tuning on self-generated outputs is intentionally excluded. Fine-tuning can later use curated accepted tasks/patches.

### 7. Approval boundary
Read operations, research and sandboxed development can be autonomous. Production writes, external communications with side effects, destructive actions and live trades require explicit approval mechanisms.

## Agent roles

Roles are orchestration profiles, not necessarily separate models:
- Developer / Backend / Frontend
- Fleet Engineer
- Data Analyst
- BI Engineer
- Document Analyst / Vision
- Research / News Analyst
- Market Research / Quant / Risk
- Infrastructure Engineer
- Reviewer / Tester

## v0.1 runtime

The bootstrap deploys:
- PostgreSQL + PostGIS
- Redis
- Qdrant
- MinIO
- LiteLLM gateway
- MCP Hub
- Orchestrator skeleton
- optional llama.cpp CUDA server
- optional Metabase
- optional dev runner with Qwen Code and Playwright

Later phases add workflow workers, notification delivery, OCR/vision workers, observability and the web Control Center.
