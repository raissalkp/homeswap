from fastapi import FastAPI
from .routers import properties

app = FastAPI(title="HomeSwap API (Infra)")
app.include_router(properties.router)

@app.get("/healthz")
def healthz():
    return {"ok": True}
