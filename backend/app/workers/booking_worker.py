from app.workers.celery_app import celery_app
import asyncio
from uuid import UUID
import logging

from app.core.database import AsyncSessionLocal
from app.services.booking_job_service import BookingJobService
from app.automation.state_machine.state_machine import StateMachine
from app.models.enums import BookingStatus, AutomationState
from app.schemas.booking_job import BookingJobUpdate

logger = logging.getLogger(__name__)

async def _process_booking_job(job_id_str: str):
    job_id = UUID(job_id_str)
    async with AsyncSessionLocal() as db:
        service = BookingJobService(db)
        job = await service.get_booking_job(job_id)
        
        if job.status == BookingStatus.STOPPED:
            logger.info(f"Job {job_id} is stopped. Aborting.")
            return

        from app.automation.browser_manager import BrowserManager
        from app.automation.workflows.vfs_global_workflow import VfsGlobalWorkflow
        
        async with BrowserManager(headless=True) as browser_manager:
            # Inject the concrete workflow implementation
            from app.automation.workflows.vfs_global_workflow import VfsGlobalWorkflow
            from app.automation.exceptions import RateLimitExceededException
            from playwright.async_api import TimeoutError as PlaywrightTimeoutError
            
            workflow = VfsGlobalWorkflow(job_id, browser_manager)
            state_machine = StateMachine(job_id, workflow=workflow)
            state_machine.current_state = job.automation_state
            
            logger.info(f"Starting execution for job {job_id} in state {state_machine.current_state}")
            
            try:
                await state_machine.execute_current_state()
                # Save the advanced state back to the database
                await service.update_booking_job(job_id, BookingJobUpdate(automation_state=state_machine.current_state, status=state_machine.status))
            except RateLimitExceededException as e:
                logger.error(f"Rate Limit Exceeded for job {job_id}: {e}")
                await service.update_booking_job(job_id, BookingJobUpdate(status=BookingStatus.STOPPED))
                # For a real implementation, we would use self.retry(countdown=900) to back off.
                # Since we extracted this to an async helper outside the task scope, we stop it for now.
                raise
            except PlaywrightTimeoutError as e:
                logger.error(f"Playwright timeout for job {job_id}: {e}")
                await service.update_booking_job(job_id, BookingJobUpdate(status=BookingStatus.FAILED))
                raise
            except Exception as e:
                logger.error(f"Unexpected error in job {job_id}: {e}")
                await service.update_booking_job(job_id, BookingJobUpdate(status=BookingStatus.FAILED))
                raise


@celery_app.task(bind=True, max_retries=3)
def run_booking_job(self, job_id: str):
    """
    Celery task that executes a booking job. 
    It bridges the sync Celery world to our async FastAPI/SQLAlchemy services.
    """
    try:
        asyncio.run(_process_booking_job(job_id))
    except Exception as exc:
        logger.error(f"Error running booking job {job_id}: {exc}")
        self.retry(exc=exc, countdown=60)
