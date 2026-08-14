from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.intervention import Intervention
from app.models.enums import InterventionStatus
from app.schemas.intervention import InterventionCreate, InterventionUpdate

class InterventionRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_multi(self, status: Optional[InterventionStatus] = None, skip: int = 0, limit: int = 100) -> List[Intervention]:
        query = select(Intervention).options(selectinload(Intervention.booking_job))
        if status:
            query = query.where(Intervention.status == status)
        result = await self.db.execute(query.offset(skip).limit(limit))
        return list(result.scalars().all())

    async def get_by_id(self, intervention_id: UUID) -> Optional[Intervention]:
        result = await self.db.execute(
            select(Intervention)
            .options(selectinload(Intervention.booking_job))
            .where(Intervention.id == intervention_id)
        )
        return result.scalars().first()

    async def create(self, obj_in: InterventionCreate) -> Intervention:
        db_obj = Intervention(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    async def update(self, db_obj: Intervention, obj_in: InterventionUpdate) -> Intervention:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj
