from django.db import models

from ai.models.ai_job import AIJob
from common.models.base import TimeStampedModel


class AIResult(TimeStampedModel):
    ai_job = models.OneToOneField(AIJob, on_delete=models.CASCADE, related_name="result")
    output = models.JSONField(default=dict)
