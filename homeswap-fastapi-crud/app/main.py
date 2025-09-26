from fastapi import FastAPI, Depends
from .routers import properties, matches
from .db import Base, engine
from app.auth import JWTBearer

app = FastAPI(title="HomeSwap API (MVP CRUD)", version="0.1.0")

app.include_router(
    properties.router,
    prefix="",
    tags=["properties"],
    dependencies=[Depends(JWTBearer())]  # 👈 this makes Swagger show Authorize
)

app.include_router(properties.router)
app.include_router(matches.router, dependencies=[Depends(JWTBearer())])


@app.get("/healthz")
def healthz():
    return {"ok": True}
