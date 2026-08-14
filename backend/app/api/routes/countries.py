from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.country import CountryCreate, CountryResponse
from app.services.route_service import RouteService
from app.api.deps import get_current_user, get_current_active_superuser

router = APIRouter()

@router.get("", response_model=List[CountryResponse])
async def read_countries(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    route_service = RouteService(db)
    return await route_service.get_countries(skip=skip, limit=limit)

@router.post("", response_model=CountryResponse)
async def create_country(
    *,
    db: AsyncSession = Depends(get_db),
    country_in: CountryCreate,
    current_user: User = Depends(get_current_active_superuser)
) -> Any:
    route_service = RouteService(db)
    return await route_service.create_country(country_in)
