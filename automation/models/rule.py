from django.db import models

from automation.models.workflow import Workflow
from common.models.base import TimeStampedModel


class Rule(TimeStampedModel):
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE, related_name="rules")
    expression = models.TextField()
