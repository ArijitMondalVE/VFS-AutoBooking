from typing import Any, List
from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.schemas.booking_group import BookingGroupCreate, BookingGroupUpdate, BookingGroupResponse, BookingGroupDetailResponse
from app.services.booking_group_service import BookingGroupService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("", response_model=List[BookingGroupDetailResponse])
async def read_booking_groups(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingGroupService(db)
    return await service.get_booking_groups(skip=skip, limit=limit)

@router.get("/{group_id}", response_model=BookingGroupDetailResponse)
async def read_booking_group(
    group_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingGroupService(db)
    return await service.get_booking_group(group_id)

@router.post("", response_model=BookingGroupResponse)
async def create_booking_group(
    *,
    db: AsyncSession = Depends(get_db),
    group_in: BookingGroupCreate,
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingGroupService(db)
    return await service.create_booking_group(group_in)

@router.put("/{group_id}", response_model=BookingGroupResponse)
async def update_booking_group(
    group_id: UUID,
    *,
    db: AsyncSession = Depends(get_db),
    group_in: BookingGroupUpdate,
    current_user: User = Depends(get_current_user)
) -> Any:
    service = BookingGroupService(db)
    return await service.update_booking_group(group_id, group_in)
