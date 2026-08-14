from typing import Optional, List
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.schemas.country import CountryResponse

class RouteBase(BaseModel):
    origin_country_id: UUID
    destination_country_id: UUID
    route_code: str
    active: Optional[bool] = True

class RouteCreate(RouteBase):
    pass

class RouteUpdate(BaseModel):
    origin_country_id: Optional[UUID] = None
    destination_country_id: Optional[UUID] = None
    route_code: Optional[str] = None
    active: Optional[bool] = None

class RouteResponse(RouteBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    created_at: datetime
    updated_at: datetime
    
class RouteWithCountriesResponse(RouteResponse):
    origin_country: CountryResponse
    destination_country: CountryResponse
