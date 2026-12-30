# Разработка и тестирование · Fleet AI · Платформа интеграций

[Все разделы](../README.md)

Выполните make validate и проверьте парсеры на тестовых данных. В журнале отдельно отметьте, прошла ли проверка Docker Compose или была пропущена.

### Проверка в Woodpecker

Для проверки документации запустите из корня чистой копии с Git, Bash и Python 3.10+ команду `woodpecker-cli exec --local --backend-engine local --pipeline-event manual docs/05-development/woodpecker.yml`. При обновлении исходников сверяйте также профильные тесты проекта. Проверка документов не обращается к сервисам.

[Валидатор](../05-development/check_docs.py) · [Конфигурация Woodpecker](../05-development/woodpecker.yml)

## Проверить по исходникам

- [scripts/validate-package.sh](../../scripts/validate-package.sh)
- [services/mcp-hub/tests/test_arvento_parser.py](../../services/mcp-hub/tests/test_arvento_parser.py)

## Материалы

- [docs/ACCEPTANCE_TESTS.md](../ACCEPTANCE_TESTS.md)
