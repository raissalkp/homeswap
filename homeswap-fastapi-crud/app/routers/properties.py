from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, Path, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db import get_db
from app import models, schemas
from app.deps import get_current_user  # returns {"sub": <user_uuid>}

router = APIRouter(prefix="/properties", tags=["properties"])


# helpers: list <-> CSV
def csv_to_list(csv: Optional[str]) -> Optional[List[str]]:
    if not csv:
        return None
    return [a.strip() for a in csv.split(",") if a.strip()]


def list_to_csv(arr: Optional[List[str]]) -> Optional[str]:
    if arr is None:
        return None
    return ",".join(arr)


def ensure_owner(p: models.Property, user_id: str):
    if p.user_id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden")


# ---- properties ----

@router.get("", response_model=dict)
def list_my_properties(
        db: Session = Depends(get_db),
        user=Depends(get_current_user),
        page: int = Query(1, ge=1),
        limit: int = Query(20, ge=1, le=100),
):
    P = models.Property
    q = (
        select(P)
        .where(P.user_id == user["sub"])
        .offset((page - 1) * limit)
        .limit(limit)
    )
    items = (db.execute(q).scalars().all())
    out = [
        schemas.PropertyOut(
            id=p.id, user_id=p.user_id, title=p.title, description=p.description,
            city=p.city, country=p.country, latitude=p.latitude, longitude=p.longitude,
            capacity=p.capacity, rules=p.rules, amenities=csv_to_list(p.amenities),
            created_at=p.created_at
        )
        for p in items
    ]
    total = db.query(P).filter(P.user_id == user["sub"]).count()
    return {"items": out, "page": page, "total": total}


@router.post("", response_model=schemas.PropertyOut, status_code=status.HTTP_201_CREATED)
def create_property(
        payload: schemas.PropertyCreate,
        db: Session = Depends(get_db),
        user=Depends(get_current_user),
):
    p = models.Property(
        user_id=user["sub"],
        title=payload.title,
        description=payload.description,
        city=payload.city,
        country=payload.country,
        latitude=payload.latitude,
        longitude=payload.longitude,
        capacity=payload.capacity,
        rules=payload.rules,
        amenities=list_to_csv(payload.amenities),
    )
    db.add(p);
    db.commit();
    db.refresh(p)
    return schemas.PropertyOut(
        id=p.id, user_id=p.user_id, title=p.title, description=p.description,
        city=p.city, country=p.country, latitude=p.latitude, longitude=p.longitude,
        capacity=p.capacity, rules=p.rules, amenities=csv_to_list(p.amenities),
        created_at=p.created_at
    )


@router.get("/{property_id}", response_model=schemas.PropertyOut)
def get_property(property_id: str = Path(...), db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.get(models.Property, property_id)
    if not p: raise HTTPException(404, "Property not found")
    ensure_owner(p, user["sub"])
    return schemas.PropertyOut(
        id=p.id, user_id=p.user_id, title=p.title, description=p.description,
        city=p.city, country=p.country, latitude=p.latitude, longitude=p.longitude,
        capacity=p.capacity, rules=p.rules, amenities=csv_to_list(p.amenities),
        created_at=p.created_at
    )


@router.patch("/{property_id}", response_model=schemas.PropertyOut)
def update_property(property_id: str, payload: schemas.PropertyUpdate, db: Session = Depends(get_db),
                    user=Depends(get_current_user)):
    p = db.get(models.Property, property_id)
    if not p: raise HTTPException(404, "Property not found")
    ensure_owner(p, user["sub"])
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        if k == "amenities":
            p.amenities = list_to_csv(v) if v is not None else None
        else:
            setattr(p, k, v)
    db.commit();
    db.refresh(p)
    return schemas.PropertyOut(
        id=p.id, user_id=p.user_id, title=p.title, description=p.description,
        city=p.city, country=p.country, latitude=p.latitude, longitude=p.longitude,
        capacity=p.capacity, rules=p.rules, amenities=csv_to_list(p.amenities),
        created_at=p.created_at
    )


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(property_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.get(models.Property, property_id)
    if not p: raise HTTPException(404, "Property not found")
    ensure_owner(p, user["sub"])
    db.delete(p);
    db.commit()
    return


# ---- availability ----

@router.get("/{property_id}/availability", response_model=List[schemas.AvailabilityOut])
def list_availability(property_id: str, db: Session = Depends(get_db), user=Depends(get_current_user)):
    p = db.get(models.Property, property_id)
    if not p: raise HTTPException(404, "Property not found")
    ensure_owner(p, user["sub"])
    rows = db.execute(
        select(models.Availability).where(models.Availability.property_id == property_id)
    ).scalars().all()
    return [schemas.AvailabilityOut.from_attributes(a) if hasattr(schemas.AvailabilityOut, "from_attributes") else
            schemas.AvailabilityOut(
                id=a.id, property_id=a.property_id, start_date=a.start_date,
                end_date=a.end_date, min_nights=a.min_nights, max_nights=a.max_nights
            ) for a in rows]


@router.post("/{property_id}/availability", response_model=schemas.AvailabilityOut, status_code=status.HTTP_201_CREATED)
def add_availability(property_id: str, payload: schemas.AvailabilityCreate, db: Session = Depends(get_db),
                     user=Depends(get_current_user)):
    p = db.get(models.Property, property_id)
    if not p: raise HTTPException(404, "Property not found")
    ensure_owner(p, user["sub"])
    if payload.end_date < payload.start_date:
        raise HTTPException(422, "end_date must be after start_date")
    a = models.Availability(
        property_id=property_id,
        start_date=payload.start_date,
        end_date=payload.end_date,
        min_nights=payload.min_nights,
        max_nights=payload.max_nights,
    )
    db.add(a);
    db.commit();
    db.refresh(a)
    return schemas.AvailabilityOut(
        id=a.id, property_id=a.property_id, start_date=a.start_date,
        end_date=a.end_date, min_nights=a.min_nights, max_nights=a.max_nights
    )
