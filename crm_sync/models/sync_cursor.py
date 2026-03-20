from django.db import models

from common.models.base import TimeStampedModel
from crm_sync.models.sync_job import SyncJob


class SyncCursor(TimeStampedModel):
    sync_job = models.OneToOneField(SyncJob, on_delete=models.CASCADE, related_name="cursor")
    cursor = models.CharField(max_length=255)
