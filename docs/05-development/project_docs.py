"""Handbook assertions extracted from project sources."""
from freshness import read, require

RULES = {'api': ('services/orchestrator/app/main.py',
         ['@app.get("/health")', '@app.get("/v1/models")', '@app.post("/v1/chat")'],
         'У оркестратора сверяйте `GET /health`, `GET /v1/models` и `POST /v1/chat`.',
         ['docs/INTEGRATIONS.md']),
 'guides': ('services/mcp-hub/app/server.py',
            ['def system_capabilities(', 'def wialon_list_units(', 'def wialon_get_unit('],
            'Начните с `system_capabilities`. Для просмотра списка объектов предусмотрен '
            '`wialon_list_units`, для отдельного объекта — `wialon_get_unit`.',
            ['docs/ACCEPTANCE_TESTS.md', 'services/mcp-hub/app/adapters/*.py']),
 'ops': ('Makefile',
         ['validate:', './scripts/validate-package.sh', 'preflight:', './scripts/preflight.sh'],
         'Для проверки комплекта используйте `make validate`. Готовность узла проверяется отдельно '
         'через `make preflight`.',
         ['scripts/validate-package.sh', 'scripts/preflight.sh', 'DEPLOYMENT_CHECKLIST.md'])}


WATCH = {area: [item[0], *item[3]] for area, item in RULES.items()}


def facts():
    blocks = {}
    for area, (path, fragments, paragraph, _) in RULES.items():
        source = read(path)
        for fragment in fragments:
            require(fragment in source, f"{area}: {path} no longer matches {fragment!r}")
        blocks[area] = paragraph
    return blocks
