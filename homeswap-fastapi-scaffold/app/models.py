from sqlalchemy import Column, String, Integer, DateTime, Date, ForeignKey, Text, Enum, Float, ARRAY
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from .db import Base

def uuid_col():
    return Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

class User(Base):
    __tablename__ = "users"
    id = uuid_col()
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)
    photo_url = Column(String)
    bio = Column(Text)
    kyc_status = Column(String, default="none")  # enum-like
    trust_score = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    properties = relationship("Property", back_populates="owner")

class Property(Base):
    __tablename__ = "properties"
    id = uuid_col()
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    title = Column(Text, nullable=False)
    description = Column(Text)
    city = Column(Text)
    country = Column(Text)
    latitude = Column(Float)
    longitude = Column(Float)
    capacity = Column(Integer)
    rules = Column(Text)
    amenities = Column(ARRAY(String))
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="properties")
    photos = relationship("PropertyPhoto", back_populates="property", cascade="all, delete")
    availability = relationship("Availability", back_populates="property", cascade="all, delete")

class PropertyPhoto(Base):
    __tablename__ = "property_photos"
    id = uuid_col()
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id", ondelete="CASCADE"))
    url = Column(Text, nullable=False)
    sort_order = Column(Integer)

    property = relationship("Property", back_populates="photos")

class Availability(Base):
    __tablename__ = "availability"
    id = uuid_col()
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id", ondelete="CASCADE"))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    min_nights = Column(Integer, default=1)
    max_nights = Column(Integer, default=30)

    property = relationship("Property", back_populates="availability")

class Desire(Base):
    __tablename__ = "desires"
    id = uuid_col()
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    desired_cities = Column(ARRAY(String))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    flex_days = Column(Integer, default=0)
    radius_km = Column(Integer, default=0)

class Swap(Base):
    __tablename__ = "swaps"
    id = uuid_col()
    property_a = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    property_b = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    status = Column(String, default="pending")
    agreement_url = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Payment(Base):
    __tablename__ = "payments"
    id = uuid_col()
    swap_id = Column(UUID(as_uuid=True), ForeignKey("swaps.id"))
    type = Column(String, nullable=False)  # deposit, fee
    amount = Column(Integer, nullable=False)  # store in minor units
    status = Column(String, default="hold")   # hold, released, captured, refunded
    created_at = Column(DateTime, default=datetime.utcnow)

class Message(Base):
    __tablename__ = "messages"
    id = uuid_col()
    swap_id = Column(UUID(as_uuid=True), ForeignKey("swaps.id", ondelete="CASCADE"))
    sender_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    message = Column(Text, nullable=False)
    sent_at = Column(DateTime, default=datetime.utcnow)

class Review(Base):
    __tablename__ = "reviews"
    id = uuid_col()
    swap_id = Column(UUID(as_uuid=True), ForeignKey("swaps.id"))
    reviewer_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    reviewee_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    rating = Column(Integer)
    review = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
