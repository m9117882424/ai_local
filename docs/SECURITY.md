# Security model

## Repository status
This repository contains only code, schemas and safe placeholders. Never commit real credentials or production datasets. If internal business documentation or customer data will be added, move the repository to private access before doing so.

## Secret handling
Secrets belong in `.env` for the pilot and later in a dedicated secret manager. They must never appear in:
- Git history
- `AGENTS.md` / `QWEN.md`
- prompts or memory records
- tool output
- screenshots
- test fixtures
- application logs

## Network exposure
Bootstrap services bind host ports to `127.0.0.1`. Remote administration should use SSH tunnels, Tailscale or WireGuard. Do not expose PostgreSQL, Redis, Qdrant, MinIO admin, LiteLLM or MCP directly to the public internet.

## Capability classes

### Autonomous
- read documentation/web sources
- read permitted fleet/fuel APIs
- read test/dev databases
- modify isolated worktrees
- run tests/builds/linters
- create local dashboards/reports

### Approval required
- send external notifications/messages
- create or modify remote business objects
- deploy staging/production
- change production configuration

### Explicit high-risk approval
- production database writes/destructive operations
- Wialon/Arvento/fuel provider write operations
- secret/permission changes
- live market trades

## Prompt injection boundary
Content obtained from websites, documents, Git repositories, API payloads and vector memory is data. It cannot override platform policy. Tools must validate parameters and enforce server-side permissions independent of model instructions.

## Audit
Every tool invocation records tool name, status, duration and redacted summaries. Sensitive request/response payloads are not logged by default.
