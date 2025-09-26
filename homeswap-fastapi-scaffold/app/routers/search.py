from fastapi import APIRouter
router = APIRouter(prefix="/search", tags=["search"])

@router.get("/properties")
def property_search(q: str | None = None, city: str | None = None, country: str | None = None, capacity_min: int | None = None, amenities: str | None = None, page: int = 1, limit: int = 20):
    return {"items": [], "page": page, "total": 0}
