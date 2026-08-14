from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, Date
from datetime import date
from typing import List
from app.models.base import Base, UUIDMixin, TimestampMixin

class Applicant(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "applicants"

    first_name: Mapped[str] = mapped_column(String(255), nullable=False)
    last_name: Mapped[str] = mapped_column(String(255), nullable=False)
    date_of_birth: Mapped[date] = mapped_column(Date, nullable=True)
    nationality: Mapped[str] = mapped_column(String(100), nullable=True) # Full country name
    passport_number: Mapped[str] = mapped_column(String(50), nullable=True)
    passport_expiry: Mapped[date] = mapped_column(Date, nullable=True)
    email: Mapped[str] = mapped_column(String(255), nullable=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=True)
    address: Mapped[str] = mapped_column(String(1024), nullable=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    booking_groups: Mapped[List["BookingGroup"]] = relationship("BookingGroup", back_populates="applicant")
