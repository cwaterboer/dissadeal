from django.db import models

from common.models.base import OrganizationScopedModel


class WebhookEvent(OrganizationScopedModel):
    source = models.CharField(max_length=64)
    event_type = models.CharField(max_length=128)
    payload = models.JSONField(default=dict)
    idempotency_key = models.CharField(max_length=128, db_index=True)
