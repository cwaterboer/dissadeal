from django.db import models

from common.models.base import TimeStampedModel


class Organization(TimeStampedModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    objects = models.Manager()
    all_objects = models.Manager()

    def __str__(self) -> str:
        return self.name
