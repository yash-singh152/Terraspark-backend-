from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.base import Base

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
