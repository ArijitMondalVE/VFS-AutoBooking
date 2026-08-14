from typing import List, Optional
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.booking_job import BookingJob
from app.models.enums import BookingStatus
from app.schemas.booking_job import BookingJobCreate, BookingJobUpdate
from app.repositories.booking_job_repository import BookingJobRepository
from app.core.exceptions import ResourceNotFoundException

class BookingJobService:
    def __init__(self, db: AsyncSession):
        self.repository = BookingJobRepository(db)

    async def get_booking_jobs(self, group_id: Optional[UUID] = None, skip: int = 0, limit: int = 100) -> List[BookingJob]:
        return await self.repository.get_multi(group_id=group_id, skip=skip, limit=limit)

    async def get_booking_job(self, job_id: UUID) -> BookingJob:
        job = await self.repository.get_by_id(job_id)
        if not job:
            raise ResourceNotFoundException(resource="BookingJob")
        return job

    async def create_booking_job(self, job_in: BookingJobCreate) -> BookingJob:
        return await self.repository.create(job_in)

    async def update_booking_job(self, id: UUID, obj_in: BookingJobUpdate) -> BookingJob:
        db_obj = await self.repository.update(id, obj_in)
        
        # Broadcast the state change
        from app.core.broadcaster import broadcaster
        import asyncio
        payload = {
            "id": str(db_obj.id),
            "status": db_obj.status.value,
            "automation_state": db_obj.automation_state.value
        }
        asyncio.create_task(broadcaster.publish("job_updated", payload))
        
        return db_obj

    async def start_job(self, job_id: UUID) -> BookingJob:
        # Trigger celery worker here in Phase 5
        from app.workers.booking_worker import run_booking_job
        job = await self.get_booking_job(job_id)
        job = await self.repository.update(job, BookingJobUpdate(status=BookingStatus.IN_PROGRESS))
        run_booking_job.delay(str(job_id))
        return job

    async def pause_job(self, job_id: UUID) -> BookingJob:
        job = await self.get_booking_job(job_id)
        return await self.repository.update(job, BookingJobUpdate(status=BookingStatus.STOPPED))

    async def resume_job(self, job_id: UUID) -> BookingJob:
        job = await self.get_booking_job(job_id)
        job = await self.repository.update(job, BookingJobUpdate(status=BookingStatus.IN_PROGRESS))
        # Trigger celery worker here to resume
        from app.workers.booking_worker import run_booking_job
        run_booking_job.delay(str(job_id))
        return job

    async def stop_job(self, job_id: UUID) -> BookingJob:
        job = await self.get_booking_job(job_id)
        return await self.repository.update(job, BookingJobUpdate(status=BookingStatus.STOPPED))
