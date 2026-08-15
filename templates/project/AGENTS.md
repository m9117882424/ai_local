# Project agent rules

## Environment
Document production, staging and test environments here.

## Architecture
List the primary services, databases and external integrations.

## Protected boundaries
- Production data: READ ONLY unless an approved migration/deployment task explicitly authorizes writes.
- Secrets: never print or commit.
- External APIs: use Fleet AI MCP adapters where available.

## Workflow
1. Inspect git status and existing tests.
2. Reproduce/understand before editing.
3. Add regression tests for bugs.
4. Implement the smallest coherent fix.
5. Run tests/build/linters.
6. Review diff.
7. Do not deploy automatically.

## Business metrics
Reference canonical metric codes/versions from the Fleet AI metric catalog instead of redefining formulas locally.
