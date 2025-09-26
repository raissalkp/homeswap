from fastapi import APIRouter, Depends
from ..deps import get_current_user
from ..schemas import ReviewCreate
router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post("")
def create_review(payload: ReviewCreate, user=Depends(get_current_user)):
    return {"id":"...", **payload.dict()}
