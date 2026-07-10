import enum
from sqlalchemy import Column, Integer, String, Float, Numeric, Boolean, DateTime, ForeignKey, Enum as SqlEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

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

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    property_type = Column(String, nullable=False)  # residential, commercial, land
    address = Column(String, nullable=False)
    roof_type = Column(String, nullable=True)  # flat, sloped, metal, concrete
    sunlight_exposure = Column(String, nullable=True)  # full_sun, partial_shade
    available_area_sqft = Column(Float, nullable=False)
    monthly_electricity_bill = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    buyer = relationship("User", back_populates="resources")
    service_requests = relationship("ServiceRequest", back_populates="resource", cascade="all, delete-orphan")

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

class ServiceRequest(Base):
    __tablename__ = "service_requests"

    id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    resource_id = Column(Integer, ForeignKey("resources.id", ondelete="CASCADE"), nullable=False)
    vendor_profile_id = Column(Integer, ForeignKey("vendor_profiles.id", ondelete="CASCADE"), nullable=False)
    service_id = Column(Integer, ForeignKey("solar_services.id", ondelete="SET NULL"), nullable=True)
    message = Column(String, nullable=True)
    status = Column(String, default="pending", nullable=False)  # pending, negotiating, accepted, declined
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    buyer = relationship("User", back_populates="service_requests")
    resource = relationship("Resource", back_populates="service_requests")
    vendor_profile = relationship("VendorProfile", back_populates="service_requests")
    service = relationship("SolarService", back_populates="service_requests")

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    vendor_profile_id = Column(Integer, ForeignKey("vendor_profiles.id", ondelete="CASCADE"), nullable=False)
    rating = Column(Integer, nullable=False)  # 1 to 5
    comment = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    buyer = relationship("User", back_populates="reviews_written")
    vendor_profile = relationship("VendorProfile", back_populates="reviews_received")

