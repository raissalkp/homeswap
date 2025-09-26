from fastapi import APIRouter, Depends
from ..deps import get_current_user
from ..schemas import DepositCreate
router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/deposits")
def create_deposit(payload: DepositCreate, user=Depends(get_current_user)):
    return {"client_secret":"pi_123_secret_abc","payment_id":"..."}

@router.post("/{paymentId}/release")
def release(paymentId: str, user=Depends(get_current_user)):
    return {"id": paymentId, "status":"released"}
