from django.db import models

from common.models.base import TimeStampedModel
from scheduling.models.booking import Booking


class Reminder(TimeStampedModel):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="reminders")
    send_at = models.DateTimeField()
