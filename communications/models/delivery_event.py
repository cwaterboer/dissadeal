from django.db import models

from common.models.base import TimeStampedModel
from communications.models.message import Message


class DeliveryEvent(TimeStampedModel):
    message = models.ForeignKey(Message, on_delete=models.CASCADE, related_name="delivery_events")
    event = models.CharField(max_length=64)
    payload = models.JSONField(default=dict)
