from sqlalchemy import Column, Integer, String, Float, Numeric, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.models.base import Base

class VendorProfile(Base):
    __tablename__ = "vendor_profiles"

    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    company_name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    website = Column(String, nullable=True)
    service_areas = Column(String, nullable=True)
    average_rating = Column(Float, default=0.0, nullable=False)

    # Relationships
    vendor = relationship("User", back_populates="vendor_profile")
    services = relationship("SolarService", back_populates="vendor_profile", cascade="all, delete-orphan")
    subscriptions = relationship("Subscription", back_populates="vendor_profile", cascade="all, delete-orphan")
    service_requests = relationship("ServiceRequest", back_populates="vendor_profile", cascade="all, delete-orphan")
    reviews_received = relationship("Review", back_populates="vendor_profile", cascade="all, delete-orphan")

class SolarService(Base):
    __tablename__ = "solar_services"

    id = Column(Integer, primary_key=True, index=True)
    vendor_profile_id = Column(Integer, ForeignKey("vendor_profiles.id", ondelete="CASCADE"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    capacity_kw = Column(Float, nullable=False)
    base_price = Column(Numeric(10, 2), nullable=False)
    warranty_years = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)

    # Relationships
    vendor_profile = relationship("VendorProfile", back_populates="services")
    service_requests = relationship("ServiceRequest", back_populates="service")

class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    vendor_profile_id = Column(Integer, ForeignKey("vendor_profiles.id", ondelete="CASCADE"), nullable=False)
    plan_name = Column(String, nullable=False)  # standard_monthly, premium_annual
    status = Column(String, default="active", nullable=False)  # active, expired, cancelled
    starts_at = Column(DateTime(timezone=True), nullable=False)
    expires_at = Column(DateTime(timezone=True), nullable=False)

    # Relationships
    vendor_profile = relationship("VendorProfile", back_populates="subscriptions")
