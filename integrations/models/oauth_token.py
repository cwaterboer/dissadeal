from django.db import models

from common.models.base import TimeStampedModel
from integrations.models.integration import Integration


class OAuthToken(TimeStampedModel):
    integration = models.OneToOneField(Integration, on_delete=models.CASCADE, related_name="oauth_token")
    access_token = models.TextField()
    refresh_token = models.TextField(blank=True, default="")
    expires_at = models.DateTimeField(null=True, blank=True)
