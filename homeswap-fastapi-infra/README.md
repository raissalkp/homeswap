# HomeSwap — Infra Pack (Alembic + Docker Compose + pgAdmin)

## Quickstart
```bash
docker compose up --build
# API: http://localhost:8000/docs
# pgAdmin: http://localhost:5050 (admin@local / admin)
```
Alembic uses `DATABASE_URL` and runs `alembic upgrade head` at container start.

## Handy
```bash
make up
make logs
make migrate
make revision
make down
```
