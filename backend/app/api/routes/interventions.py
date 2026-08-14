from typing import Any, List, Optional, Dict
from uuid import UUID
from fastapi import APIRouter, Depends, Body
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.models.user import User
from app.models.enums import InterventionStatus
from app.schemas.intervention import InterventionResponse
from app.services.intervention_service import InterventionService
from app.api.deps import get_current_user

router = APIRouter()

@router.get("", response_model=List[InterventionResponse])
async def read_interventions(
    status: Optional[InterventionStatus] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = InterventionService(db)
    return await service.get_interventions(status=status, skip=skip, limit=limit)

@router.get("/{intervention_id}", response_model=InterventionResponse)
async def read_intervention(
    intervention_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = InterventionService(db)
    return await service.get_intervention(intervention_id)

@router.post("/{intervention_id}/solve", response_model=InterventionResponse)
async def solve_intervention(
    intervention_id: UUID,
    solution: Dict[str, Any] = Body(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Any:
    service = InterventionService(db)
    return await service.submit_solution(intervention_id, solution)
