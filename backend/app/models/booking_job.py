from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, Integer, String, DateTime, Time, Date, Enum as SQLEnum
from uuid import UUID
from typing import List
from datetime import datetime, date, time
from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import BookingStatus, AutomationState

class BookingJob(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "booking_jobs"

    booking_group_id: Mapped[UUID] = mapped_column(ForeignKey("booking_groups.id"), nullable=False)
    applicant_id: Mapped[UUID] = mapped_column(ForeignKey("applicants.id"), nullable=False)
    location_id: Mapped[UUID] = mapped_column(ForeignKey("vfs_locations.id"), nullable=False)
    
    status: Mapped[BookingStatus] = mapped_column(SQLEnum(BookingStatus), default=BookingStatus.DRAFT, nullable=False)
    automation_state: Mapped[AutomationState] = mapped_column(SQLEnum(AutomationState), default=AutomationState.CREATED, nullable=False)
    
    monitoring_interval: Mapped[int] = mapped_column(Integer, default=300)
    preferred_date_from: Mapped[date] = mapped_column(Date, nullable=True)
    preferred_date_to: Mapped[date] = mapped_column(Date, nullable=True)
    preferred_time_from: Mapped[time] = mapped_column(Time, nullable=True)
    preferred_time_to: Mapped[time] = mapped_column(Time, nullable=True)
    
    last_checked_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    next_check_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    last_slot_found_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    
    retry_count: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[str] = mapped_column(String(1024), nullable=True)

    booking_group = relationship("BookingGroup", back_populates="booking_jobs")
    applicant = relationship("Applicant")
    location = relationship("VFSLocation")
    appointment_slots: Mapped[List["AppointmentSlot"]] = relationship("AppointmentSlot", back_populates="booking_job", cascade="all, delete-orphan")
