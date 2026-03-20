from django.db import models

from common.models.base import TimeStampedModel
from organizations.models.organization import Organization


class TenantSettings(TimeStampedModel):
    organization = models.OneToOneField(Organization, on_delete=models.CASCADE, related_name="tenant_settings")
    data = models.JSONField(default=dict, blank=True)
