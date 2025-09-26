from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from typing import List, Optional
from ..db import get_db
from .. import models
from ..deps import get_current_user

router = APIRouter(prefix="/properties", tags=["properties"])

def csv_to_list(csv: Optional[str]):
    if not csv: return None
    return [s.strip() for s in csv.split(",") if s.strip()]

def list_to_csv(lst: Optional[list]):
    if lst is None: return None
    return ",".join(lst)

@router.get("")
def list_properties(db: Session = Depends(get_db), page: int = 1, limit: int = 20):
    total = db.scalar(select(func.count()).select_from(models.Property)) or 0
    items = db.execute(select(models.Property).offset((page-1)*limit).limit(limit)).scalars().all()
    def to_out(p):
        return {
            "id": p.id, "user_id": p.user_id, "title": p.title, "description": p.description,
            "city": p.city, "country": p.country, "latitude": p.latitude, "longitude": p.longitude,
            "capacity": p.capacity, "rules": p.rules, "amenities": csv_to_list(p.amenities)
        }
    return {"items": [to_out(p) for p in items], "page": page, "total": total}

@router.post("", status_code=status.HTTP_201_CREATED)
def create_property(payload: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):
    required = ["title","city","country","latitude","longitude","capacity"]
    for r in required:
        if r not in payload:
            raise HTTPException(status_code=400, detail=f"Missing field {r}")
    p = models.Property(
        user_id=user["sub"],
        title=payload["title"],
        description=payload.get("description"),
        city=payload["city"],
        country=payload["country"],
        latitude=float(payload["latitude"]),
        longitude=float(payload["longitude"]),
        capacity=int(payload["capacity"]),
        rules=payload.get("rules"),
        amenities=list_to_csv(payload.get("amenities"))
    )
    db.add(p); db.commit(); db.refresh(p)
    return {
        "id": p.id, "user_id": p.user_id, "title": p.title, "description": p.description,
        "city": p.city, "country": p.country, "latitude": p.latitude, "longitude": p.longitude,
        "capacity": p.capacity, "rules": p.rules, "amenities": csv_to_list(p.amenities)
    }

@router.get("/{propertyId}")
def get_property(propertyId: str, db: Session = Depends(get_db)):
    p = db.get(models.Property, propertyId)
    if not p: raise HTTPException(status_code=404, detail="Not found")
    return {
        "id": p.id, "user_id": p.user_id, "title": p.title, "description": p.description,
        "city": p.city, "country": p.country, "latitude": p.latitude, "longitude": p.longitude,
        "capacity": p.capacity, "rules": p.rules, "amenities": csv_to_list(p.amenities)
    }

@router.patch("/{propertyId}")
def update_property(propertyId: str, payload: dict, db: Session = Depends(get_db)):
    p = db.get(models.Property, propertyId)
    if not p: raise HTTPException(status_code=404, detail="Not found")
    for k,v in payload.items():
        if k == "amenities":
            setattr(p, "amenities", list_to_csv(v))
        elif hasattr(p, k):
            setattr(p, k, v)
    db.commit(); db.refresh(p)
    return {
        "id": p.id, "user_id": p.user_id, "title": p.title, "description": p.description,
        "city": p.city, "country": p.country, "latitude": p.latitude, "longitude": p.longitude,
        "capacity": p.capacity, "rules": p.rules, "amenities": csv_to_list(p.amenities)
    }

@router.delete("/{propertyId}", status_code=204)
def delete_property(propertyId: str, db: Session = Depends(get_db)):
    p = db.get(models.Property, propertyId)
    if not p: raise HTTPException(status_code=404, detail="Not found")
    db.delete(p); db.commit()
    return None

@router.get("/{propertyId}/availability")
def list_availability(propertyId: str, db: Session = Depends(get_db)):
    rows = db.execute(select(models.Availability).where(models.Availability.property_id==propertyId)).scalars().all()
    return [{
        "id": a.id, "property_id": a.property_id, "start_date": a.start_date.isoformat(),
        "end_date": a.end_date.isoformat(), "min_nights": a.min_nights, "max_nights": a.max_nights
    } for a in rows]

@router.post("/{propertyId}/availability", status_code=status.HTTP_201_CREATED)
def add_availability(propertyId: str, payload: dict, db: Session = Depends(get_db)):
    required = ["start_date","end_date"]
    for r in required:
        if r not in payload:
            raise HTTPException(status_code=400, detail=f"Missing field {r}")
    a = models.Availability(
        property_id=propertyId,
        start_date=payload["start_date"],
        end_date=payload["end_date"],
        min_nights=int(payload.get("min_nights", 1)),
        max_nights=int(payload.get("max_nights", 30)),
    )
    db.add(a); db.commit(); db.refresh(a)
    return {
        "id": a.id, "property_id": a.property_id, "start_date": a.start_date.isoformat(),
        "end_date": a.end_date.isoformat(), "min_nights": a.min_nights, "max_nights": a.max_nights
    }
