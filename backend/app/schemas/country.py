from typing import Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict

class CountryBase(BaseModel):
    iso_alpha3: str
    name: str
    active: Optional[bool] = True

class CountryCreate(CountryBase):
    pass

class CountryUpdate(BaseModel):
    iso_alpha3: Optional[str] = None
    name: Optional[str] = None
    active: Optional[bool] = None

class CountryResponse(CountryBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
