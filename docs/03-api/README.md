# API и интеграции · Fleet AI · Платформа интеграций

[Все разделы](../README.md)

В оркестраторе предусмотрены GET /health, GET /v1/models и POST /v1/chat. Наличие названия интеграции в плане не подтверждает работающий доступ к ней. Сверьте реализацию в реестре инструментов.

## Проверить по исходникам

- [services/orchestrator/app/main.py](../../services/orchestrator/app/main.py)
- [services/mcp-hub/app/server.py](../../services/mcp-hub/app/server.py)

## Материалы

- [docs/INTEGRATIONS.md](../INTEGRATIONS.md)
- [knowledge/arvento/API_NOTES.md](../../knowledge/arvento/API_NOTES.md)
- [knowledge/documents/README.md](../../knowledge/documents/README.md)
- [knowledge/fuel/README.md](../../knowledge/fuel/README.md)
- [knowledge/geo/GOOGLE_MAPS.md](../../knowledge/geo/GOOGLE_MAPS.md)
- [knowledge/market/README.md](../../knowledge/market/README.md)
- [knowledge/metabase/API_NOTES.md](../../knowledge/metabase/API_NOTES.md)
- [knowledge/notifications/README.md](../../knowledge/notifications/README.md)
- [knowledge/traccar/API_NOTES.md](../../knowledge/traccar/API_NOTES.md)
- [knowledge/wialon/API_NOTES.md](../../knowledge/wialon/API_NOTES.md)

<!-- tsm:facts:start -->
У оркестратора сверяйте `GET /health`, `GET /v1/models` и `POST /v1/chat`.
<!-- tsm:facts:end -->
