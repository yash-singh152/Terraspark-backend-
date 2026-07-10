from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.base import Base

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
