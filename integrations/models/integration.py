from django.db import models

from common.models.base import OrganizationScopedModel


class Integration(OrganizationScopedModel):
    provider = models.CharField(max_length=64)
    is_active = models.BooleanField(default=True)
