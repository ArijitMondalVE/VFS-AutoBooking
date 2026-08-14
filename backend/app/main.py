from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import asyncio
import logging
from app.core.config import settings
from app.api.router import api_router
from app.core.broadcaster import broadcaster
from app.api.websockets import manager as ws_manager

logger = logging.getLogger(__name__)

async def postgres_listener():
    """Background task to listen to PostgreSQL NOTIFY events and broadcast via WS."""
    if not broadcaster.pool:
        return
        
    try:
        # We need a dedicated connection for listening
        broadcaster._listener_conn = await broadcaster.pool.acquire()
        
        async def handle_notification(connection, pid, channel, payload):
            # Relay to all connected websocket clients
            await ws_manager.broadcast(payload)
            
        await broadcaster._listener_conn.add_listener(broadcaster.channel_name, handle_notification)
        logger.info("Started PostgreSQL NOTIFY listener for WebSockets")
        
        # Keep the task alive while listening
        while True:
            await asyncio.sleep(3600)
            
    except asyncio.CancelledError:
        logger.info("PostgreSQL listener cancelled")
    except Exception as e:
        logger.error(f"Error in PostgreSQL listener: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up VFS AutoBooking Platform...")
    await broadcaster.connect()
    
    # Start the listener task
    listener_task = asyncio.create_task(postgres_listener())
    
    yield
    
    logger.info("Shutting down...")
    listener_task.cancel()
    await broadcaster.disconnect()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="0.1.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

# Set up CORS middleware
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/health/ready")
async def health_ready():
    # To be expanded with database/redis checks later
    return {"status": "ready"}

@app.get("/health")
async def health_check():
    return {"status": "ok"}
