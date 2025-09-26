from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import date, datetime
from uuid import UUID

# Shared

class User(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    phone: Optional[str] = None
    photo_url: Optional[str] = None
    bio: Optional[str] = None
    kyc_status: str = "none"
    trust_score: int = 0
    created_at: datetime
    class Config:
        from_attributes = True

class PropertyPhoto(BaseModel):
    id: UUID
    url: str
    sort_order: Optional[int] = None
    class Config:
        from_attributes = True

class Property(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    capacity: Optional[int] = None
    rules: Optional[str] = None
    amenities: Optional[List[str]] = None
    photos: Optional[List[PropertyPhoto]] = None
    class Config:
        from_attributes = True

class AvailabilityRange(BaseModel):
    id: UUID
    property_id: UUID
    start_date: date
    end_date: date
    min_nights: int = 1
    max_nights: int = 30
    class Config:
        from_attributes = True

class Desire(BaseModel):
    id: UUID
    user_id: UUID
    desired_cities: List[str]
    start_date: date
    end_date: date
    flex_days: int = 0
    radius_km: int = 0
    class Config:
        from_attributes = True

class Swap(BaseModel):
    id: UUID
    property_a: UUID
    property_b: UUID
    start_date: date
    end_date: date
    status: str
    agreement_url: Optional[str] = None
    class Config:
        from_attributes = True

class Message(BaseModel):
    id: UUID
    swap_id: UUID
    sender_id: UUID
    message: str
    sent_at: datetime
    class Config:
        from_attributes = True

class Payment(BaseModel):
    id: UUID
    swap_id: UUID
    type: str
    amount: int
    status: str
    created_at: datetime
    class Config:
        from_attributes = True

# Create/Update payloads

class PropertyCreate(BaseModel):
    title: str
    description: Optional[str] = None
    city: str
    country: str
    latitude: float
    longitude: float
    capacity: int
    rules: Optional[str] = None
    amenities: Optional[List[str]] = None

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

class AvailabilityCreate(BaseModel):
    start_date: date
    end_date: date
    min_nights: int = 1
    max_nights: int = 30

class DesireCreate(BaseModel):
    desired_cities: List[str]
    start_date: date
    end_date: date
    flex_days: int = 0
    radius_km: int = 0

class MatchSearch(BaseModel):
    origin_property_id: UUID
    desired_cities: List[str]
    start_date: date
    end_date: date
    flex_days: int = 0
    radius_km: int = 0
    include_near_matches: bool = True

class SwapCreate(BaseModel):
    property_a: UUID
    property_b: UUID
    start_date: date
    end_date: date

class SwapStatusUpdate(BaseModel):
    status: str  # agreed, cancelled, completed

class MessageCreate(BaseModel):
    message: str

class DepositCreate(BaseModel):
    swap_id: UUID
    amount: int
    currency: str

class ReviewCreate(BaseModel):
    swap_id: UUID
    rating: int = Field(ge=1, le=5)
    text: Optional[str] = None
    reviewee_id: UUID
