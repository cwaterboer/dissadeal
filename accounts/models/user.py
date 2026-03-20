from django.contrib.auth.models import AbstractUser

from organizations.permissions import user_has_role


class User(AbstractUser):
    def has_org_role(self, organization, minimum_role: str) -> bool:
        return user_has_role(self, organization, minimum_role)
