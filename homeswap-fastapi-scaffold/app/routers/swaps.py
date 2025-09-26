from fastapi import APIRouter, Depends
from ..deps import get_current_user
from ..schemas import SwapCreate, SwapStatusUpdate, MessageCreate
router = APIRouter(prefix="/swaps", tags=["swaps"])

@router.get("")
def list_swaps(user=Depends(get_current_user), page: int = 1, limit: int = 20):
    return {"items": [], "page": page, "total": 0}

@router.post("")
def create_swap(payload: SwapCreate, user=Depends(get_current_user)):
    return {"id":"...", **payload.dict(), "status":"pending"}

@router.get("/{swapId}")
def get_swap(swapId: str, user=Depends(get_current_user)):
    return {"id": swapId, "status":"pending"}

@router.patch("/{swapId}")
def patch_swap(swapId: str, payload: SwapStatusUpdate, user=Depends(get_current_user)):
    return {"id": swapId, "status": payload.status}

@router.post("/{swapId}/agreement")
def gen_agreement(swapId: str, user=Depends(get_current_user)):
    return {"agreement_url":"https://cdn/agreements/"+swapId+".pdf"}

@router.get("/{swapId}/messages")
def list_messages(swapId: str, user=Depends(get_current_user)):
    return []

@router.post("/{swapId}/messages")
def send_message(swapId: str, payload: MessageCreate, user=Depends(get_current_user)):
    return {"id":"...", "swap_id":swapId, "message":payload.message}
