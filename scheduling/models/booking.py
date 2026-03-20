from django.db import models

from common.models.base import TimeStampedModel
from scheduling.models.schedule import Schedule


class Booking(TimeStampedModel):
    schedule = models.ForeignKey(Schedule, on_delete=models.CASCADE, related_name="bookings")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
