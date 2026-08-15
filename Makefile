SHELL := /bin/bash

.PHONY: init render validate preflight up up-local up-bi up-all status logs smoke down qwen-config

init:
	./scripts/generate-env.sh
	./scripts/render-litellm-config.py

render:
	./scripts/render-litellm-config.py

validate:
	./scripts/validate-package.sh

preflight:
	./scripts/preflight.sh

up: render
	docker compose up -d --build postgres redis qdrant minio litellm mcp-hub orchestrator

up-local: render
	docker compose --profile local-ai up -d --build

up-bi: render
	docker compose --profile bi up -d --build

up-all: render
	docker compose --profile local-ai --profile bi --profile devtools up -d --build

status:
	docker compose ps

logs:
	docker compose logs -f --tail=200

smoke:
	./scripts/smoke-test.sh

qwen-config:
	./scripts/configure-qwen.sh

down:
	docker compose down
