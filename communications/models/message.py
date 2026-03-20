from django.db import models

from common.models.base import OrganizationScopedModel


class Message(OrganizationScopedModel):
    channel = models.CharField(max_length=32)
    to = models.CharField(max_length=255)
    body = models.TextField()
