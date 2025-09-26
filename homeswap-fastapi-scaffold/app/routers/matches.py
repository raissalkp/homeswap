from fastapi import APIRouter, Depends
from ..deps import get_current_user
from ..schemas import MatchSearch
router = APIRouter(prefix="/matches", tags=["matches"])

@router.post("/search")
def match_search(payload: MatchSearch, user=Depends(get_current_user)):
    return {"perfect": [], "near": []}
