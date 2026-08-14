from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.country import Country
from app.models.route import Route
from app.models.visa_category import VisaCategory
from app.models.vfs_location import VFSLocation

from app.schemas.country import CountryCreate, CountryUpdate
from app.schemas.route import RouteCreate, RouteUpdate
from app.schemas.visa_category import VisaCategoryCreate, VisaCategoryUpdate
from app.schemas.location import LocationCreate, LocationUpdate

class RouteRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    # Country
    async def get_countries(self, skip: int = 0, limit: int = 100) -> List[Country]:
        result = await self.db.execute(select(Country).offset(skip).limit(limit))
        return list(result.scalars().all())
        
    async def get_country(self, country_id: UUID) -> Optional[Country]:
        result = await self.db.execute(select(Country).where(Country.id == country_id))
        return result.scalars().first()

    async def create_country(self, obj_in: CountryCreate) -> Country:
        db_obj = Country(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    # Route
    async def get_routes(self, skip: int = 0, limit: int = 100) -> List[Route]:
        result = await self.db.execute(
            select(Route)
            .options(selectinload(Route.origin_country), selectinload(Route.destination_country))
            .offset(skip).limit(limit)
        )
        return list(result.scalars().all())
        
    async def get_route(self, route_id: UUID) -> Optional[Route]:
        result = await self.db.execute(
            select(Route)
            .options(selectinload(Route.origin_country), selectinload(Route.destination_country))
            .where(Route.id == route_id)
        )
        return result.scalars().first()
        
    async def create_route(self, obj_in: RouteCreate) -> Route:
        db_obj = Route(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    # VisaCategory
    async def get_visa_categories(self, route_id: UUID = None, skip: int = 0, limit: int = 100) -> List[VisaCategory]:
        query = select(VisaCategory)
        if route_id:
            query = query.where(VisaCategory.route_id == route_id)
        result = await self.db.execute(query.offset(skip).limit(limit))
        return list(result.scalars().all())
        
    async def create_visa_category(self, obj_in: VisaCategoryCreate) -> VisaCategory:
        db_obj = VisaCategory(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    # VFSLocation
    async def get_locations(self, route_id: UUID = None, skip: int = 0, limit: int = 100) -> List[VFSLocation]:
        query = select(VFSLocation)
        if route_id:
            query = query.where(VFSLocation.route_id == route_id)
        result = await self.db.execute(query.offset(skip).limit(limit))
        return list(result.scalars().all())

    async def create_location(self, obj_in: LocationCreate) -> VFSLocation:
        db_obj = VFSLocation(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj
