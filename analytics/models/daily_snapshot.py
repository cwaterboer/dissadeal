from django.db import models

from common.models.base import OrganizationScopedModel


class DailySnapshot(OrganizationScopedModel):
    date = models.DateField()
    metrics = models.JSONField(default=dict)
