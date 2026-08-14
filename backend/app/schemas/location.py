from typing import Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict

class LocationBase(BaseModel):
    route_id: UUID
    name: str
    city: Optional[str] = None
    address: Optional[str] = None
    active: Optional[bool] = True

class LocationCreate(LocationBase):
    pass

class LocationUpdate(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    address: Optional[str] = None
    active: Optional[bool] = None

class LocationResponse(LocationBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
