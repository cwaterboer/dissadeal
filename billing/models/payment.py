from django.db import models

from billing.models.invoice import Invoice
from common.models.base import TimeStampedModel


class Payment(TimeStampedModel):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="payments")
    amount_cents = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=32)
