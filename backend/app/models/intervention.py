from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String, Enum as SQLEnum, JSON, DateTime
from uuid import UUID
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.base import Base, UUIDMixin, TimestampMixin
from app.models.enums import InterventionType, InterventionStatus

class Intervention(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "interventions"

    booking_job_id: Mapped[UUID] = mapped_column(ForeignKey("booking_jobs.id"), nullable=False)
    
    type: Mapped[InterventionType] = mapped_column(SQLEnum(InterventionType), nullable=False)
    status: Mapped[InterventionStatus] = mapped_column(SQLEnum(InterventionStatus), default=InterventionStatus.PENDING, nullable=False)
    
    # Metadata required for the operator to solve it (e.g., base64 captcha image, target email, etc)
    metadata_payload: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    
    # The solution provided by the operator
    solution_payload: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSON, nullable=True)
    
    expires_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    solved_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    booking_job = relationship("BookingJob")
