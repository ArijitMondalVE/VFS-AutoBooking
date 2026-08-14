import json
import logging
import asyncpg
from app.core.config import settings

logger = logging.getLogger(__name__)

class Broadcaster:
    """
    PostgreSQL LISTEN/NOTIFY broadcaster to bridge Celery workers and FastAPI WebSockets.
    """
    def __init__(self):
        self.pool: asyncpg.Pool = None
        self.channel_name = "vfs_events"
        self._listener_conn = None

    async def connect(self):
        # We parse out the +asyncpg for asyncpg's connection pool
        db_url = settings.DATABASE_URL.replace("+asyncpg", "")
        self.pool = await asyncpg.create_pool(db_url)
        logger.info("Broadcaster connected to PostgreSQL")

    async def disconnect(self):
        if self._listener_conn:
            await self.pool.release(self._listener_conn)
        if self.pool:
            await self.pool.close()

    async def publish(self, event_type: str, payload: dict):
        if not self.pool:
            return
            
        message = json.dumps({
            "event": event_type,
            "data": payload
        })
        
        async with self.pool.acquire() as conn:
            await conn.execute(f"NOTIFY {self.channel_name}, '{message}'")

# Global instance
broadcaster = Broadcaster()
