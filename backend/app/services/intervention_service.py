from typing import List, Optional, Dict, Any
from uuid import UUID
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.intervention import Intervention
from app.models.enums import InterventionStatus
from app.schemas.intervention import InterventionCreate, InterventionUpdate
from app.repositories.intervention_repository import InterventionRepository
from app.core.exceptions import ResourceNotFoundException

class InterventionService:
    def __init__(self, db: AsyncSession):
        self.repository = InterventionRepository(db)

    async def get_interventions(self, status: Optional[InterventionStatus] = None, skip: int = 0, limit: int = 100) -> List[Intervention]:
        return await self.repository.get_multi(status=status, skip=skip, limit=limit)

    async def get_intervention(self, intervention_id: UUID) -> Intervention:
        intervention = await self.repository.get_by_id(intervention_id)
        if not intervention:
            raise ResourceNotFoundException(resource="Intervention")
        return intervention

    async def create_intervention(self, obj_in: InterventionCreate) -> Intervention:
        db_obj = await self.repository.create(obj_in)
        
        # Broadcast the new intervention to WebSockets
        from app.core.broadcaster import broadcaster
        import asyncio
        payload = {
            "id": str(db_obj.id),
            "type": db_obj.type.value,
            "status": db_obj.status.value,
            "job_id": str(db_obj.booking_job_id)
        }
        asyncio.create_task(broadcaster.publish("intervention_created", payload))
        
        return db_obj

    async def submit_solution(self, intervention_id: UUID, solution: Dict[str, Any]) -> Intervention:
        intervention = await self.get_intervention(intervention_id)
        if intervention.status != InterventionStatus.PENDING:
            raise ValueError(f"Cannot submit solution for intervention in status {intervention.status}")
            
        update_in = InterventionUpdate(
            status=InterventionStatus.COMPLETED,
            solution_payload=solution,
            solved_at=datetime.utcnow()
        )
        return await self.repository.update(intervention, update_in)
