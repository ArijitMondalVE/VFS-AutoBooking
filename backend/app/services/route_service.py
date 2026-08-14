from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.country import Country
from app.models.route import Route
from app.models.visa_category import VisaCategory
from app.models.vfs_location import VFSLocation

from app.schemas.country import CountryCreate
from app.schemas.route import RouteCreate
from app.schemas.visa_category import VisaCategoryCreate
from app.schemas.location import LocationCreate

from app.repositories.route_repository import RouteRepository
from app.core.exceptions import ResourceNotFoundException

class RouteService:
    def __init__(self, db: AsyncSession):
        self.repository = RouteRepository(db)

    # Country
    async def get_countries(self, skip: int = 0, limit: int = 100) -> List[Country]:
        return await self.repository.get_countries(skip=skip, limit=limit)

    async def create_country(self, country_in: CountryCreate) -> Country:
        return await self.repository.create_country(country_in)

    # Route
    async def get_routes(self, skip: int = 0, limit: int = 100) -> List[Route]:
        return await self.repository.get_routes(skip=skip, limit=limit)

    async def get_route(self, route_id: UUID) -> Route:
        route = await self.repository.get_route(route_id)
        if not route:
            raise ResourceNotFoundException(resource="Route")
        return route

    async def create_route(self, route_in: RouteCreate) -> Route:
        return await self.repository.create_route(route_in)

    # Visa Category
    async def get_visa_categories(self, route_id: UUID = None, skip: int = 0, limit: int = 100) -> List[VisaCategory]:
        return await self.repository.get_visa_categories(route_id=route_id, skip=skip, limit=limit)

    async def create_visa_category(self, category_in: VisaCategoryCreate) -> VisaCategory:
        return await self.repository.create_visa_category(category_in)

    # Location
    async def get_locations(self, route_id: UUID = None, skip: int = 0, limit: int = 100) -> List[VFSLocation]:
        return await self.repository.get_locations(route_id=route_id, skip=skip, limit=limit)

    async def create_location(self, location_in: LocationCreate) -> VFSLocation:
        return await self.repository.create_location(location_in)
