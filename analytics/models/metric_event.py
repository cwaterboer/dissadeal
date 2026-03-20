from django.db import models

from common.models.base import OrganizationScopedModel


class MetricEvent(OrganizationScopedModel):
    name = models.CharField(max_length=128)
    payload = models.JSONField(default=dict)
