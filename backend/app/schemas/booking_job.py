from typing import Optional, List
from uuid import UUID
from datetime import datetime, date, time
from pydantic import BaseModel, ConfigDict
from app.models.enums import BookingStatus, AutomationState
from app.schemas.location import LocationResponse

class BookingJobBase(BaseModel):
    booking_group_id: UUID
    applicant_id: UUID
    location_id: UUID
    status: Optional[BookingStatus] = BookingStatus.DRAFT
    automation_state: Optional[AutomationState] = AutomationState.CREATED
    monitoring_interval: Optional[int] = 300
    preferred_date_from: Optional[date] = None
    preferred_date_to: Optional[date] = None
    preferred_time_from: Optional[time] = None
    preferred_time_to: Optional[time] = None

class BookingJobCreate(BookingJobBase):
    pass

class BookingJobUpdate(BaseModel):
    status: Optional[BookingStatus] = None
    automation_state: Optional[AutomationState] = None
    monitoring_interval: Optional[int] = None
    preferred_date_from: Optional[date] = None
    preferred_date_to: Optional[date] = None
    preferred_time_from: Optional[time] = None
    preferred_time_to: Optional[time] = None

class BookingJobResponse(BookingJobBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    last_checked_at: Optional[datetime] = None
    next_check_at: Optional[datetime] = None
    last_slot_found_at: Optional[datetime] = None
    retry_count: int
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime

class BookingJobDetailResponse(BookingJobResponse):
    location: LocationResponse
