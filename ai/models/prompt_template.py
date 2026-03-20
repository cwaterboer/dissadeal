from django.db import models

from common.models.base import OrganizationScopedModel


class PromptTemplate(OrganizationScopedModel):
    name = models.CharField(max_length=255)
    template = models.TextField()
