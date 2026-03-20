from django.db import models

from billing.models.customer import Customer
from common.models.base import TimeStampedModel


class Invoice(TimeStampedModel):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="invoices")
    total_cents = models.PositiveIntegerField(default=0)
    currency = models.CharField(max_length=3, default="USD")
