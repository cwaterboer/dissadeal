from django.db import models

from common.models.base import OrganizationScopedModel


class Schedule(OrganizationScopedModel):
    name = models.CharField(max_length=255)
