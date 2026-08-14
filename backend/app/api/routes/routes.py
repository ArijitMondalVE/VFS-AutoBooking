from typing import Any, List
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.route import RouteCreate, RouteWithCountriesResponse
from app.services.route_service import RouteService
from app.api.deps import get_current_user, get_current_active_superuser

router = APIRouter()

@router.get("", response_model=List[RouteWithCountriesResponse])
async def read_routes(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    route_service = RouteService(db)
    return await route_service.get_routes(skip=skip, limit=limit)

@router.get("/{route_id}", response_model=RouteWithCountriesResponse)
async def read_route(
    route_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    route_service = RouteService(db)
    return await route_service.get_route(route_id)

@router.post("", response_model=RouteWithCountriesResponse)
async def create_route(
    *,
    db: AsyncSession = Depends(get_db),
    route_in: RouteCreate,
    current_user: User = Depends(get_current_active_superuser)
) -> Any:
    route_service = RouteService(db)
    return await route_service.create_route(route_in)
