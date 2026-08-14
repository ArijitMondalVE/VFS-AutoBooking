from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.booking_job import BookingJob
from app.schemas.booking_job import BookingJobCreate, BookingJobUpdate

class BookingJobRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_multi(self, group_id: Optional[UUID] = None, skip: int = 0, limit: int = 100) -> List[BookingJob]:
        query = select(BookingJob).options(selectinload(BookingJob.location))
        if group_id:
            query = query.where(BookingJob.booking_group_id == group_id)
        result = await self.db.execute(query.offset(skip).limit(limit))
        return list(result.scalars().all())

    async def get_by_id(self, job_id: UUID) -> Optional[BookingJob]:
        result = await self.db.execute(
            select(BookingJob)
            .options(selectinload(BookingJob.location))
            .where(BookingJob.id == job_id)
        )
        return result.scalars().first()

    async def create(self, obj_in: BookingJobCreate) -> BookingJob:
        db_obj = BookingJob(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    async def update(self, db_obj: BookingJob, obj_in: BookingJobUpdate) -> BookingJob:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj
