from fastapi import FastAPI
from .routers import auth, users, properties, desires, matches, swaps, payments, reviews, search, webhooks

app = FastAPI(title="HomeSwap API (MVP)")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(properties.router)
app.include_router(desires.router)
app.include_router(matches.router)
app.include_router(swaps.router)
app.include_router(payments.router)
app.include_router(reviews.router)
app.include_router(search.router)
app.include_router(webhooks.router)

@app.get("/healthz")
def healthz():
    return {"ok": True}
