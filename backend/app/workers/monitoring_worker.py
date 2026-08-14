from app.workers.celery_app import celery_app
import asyncio
from uuid import UUID
import logging
from sqlalchemy import select

from app.core.database import AsyncSessionLocal
from app.models.booking_job import BookingJob
from app.models.enums import BookingStatus
from app.workers.booking_worker import run_booking_job

logger = logging.getLogger(__name__)

async def _process_monitoring(job_id_str: str = None):
    async with AsyncSessionLocal() as db:
        if job_id_str:
            # Monitor a specific job
            job_id = UUID(job_id_str)
            job = await db.get(BookingJob, job_id)
            if job and job.status == BookingStatus.IN_PROGRESS:
                logger.info(f"Monitoring job {job_id}")
                # Dispatch the browser job to check slots
                run_booking_job.delay(str(job_id))
        else:
            # Poll all active jobs that need checking
            result = await db.execute(select(BookingJob).where(BookingJob.status == BookingStatus.IN_PROGRESS))
            active_jobs = result.scalars().all()
            for job in active_jobs:
                logger.info(f"Triggering monitoring for active job {job.id}")
                run_booking_job.delay(str(job.id))

@celery_app.task(bind=True)
def monitor_booking_job(self, job_id: str = None):
    """
    Celery task that checks for appointment slots or triggers a check for all active jobs.
    """
    try:
        asyncio.run(_process_monitoring(job_id))
    except Exception as exc:
        logger.error(f"Error in monitoring worker: {exc}")
        self.retry(exc=exc, countdown=60)
