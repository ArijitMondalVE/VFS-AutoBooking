from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String, DateTime, Time, Date
from uuid import UUID
from datetime import datetime, date, time
from app.models.base import Base, UUIDMixin

class AppointmentSlot(Base, UUIDMixin):
    __tablename__ = "appointment_slots"

    booking_job_id: Mapped[UUID] = mapped_column(ForeignKey("booking_jobs.id"), nullable=False)
    location_id: Mapped[UUID] = mapped_column(ForeignKey("vfs_locations.id"), nullable=False)
    
    appointment_date: Mapped[date] = mapped_column(Date, nullable=False)
    appointment_time: Mapped[time] = mapped_column(Time, nullable=False)
    
    status: Mapped[str] = mapped_column(String(50), default="AVAILABLE", nullable=False)
    
    detected_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    validated_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)

    booking_job = relationship("BookingJob", back_populates="appointment_slots")
    location = relationship("VFSLocation")
