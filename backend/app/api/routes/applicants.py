from typing import Any, List
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.applicant import ApplicantCreate, ApplicantUpdate, ApplicantResponse
from app.services.applicant_service import ApplicantService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("", response_model=List[ApplicantResponse])
async def read_applicants(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = ApplicantService(db)
    return await service.get_applicants(skip=skip, limit=limit)

@router.get("/{applicant_id}", response_model=ApplicantResponse)
async def read_applicant(
    applicant_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = ApplicantService(db)
    return await service.get_applicant(applicant_id)

@router.post("", response_model=ApplicantResponse)
async def create_applicant(
    *,
    db: AsyncSession = Depends(get_db),
    applicant_in: ApplicantCreate,
    current_user: User = Depends(get_current_user)
) -> Any:
    service = ApplicantService(db)
    return await service.create_applicant(applicant_in)

@router.put("/{applicant_id}", response_model=ApplicantResponse)
async def update_applicant(
    applicant_id: UUID,
    *,
    db: AsyncSession = Depends(get_db),
    applicant_in: ApplicantUpdate,
    current_user: User = Depends(get_current_user)
) -> Any:
    service = ApplicantService(db)
    return await service.update_applicant(applicant_id, applicant_in)
