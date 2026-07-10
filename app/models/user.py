import enum
from sqlalchemy import Column, Integer, String, DateTime, Enum as SqlEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.base import Base

class UserRole(str, enum.Enum):
    BUYER = "buyer"
    VENDOR = "vendor"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(SqlEnum(UserRole), default=UserRole.BUYER, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    resources = relationship("Resource", back_populates="buyer", cascade="all, delete-orphan")
    vendor_profile = relationship("VendorProfile", back_populates="vendor", uselist=False, cascade="all, delete-orphan")
    service_requests = relationship("ServiceRequest", back_populates="buyer", cascade="all, delete-orphan")
    reviews_written = relationship("Review", back_populates="buyer", cascade="all, delete-orphan")
    refresh_tokens = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")
