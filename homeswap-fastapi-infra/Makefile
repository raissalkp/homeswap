SHELL := /bin/bash
.PHONY: up down logs migrate revision

up:
	docker compose up -d --build

down:
	docker compose down -v

logs:
	docker compose logs -f api

migrate:
	docker compose run --rm api alembic upgrade head

revision:
	docker compose run --rm api alembic revision --autogenerate -m "changes"
