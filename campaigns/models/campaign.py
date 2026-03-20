from django.db import models

from common.models.base import OrganizationScopedModel


class Campaign(OrganizationScopedModel):
    name = models.CharField(max_length=255)
    starts_at = models.DateTimeField(null=True, blank=True)
