from typing import List, Optional
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, or_
from app.db import get_db
from app import models, schemas
from app.deps import get_current_user

router = APIRouter(prefix="/matches", tags=["matches"])


def csv_to_list(csv: Optional[str]) -> Optional[List[str]]:
    if not csv:
        return None
    return [a.strip() for a in csv.split(",") if a.strip()]


@router.get("/search", response_model=List[schemas.MatchResult])
def search_matches(
        start: date = Query(..., description="Desired trip start date (YYYY-MM-DD)"),
        end: date = Query(..., description="Desired trip end date (YYYY-MM-DD)"),
        guests: int = Query(1, ge=1, description="Number of guests"),
        city: Optional[str] = Query(None),
        country: Optional[str] = Query(None),
        reciprocal: bool = Query(False, description="Require both sides availability?"),
        db: Session = Depends(get_db),
        user = Depends(get_current_user),
):
    if end < start:
        raise HTTPException(422, "End must be after start")
    P, A = models.Property, models.Availability
    user_id: str = user["sub"]
    conds = [
        P.user_id != user_id,
        P.capacity == None or P.capacity >= guests
    ]
    if city: conds.append(P.city == city)
    if country: conds.append(P.country == country)

    overlap = and_(A.start_date <= A.end_date >= start)

    q = (
        select(
            P.id, P.user_id, P.title, P.city, P.country, P.capacity, P.amenities,
            A.start_date, A.end_date
        )
        .join(A, A.property_id == P.id)
        .where(*conds)
        .where(overlap)
    )

    rows = db.execute(q).all()

    results: List[schemas.MatchResult] = []
    if reciprocal:
        myP = models.Property
        myA = models.Availability

        my_available = (
            db.execute(
                select(myP.id)
                .join(myA, myA.property_id == myP.id)
                .where(
                    myP.user_id == user_id,
                    myA.start_date <= end,
                    myA.end_date >= start,
                )
            ).scalars().all()
        )
        if not my_available:
            return []

        my_have_availability = set(my_available)

        for (pid, owner, title, pcity, pcountry, cap, amenities_csv, astart, aend) in rows:
            results.append(schemas.MatchResult(
                property_id=pid,
                owner_id=owner,
                title=title,
                city=pcity,
                country=pcountry,
                capacity=cap,
                amenities=csv_to_list(amenities_csv),
                availability_start=astart,
                availability_end=aend,
                score=1.0,
            ))
    else:
        for (pid, owner, title, pcity, pcountry, cap, amenities_csv, astart, aend) in rows:
            results.append(schemas.MatchResult(
                property_id=pid,
                owner_id=owner,
                title=title,
                city=pcity,
                country=pcountry,
                capacity=cap,
                amenities=csv_to_list(amenities_csv),
                availability_start=astart,
                availability_end=aend,
                score=1.0,
            ))

    seen = set()
    deduped: List[schemas.MatchResult] = []
    for r in results:
        if r.property_id not in seen:
            deduped.append(r)
            seen.add(r.property_id)

    return deduped
