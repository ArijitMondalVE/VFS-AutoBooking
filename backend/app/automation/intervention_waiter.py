import asyncio
import logging
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.models.enums import InterventionStatus
from app.services.intervention_service import InterventionService

logger = logging.getLogger(__name__)

class InterventionWaiter:
    """
    Utility used by the Celery worker to wait for a human to solve an intervention.
    In a fully robust system, this would use Redis Pub/Sub so it doesn't poll.
    For POC, we will use a simple async polling mechanism against the database.
    """
    
    @staticmethod
    async def wait_for_solution(intervention_id: UUID, timeout_seconds: int = 300) -> dict:
        """
        Blocks the async execution until the intervention is marked as COMPLETED or EXPIRED.
        """
        logger.info(f"Waiting for solution for intervention {intervention_id}")
        start_time = asyncio.get_event_loop().time()
        
        while True:
            current_time = asyncio.get_event_loop().time()
            if current_time - start_time > timeout_seconds:
                logger.error(f"Intervention {intervention_id} timed out.")
                raise TimeoutError(f"Timed out waiting for intervention {intervention_id}")
                
            async with AsyncSessionLocal() as db:
                service = InterventionService(db)
                intervention = await service.get_intervention(intervention_id)
                
                if intervention.status == InterventionStatus.COMPLETED:
                    logger.info(f"Intervention {intervention_id} solved.")
                    return intervention.solution_payload
                
                if intervention.status == InterventionStatus.EXPIRED:
                    raise TimeoutError(f"Intervention {intervention_id} expired.")
                    
            # Wait before polling again
            await asyncio.sleep(5)
