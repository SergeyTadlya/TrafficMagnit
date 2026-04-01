import os
from celery import Celery
from celery.schedules import crontab

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault(key="DJANGO_SETTINGS_MODULE", value="config.settings")
celery_app = Celery(main="config")

# Using a string here means the worker doesn't have to serialize the configuration object to child processes.
# namespace='CELERY' means all celery-related configuration keys should have a `CELERY_` prefix.
celery_app.config_from_object(obj="django.conf:settings", namespace="CELERY")

# Load task modules from all registered Django apps.
celery_app.autodiscover_tasks()

# Crontab tasks
celery_app.conf.beat_schedule = {
    'cod_payment_status_check': {
        'task': 'apps.exchange_rate.tasks.exchange_rates_save',
        'schedule': crontab(minute='*/5')  # every 5 minutes
    }
}
