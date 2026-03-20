from django.db import models

from common.models.base import TimeStampedModel
from crm_sync.models.sync_job import SyncJob


class SyncError(TimeStampedModel):
    sync_job = models.ForeignKey(SyncJob, on_delete=models.CASCADE, related_name="errors")
    message = models.TextField()
