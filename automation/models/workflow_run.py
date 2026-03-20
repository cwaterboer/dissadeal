from django.db import models

from automation.models.workflow import Workflow
from common.models.base import TimeStampedModel


class WorkflowRun(TimeStampedModel):
    workflow = models.ForeignKey(Workflow, on_delete=models.CASCADE, related_name="runs")
    state = models.CharField(max_length=32, default="pending")
