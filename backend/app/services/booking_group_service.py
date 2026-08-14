from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.booking_group import BookingGroup
from app.schemas.booking_group import BookingGroupCreate, BookingGroupUpdate
from app.repositories.booking_group_repository import BookingGroupRepository
from app.core.exceptions import ResourceNotFoundException

class BookingGroupService:
    def __init__(self, db: AsyncSession):
        self.repository = BookingGroupRepository(db)

    async def get_booking_groups(self, skip: int = 0, limit: int = 100) -> List[BookingGroup]:
        return await self.repository.get_multi(skip=skip, limit=limit)

    async def get_booking_group(self, group_id: UUID) -> BookingGroup:
        group = await self.repository.get_by_id(group_id)
        if not group:
            raise ResourceNotFoundException(resource="BookingGroup")
        return group

    async def create_booking_group(self, group_in: BookingGroupCreate) -> BookingGroup:
        return await self.repository.create(group_in)

    async def update_booking_group(self, group_id: UUID, group_in: BookingGroupUpdate) -> BookingGroup:
        group = await self.get_booking_group(group_id)
        return await self.repository.update(group, group_in)
