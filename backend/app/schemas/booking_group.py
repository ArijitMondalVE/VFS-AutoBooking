from typing import Optional, List
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.schemas.applicant import ApplicantResponse
from app.schemas.route import RouteResponse
from app.schemas.visa_category import VisaCategoryResponse

class BookingGroupBase(BaseModel):
    applicant_id: UUID
    route_id: UUID
    visa_category_id: UUID
    name: str
    status: Optional[str] = "DRAFT"

class BookingGroupCreate(BookingGroupBase):
    pass

class BookingGroupUpdate(BaseModel):
    name: Optional[str] = None
    status: Optional[str] = None

class BookingGroupResponse(BookingGroupBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    created_at: datetime
    updated_at: datetime
    
class BookingGroupDetailResponse(BookingGroupResponse):
    applicant: ApplicantResponse
    route: RouteResponse
    visa_category: VisaCategoryResponse
