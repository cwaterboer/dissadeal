from django.db import models

from common.middleware.tenant_context import get_current_org_id


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class OrganizationScopedQuerySet(models.QuerySet):
    def for_organization(self, organization):
        org_id = getattr(organization, "id", organization)
        return self.filter(organization_id=org_id)


class OrganizationScopedManager(models.Manager):
    """Default manager that enforces tenant isolation via request context."""

    def get_queryset(self):
        queryset = OrganizationScopedQuerySet(self.model, using=self._db)
        org_id = get_current_org_id()
        if org_id is None:
            return queryset.none()
        return queryset.filter(organization_id=org_id)

    def for_organization(self, organization):
        return OrganizationScopedQuerySet(self.model, using=self._db).for_organization(organization)


class OrganizationScopedModel(TimeStampedModel):
    organization = models.ForeignKey(
        "organizations.Organization",
        on_delete=models.CASCADE,
        related_name="%(app_label)s_%(class)ss",
    )

    # Strict default manager prevents accidental cross-tenant leakage.
    objects = OrganizationScopedManager()
    all_objects = models.Manager()

    class Meta:
        abstract = True
