from fastapi import APIRouter
router = APIRouter(prefix="/webhooks", tags=["webhooks"])

@router.post("/stripe")
def stripe_webhook():
    return {"ok": True}
