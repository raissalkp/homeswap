from fastapi import APIRouter, Depends
from ..deps import get_current_user
from ..schemas import DesireCreate
router = APIRouter(prefix="/desires", tags=["desires"])

@router.get("")
def list_desires(user=Depends(get_current_user)):
    return []

@router.post("")
def create_desire(payload: DesireCreate, user=Depends(get_current_user)):
    return {"id":"...", **payload.dict()}
