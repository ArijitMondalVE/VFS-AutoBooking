from typing import Any, List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.booking_job import BookingJobCreate, BookingJobResponse, BookingJobDetailResponse
from app.services.booking_job_service import BookingJobService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("", response_model=List[BookingJobDetailResponse])
async def read_booking_jobs(
    group_id: Optional[UUID] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.get_booking_jobs(group_id=group_id, skip=skip, limit=limit)

@router.post("", response_model=BookingJobResponse)
async def create_booking_job(
    *,
    db: AsyncSession = Depends(get_db),
    job_in: BookingJobCreate,
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.create_booking_job(job_in)

@router.get("/{job_id}", response_model=BookingJobDetailResponse)
async def read_booking_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.get_booking_job(job_id)

@router.post("/{job_id}/start", response_model=BookingJobResponse)
async def start_booking_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.start_job(job_id)

@router.post("/{job_id}/pause", response_model=BookingJobResponse)
async def pause_booking_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.pause_job(job_id)

@router.post("/{job_id}/resume", response_model=BookingJobResponse)
async def resume_booking_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.resume_job(job_id)

@router.post("/{job_id}/stop", response_model=BookingJobResponse)
async def stop_booking_job(
    job_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingJobService(db)
    return await service.stop_job(job_id)
