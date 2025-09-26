from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date, datetime


# -------- Users --------
class UserOut(BaseModel):
    id: str
    name: str
    email: str
    phone: Optional[str] = None
    photo_url: Optional[str] = None
    bio: Optional[str] = None
    kyc_status: str
    trust_score: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# -------- Properties --------
class PropertyCreate(BaseModel):
    title: str
    description: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    capacity: Optional[int] = None
    rules: Optional[str] = None
    amenities: Optional[List[str]] = None  # CSV in DB; list in API


class PropertyUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    capacity: Optional[int] = None
    rules: Optional[str] = None
    amenities: Optional[List[str]] = None


class PropertyOut(BaseModel):
    id: str
    user_id: Optional[str] = None
    title: str
    description: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    capacity: Optional[int] = None
    rules: Optional[str] = None
    amenities: Optional[List[str]] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# -------- Property Photos --------
class PropertyPhotoCreate(BaseModel):
    url: str
    sort_order: Optional[int] = None


class PropertyPhotoOut(BaseModel):
    id: str
    property_id: str
    url: str
    sort_order: Optional[int] = None

    class Config:
        from_attributes = True


# -------- Availability --------
class AvailabilityCreate(BaseModel):
    start_date: date
    end_date: date
    min_nights: Optional[int] = 1
    max_nights: Optional[int] = 30


class AvailabilityOut(BaseModel):
    id: str
    property_id: str
    start_date: date
    end_date: date
    min_nights: int
    max_nights: int

    class Config:
        from_attributes = True


class MatchResult(BaseModel):
    property_id: str
    owner_id: Optional[str]
    title: str
    city: Optional[str] = None
    country: Optional[int] = None
    amenities: Optional[List[str]] = None
    availability_start: date
    availability_end: date
    score: float = 1.0
