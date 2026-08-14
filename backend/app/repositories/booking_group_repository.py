from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.booking_group import BookingGroup
from app.schemas.booking_group import BookingGroupCreate, BookingGroupUpdate

class BookingGroupRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_multi(self, skip: int = 0, limit: int = 100) -> List[BookingGroup]:
        result = await self.db.execute(
            select(BookingGroup)
            .options(selectinload(BookingGroup.applicant), selectinload(BookingGroup.route), selectinload(BookingGroup.visa_category))
            .offset(skip).limit(limit)
        )
        return list(result.scalars().all())

    async def get_by_id(self, group_id: UUID) -> Optional[BookingGroup]:
        result = await self.db.execute(
            select(BookingGroup)
            .options(selectinload(BookingGroup.applicant), selectinload(BookingGroup.route), selectinload(BookingGroup.visa_category))
            .where(BookingGroup.id == group_id)
        )
        return result.scalars().first()

    async def create(self, obj_in: BookingGroupCreate) -> BookingGroup:
        db_obj = BookingGroup(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    async def update(self, db_obj: BookingGroup, obj_in: BookingGroupUpdate) -> BookingGroup:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj
