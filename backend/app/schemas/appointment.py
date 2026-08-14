from typing import Optional
from uuid import UUID
from datetime import datetime, date, time
from pydantic import BaseModel, ConfigDict
from app.schemas.location import LocationResponse

class AppointmentSlotBase(BaseModel):
    booking_job_id: UUID
    location_id: UUID
    appointment_date: date
    appointment_time: time
    status: Optional[str] = "AVAILABLE"

class AppointmentSlotCreate(AppointmentSlotBase):
    pass

class AppointmentSlotUpdate(BaseModel):
    status: Optional[str] = None
    validated_at: Optional[datetime] = None

class AppointmentSlotResponse(AppointmentSlotBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    detected_at: datetime
    validated_at: Optional[datetime] = None

class AppointmentSlotDetailResponse(AppointmentSlotResponse):
    location: LocationResponse
