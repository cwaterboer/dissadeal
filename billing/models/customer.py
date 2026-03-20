from django.db import models

from common.models.base import OrganizationScopedModel


class Customer(OrganizationScopedModel):
    external_id = models.CharField(max_length=128, blank=True, default="")

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["organization"], name="unique_customer_per_organization"),
        ]
