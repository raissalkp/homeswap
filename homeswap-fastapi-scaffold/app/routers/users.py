from fastapi import APIRouter, Depends
from ..deps import get_current_user
router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me")
def me(user=Depends(get_current_user)):
    return {"id": user.get("sub","..."), "name":"Ava Example", "email":"ava@example.com", "kyc_status":"none", "trust_score":0}

@router.patch("/me")
def update_me(user=Depends(get_current_user)):
    return {"ok": True}

@router.post("/me/verification/start")
def start_verification(user=Depends(get_current_user)):
    return {"vendor":"persona","session_token":"persona_session_abc"}

@router.post("/me/verification/webhook")
def kyc_webhook():
    return {"ok": True}
