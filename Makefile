.DEFAULT_GOAL := help
-include .env
export

.PHONY: help setup env up down reset ps logs psql lint test test-integration

help: ## List available commands
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*## "}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'

setup: ## Install Python dependencies
	uv sync

env: ## Create .env with random secrets (only if missing)
	@sh scripts/init_env.sh

up: env ## Start the stack and wait until every service is healthy
	docker compose up -d --wait

down: ## Stop the stack (keeps data)
	docker compose down

reset: ## Stop the stack and delete all its data
	docker compose down -v

ps: ## Show service status
	docker compose ps

logs: ## Follow logs (s=<service> for one)
	docker compose logs -f $(s)

psql: ## Open a SQL console on the warehouse
	docker compose exec postgres psql -U $(POSTGRES_USER) -d $(POSTGRES_DB)

lint: ## Run linters (ruff, sqlfluff and basic checks)
	uv run pre-commit run --all-files

test: ## Run unit tests
	uv run pytest

test-integration: ## Run integration tests against the running stack
	uv run pytest -m integration
