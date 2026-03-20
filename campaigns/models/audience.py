from django.db import models

from campaigns.models.campaign import Campaign
from common.models.base import TimeStampedModel


class Audience(TimeStampedModel):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="audiences")
    filters = models.JSONField(default=dict)
