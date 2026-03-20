from django.db import models

from campaigns.models.campaign import Campaign
from common.models.base import TimeStampedModel


class Template(TimeStampedModel):
    campaign = models.ForeignKey(Campaign, on_delete=models.CASCADE, related_name="templates")
    channel = models.CharField(max_length=32)
    body = models.TextField()
