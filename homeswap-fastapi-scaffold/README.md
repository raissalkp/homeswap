# HomeSwap API — FastAPI Scaffold (MVP)

This is a minimal-but-complete FastAPI scaffold that aligns with your OpenAPI spec and Postman collection.

## Quickstart

1) **Create a virtual env** and install deps
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

2) **Set environment variables** (or `.env` file)
```
DATABASE_URL=postgresql+psycopg2://user:pass@localhost:5432/homeswap
JWT_SECRET=dev-secret
JWT_ALG=HS256
STRIPE_SECRET_KEY=sk_test_xxx
```

3) **Run the server**
```bash
uvicorn app.main:app --reload --port 8000
```

4) **Open docs**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

> Note: DB models are defined to match the MVP schema. Endpoints are implemented as stubs that you can fill in with real logic + database operations.
