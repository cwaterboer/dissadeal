from django.conf import settings
from django.db import models

from common.models.base import TimeStampedModel
from organizations.models.organization import Organization


class Membership(TimeStampedModel):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        MEMBER = "member", "Member"
        VIEWER = "viewer", "Viewer"

    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="memberships")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="memberships")
    role = models.CharField(max_length=16, choices=Role.choices, default=Role.MEMBER)

    class Meta:
        unique_together = ("organization", "user")

    ROLE_LEVELS = {
        Role.VIEWER: 10,
        Role.MEMBER: 20,
        Role.ADMIN: 30,
    }

    def has_at_least_role(self, role: str) -> bool:
        required_level = self.ROLE_LEVELS.get(role, 0)
        current_level = self.ROLE_LEVELS.get(self.role, 0)
        return current_level >= required_level
