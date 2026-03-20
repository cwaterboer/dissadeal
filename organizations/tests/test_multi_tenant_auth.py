import pytest
from django.contrib.auth import get_user_model

from analytics.models.metric_event import MetricEvent
from common.middleware.tenant_context import set_current_org_id
from organizations.domain.services import accept_invitation, create_invitation
from organizations.models.membership import Membership
from organizations.models.organization import Organization


@pytest.mark.django_db
def test_membership_links_user_and_organization():
    user = get_user_model().objects.create_user(username="alice", email="alice@example.com", password="x")
    organization = Organization.all_objects.create(name="Org A", slug="org-a")
    membership = Membership.objects.create(
        organization=organization,
        user=user,
        role=Membership.Role.ADMIN,
    )

    assert membership.organization == organization
    assert membership.user == user
    assert user.memberships.filter(organization=organization).exists()


@pytest.mark.django_db
def test_role_permissions_hierarchy():
    user = get_user_model().objects.create_user(username="bob", email="bob@example.com", password="x")
    organization = Organization.all_objects.create(name="Org B", slug="org-b")
    membership = Membership.objects.create(
        organization=organization,
        user=user,
        role=Membership.Role.MEMBER,
    )

    assert membership.has_at_least_role(Membership.Role.VIEWER)
    assert membership.has_at_least_role(Membership.Role.MEMBER)
    assert not membership.has_at_least_role(Membership.Role.ADMIN)


@pytest.mark.django_db
def test_tenant_scoping_filters_queries_by_context_organization():
    user = get_user_model().objects.create_user(username="carol", email="carol@example.com", password="x")
    org_a = Organization.all_objects.create(name="Org C", slug="org-c")
    org_b = Organization.all_objects.create(name="Org D", slug="org-d")
    Membership.objects.create(organization=org_a, user=user, role=Membership.Role.ADMIN)
    Membership.objects.create(organization=org_b, user=user, role=Membership.Role.ADMIN)

    MetricEvent.all_objects.create(organization=org_a, name="event-a", payload={})
    MetricEvent.all_objects.create(organization=org_b, name="event-b", payload={})

    set_current_org_id(org_a.id)
    try:
        names = list(MetricEvent.objects.values_list("name", flat=True))
    finally:
        set_current_org_id(None)

    assert names == ["event-a"]


@pytest.mark.django_db
def test_tenant_scoping_enforcement_without_context_returns_empty_queryset():
    organization = Organization.all_objects.create(name="Org E", slug="org-e")
    MetricEvent.all_objects.create(organization=organization, name="event-e", payload={})

    set_current_org_id(None)
    assert MetricEvent.objects.count() == 0


@pytest.mark.django_db
def test_user_cannot_access_other_organization_role():
    user = get_user_model().objects.create_user(username="dave", email="dave@example.com", password="x")
    org_a = Organization.all_objects.create(name="Org F", slug="org-f")
    org_b = Organization.all_objects.create(name="Org G", slug="org-g")
    Membership.objects.create(organization=org_a, user=user, role=Membership.Role.ADMIN)

    assert user.has_org_role(org_a, Membership.Role.MEMBER)
    assert not user.has_org_role(org_b, Membership.Role.VIEWER)


@pytest.mark.django_db
def test_invitation_flow_creates_membership_on_accept():
    inviter = get_user_model().objects.create_user(username="erin", email="erin@example.com", password="x")
    organization = Organization.all_objects.create(name="Org H", slug="org-h")

    invitation = create_invitation(
        organization=organization,
        invited_by=inviter,
        email="newuser@example.com",
        role=Membership.Role.VIEWER,
    )

    accepted_invitation, user = accept_invitation(token=invitation.token)

    assert accepted_invitation.status == "accepted"
    assert Membership.objects.filter(
        organization=organization,
        user=user,
        role=Membership.Role.VIEWER,
    ).exists()


@pytest.mark.django_db
def test_user_onboarding_signal_creates_default_organization_and_admin_membership():
    user = get_user_model().objects.create_user(username="frank", email="frank@example.com", password="x")

    membership = Membership.objects.filter(user=user).first()
    assert membership is not None
    assert membership.role == Membership.Role.ADMIN
    assert membership.organization is not None
