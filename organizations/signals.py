from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.text import slugify

from organizations.models.membership import Membership
from organizations.models.organization import Organization


@receiver(post_save, sender=get_user_model())
def onboard_user_to_default_organization(sender, instance, created, **kwargs):
    if not created:
        return

    username = instance.username or f"user-{instance.pk}"
    base_slug = slugify(username) or f"user-{instance.pk}"
    slug = base_slug
    counter = 1
    while Organization.all_objects.filter(slug=slug).exists():
        counter += 1
        slug = f"{base_slug}-{counter}"

    organization = Organization.all_objects.create(name=f"{username}'s Organization", slug=slug)
    Membership.objects.create(
        organization=organization,
        user=instance,
        role=Membership.Role.ADMIN,
    )
