from typing import Optional, Dict, Any
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.models.enums import InterventionType, InterventionStatus

class InterventionBase(BaseModel):
    booking_job_id: UUID
    type: InterventionType
    status: Optional[InterventionStatus] = InterventionStatus.PENDING
    metadata_payload: Optional[Dict[str, Any]] = None
    expires_at: datetime

class InterventionCreate(InterventionBase):
    pass

class InterventionUpdate(BaseModel):
    status: Optional[InterventionStatus] = None
    solution_payload: Optional[Dict[str, Any]] = None
    solved_at: Optional[datetime] = None

class InterventionResponse(InterventionBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    solution_payload: Optional[Dict[str, Any]] = None
    solved_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
