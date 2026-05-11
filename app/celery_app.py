from celery import Celery

from app.config import Config


celery = Celery(
    "data_analytics_platform",
    broker=Config.CELERY_BROKER_URL,
    backend=Config.CELERY_RESULT_BACKEND,
)
celery.conf.update(task_track_started=True, timezone="UTC")
