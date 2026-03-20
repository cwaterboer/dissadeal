from django.db import models

from billing.models.customer import Customer
from common.models.base import TimeStampedModel


class Subscription(TimeStampedModel):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="subscriptions")
    plan_code = models.CharField(max_length=64)
    status = models.CharField(max_length=32)
