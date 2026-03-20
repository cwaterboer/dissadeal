from django.db import models

from ai.models.prompt_template import PromptTemplate
from common.models.base import TimeStampedModel


class AIJob(TimeStampedModel):
    prompt_template = models.ForeignKey(PromptTemplate, on_delete=models.CASCADE, related_name="jobs")
    status = models.CharField(max_length=32, default="queued")
