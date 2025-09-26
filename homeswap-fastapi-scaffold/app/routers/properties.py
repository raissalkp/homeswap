from fastapi import APIRouter, Depends, Path
from ..deps import get_current_user
from ..schemas import PropertyCreate, PropertyUpdate, AvailabilityCreate
router = APIRouter(prefix="/properties", tags=["properties"])

@router.get("")
def list_my_properties(user=Depends(get_current_user), page: int = 1, limit: int = 20):
    return {"items": [], "page": page, "total": 0}

@router.post("")
def create_property(payload: PropertyCreate, user=Depends(get_current_user)):
    return {"id":"...", **payload.dict()}

@router.get("/{propertyId}")
def get_property(propertyId: str, user=Depends(get_current_user)):
    return {"id": propertyId, "title": "Sample Listing"}

@router.patch("/{propertyId}")
def update_property(propertyId: str, payload: PropertyUpdate, user=Depends(get_current_user)):
    return {"id": propertyId, **{k:v for k,v in payload.dict().items() if v is not None}}

@router.delete("/{propertyId}", status_code=204)
def delete_property(propertyId: str, user=Depends(get_current_user)):
    return None

@router.post("/{propertyId}/photos/signed-url")
def signed_url(propertyId: str, user=Depends(get_current_user)):
    return {"upload_url":"https://storage/upload","public_url":"https://cdn/public.jpg"}

@router.get("/{propertyId}/availability")
def list_availability(propertyId: str, user=Depends(get_current_user)):
    return []

@router.post("/{propertyId}/availability")
def add_availability(propertyId: str, payload: AvailabilityCreate, user=Depends(get_current_user)):
    return {"id":"...", "property_id":propertyId, **payload.dict()}
