from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.applicant import Applicant
from app.schemas.applicant import ApplicantCreate, ApplicantUpdate

class ApplicantRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_multi(self, skip: int = 0, limit: int = 100) -> List[Applicant]:
        result = await self.db.execute(select(Applicant).offset(skip).limit(limit))
        return list(result.scalars().all())

    async def get_by_id(self, applicant_id: UUID) -> Optional[Applicant]:
        result = await self.db.execute(select(Applicant).where(Applicant.id == applicant_id))
        return result.scalars().first()

    async def create(self, obj_in: ApplicantCreate) -> Applicant:
        db_obj = Applicant(**obj_in.model_dump())
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    async def update(self, db_obj: Applicant, obj_in: ApplicantUpdate) -> Applicant:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        self.db.add(db_obj)
        await self.db.commit()
        await self.db.refresh(db_obj)
        return db_obj

    async def delete(self, db_obj: Applicant) -> None:
        await self.db.delete(db_obj)
        await self.db.commit()
