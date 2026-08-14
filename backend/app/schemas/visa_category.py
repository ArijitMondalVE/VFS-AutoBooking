from typing import Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict

class VisaCategoryBase(BaseModel):
    route_id: UUID
    name: str
    description: Optional[str] = None
    active: Optional[bool] = True

class VisaCategoryCreate(VisaCategoryBase):
    pass

class VisaCategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    active: Optional[bool] = None

class VisaCategoryResponse(VisaCategoryBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
