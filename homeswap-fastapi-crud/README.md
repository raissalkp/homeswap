# HomeSwap API — FastAPI Scaffold (CRUD for Properties & Availability)

This version wires **real DB CRUD** for Properties and Availability endpoints using SQLAlchemy.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export DATABASE_URL="postgresql+psycopg2://user:pass@localhost:5432/homeswap"
export JWT_SECRET="dev-secret" JWT_ALG="HS256" STRIPE_SECRET_KEY="sk_test_xxx"
uvicorn app.main:app --reload --port 8000
```
> For local dev without Postgres, you can try SQLite: `DATABASE_URL=sqlite+pysqlite:///./homeswap.db`

## Notes
- Simplified JWT check in `deps.py` (expects `Authorization: Bearer <jwt>`). Replace with real auth later.
- DB models align with the MVP schema.
- Pagination: `page` (default 1) and `limit` (default 20, max 100).

## Authentication

Generate a demo JWT:
```bash
docker compose exec api python make_token.py
