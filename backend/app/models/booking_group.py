from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from uuid import UUID
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin

class BookingGroup(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "booking_groups"

    applicant_id: Mapped[UUID] = mapped_column(ForeignKey("applicants.id"), nullable=False)
    route_id: Mapped[UUID] = mapped_column(ForeignKey("routes.id"), nullable=False)
    visa_category_id: Mapped[UUID] = mapped_column(ForeignKey("visa_categories.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="DRAFT", nullable=False)

    applicant = relationship("Applicant", back_populates="booking_groups")
    route = relationship("Route")
    visa_category = relationship("VisaCategory")
    booking_jobs: Mapped[List["BookingJob"]] = relationship("BookingJob", back_populates="booking_group", cascade="all, delete-orphan")
