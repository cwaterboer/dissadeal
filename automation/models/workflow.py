from django.db import models

from common.models.base import OrganizationScopedModel


class Workflow(OrganizationScopedModel):
    name = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)
