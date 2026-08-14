from typing import Any, List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.location import LocationCreate, LocationResponse
from app.services.route_service import RouteService
from app.api.deps import get_current_user, get_current_active_superuser

router = APIRouter()

@router.get("", response_model=List[LocationResponse])
async def read_locations(
    route_id: Optional[UUID] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    route_service = RouteService(db)
    return await route_service.get_locations(route_id=route_id, skip=skip, limit=limit)

@router.post("", response_model=LocationResponse)
async def create_location(
    *,
    db: AsyncSession = Depends(get_db),
    location_in: LocationCreate,
    current_user: User = Depends(get_current_active_superuser)
) -> Any:
    route_service = RouteService(db)
    return await route_service.create_location(location_in)
