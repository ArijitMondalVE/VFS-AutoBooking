from typing import List
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.applicant import Applicant
from app.schemas.applicant import ApplicantCreate, ApplicantUpdate
from app.repositories.applicant_repository import ApplicantRepository
from app.core.exceptions import ResourceNotFoundException

class ApplicantService:
    def __init__(self, db: AsyncSession):
        self.repository = ApplicantRepository(db)

    async def get_applicants(self, skip: int = 0, limit: int = 100) -> List[Applicant]:
        return await self.repository.get_multi(skip=skip, limit=limit)

    async def get_applicant(self, applicant_id: UUID) -> Applicant:
        applicant = await self.repository.get_by_id(applicant_id)
        if not applicant:
            raise ResourceNotFoundException(resource="Applicant")
        return applicant

    async def create_applicant(self, applicant_in: ApplicantCreate) -> Applicant:
        return await self.repository.create(applicant_in)

    async def update_applicant(self, applicant_id: UUID, applicant_in: ApplicantUpdate) -> Applicant:
        applicant = await self.get_applicant(applicant_id)
        return await self.repository.update(applicant, applicant_in)
