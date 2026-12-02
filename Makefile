.PHONY: setup up down logs check lint test

VENV := .venv
PY := $(VENV)/bin/python

setup: ## cria venv, instala dependências e hooks
	python3 -m venv $(VENV)
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -r requirements-dev.txt
	$(VENV)/bin/pre-commit install

up: ## sobe os serviços e aguarda o healthcheck
	docker compose up -d --wait

down: ## derruba os serviços (mantém os volumes)
	docker compose down

logs:
	docker compose logs -f

check: ## smoke test do ambiente
	$(PY) scripts/healthcheck.py

lint:
	$(VENV)/bin/ruff check . && $(VENV)/bin/ruff format --check .

test:
	$(VENV)/bin/pytest -q
