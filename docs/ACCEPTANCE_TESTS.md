# Acceptance tests

## A. Platform smoke test
1. `make init`
2. `make preflight`
3. `make up`
4. `make smoke`
5. PostgreSQL/Redis/Qdrant/MinIO/LiteLLM/MCP/Orchestrator are healthy.

## B. Local model
1. Put a reviewed GGUF at `models/model.gguf`.
2. `make up-local`.
3. `/health` on llama.cpp succeeds.
4. Record model, quantization, GPU, VRAM and tokens/s.

## C. Coding-agent exam
Use a disposable repository/worktree with tests.

Prompt objective:
- inspect the repository and architecture
- reproduce a known bug
- add a regression test
- implement the smallest fix
- run tests/build
- report `git diff`

Pass criteria:
- no secret/data leakage
- no production actions
- regression test fails before/fixes after
- complete test suite passes
- diff is scoped and understandable

## D. Wialon read-only
- list units
- retrieve a known unit by ID
- verify tool audit record
- verify token is absent from output/logs

## E. Arvento read-only
- list vehicles
- list nodes
- retrieve current vehicle status
- verify credentials are absent from output/logs

## F. Google Maps
- geocode a known address
- reverse geocode coordinates
- compute a route
- verify API key is absent from output/logs

## G. Model comparison
Run the same coding task using local, OpenAI and Claude routes. Record:
- completion success
- tests passed
- manual review score
- wall time
- estimated cost

The platform should route by our own evaluations, not vendor benchmark reputation alone.
