from fastapi import Header, HTTPException, Depends
import jwt
from .config import settings
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.auth import JWTBearer
from app import models


async def get_current_user(payload=Depends(JWTBearer())):
    sub = payload.get("sub") if isinstance(payload, dict) else None
    if not sub:
        raise HTTPException(status_code=401, detail="Invalid token: missing sub")
    return payload


def ensure_user(db: Session, user_id: str, email:str | None = None, name:str | None = None):
    u = db.get(models.User, user_id)
    if not u:
        u = models.User(id=user_id, email=email or f"{user_id}@example.com", name = name or "New User")
        db.add(u)
        db.commit()
    return u
