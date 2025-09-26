from sqlalchemy import Column, String, Integer, DateTime, Date, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from .db import Base

def uuid_str():
    import uuid
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=uuid_str)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)
    photo_url = Column(String)
    bio = Column(Text)
    kyc_status = Column(String, default="none")
    trust_score = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    properties = relationship("Property", back_populates="owner")

class Property(Base):
    __tablename__ = "properties"
    id = Column(String, primary_key=True, default=uuid_str)
    user_id = Column(String, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    title = Column(Text, nullable=False)
    description = Column(Text)
    city = Column(Text)
    country = Column(Text)
    latitude = Column(Float)
    longitude = Column(Float)
    capacity = Column(Integer)
    rules = Column(Text)
    amenities = Column(Text)  # CSV
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="properties")
    photos = relationship("PropertyPhoto", back_populates="property", cascade="all, delete")
    availability = relationship("Availability", back_populates="property", cascade="all, delete")

class PropertyPhoto(Base):
    __tablename__ = "property_photos"
    id = Column(String, primary_key=True, default=uuid_str)
    property_id = Column(String, ForeignKey("properties.id", ondelete="CASCADE"))
    url = Column(Text, nullable=False)
    sort_order = Column(Integer)
    property = relationship("Property", back_populates="photos")

class Availability(Base):
    __tablename__ = "availability"
    id = Column(String, primary_key=True, default=uuid_str)
    property_id = Column(String, ForeignKey("properties.id", ondelete="CASCADE"))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    min_nights = Column(Integer, default=1)
    max_nights = Column(Integer, default=30)
    property = relationship("Property", back_populates="availability")
