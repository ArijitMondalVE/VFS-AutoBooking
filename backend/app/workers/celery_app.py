from celery import Celery
import os

# Create the celery app
# Read config from environment variables directly, assuming they'll be set in the worker container
broker_url = os.environ.get("CELERY_BROKER_URL", "sqla+postgresql://localhost/vfs_auto")
result_backend = os.environ.get("CELERY_RESULT_BACKEND", "db+postgresql://localhost/vfs_auto")

celery_app = Celery(
    "vfs_autobooking",
    broker=broker_url,
    backend=result_backend,
    include=["app.workers.booking_worker", "app.workers.monitoring_worker", "app.workers.sync_worker", "app.workers.notification_worker"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

# Dummy task for testing
@celery_app.task
def test_task():
    return "Celery is working!"
