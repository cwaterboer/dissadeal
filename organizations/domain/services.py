from django.contrib.auth import get_user_model
from django.db import transaction

from organizations.models.invitation import Invitation
from organizations.models.membership import Membership


@transaction.atomic
def create_invitation(*, organization, invited_by, email: str, role: str) -> Invitation:
	return Invitation.objects.create(
		organization=organization,
		invited_by=invited_by,
		email=email.lower(),
		role=role,
	)


@transaction.atomic
def accept_invitation(*, token: str, user=None):
	invitation = Invitation.objects.select_for_update().get(token=token, status=Invitation.Status.PENDING)

	if user is None:
		user_model = get_user_model()
		user, _ = user_model.objects.get_or_create(
			email=invitation.email,
			defaults={"username": invitation.email.split("@")[0]},
		)

	Membership.objects.update_or_create(
		organization=invitation.organization,
		user=user,
		defaults={"role": invitation.role},
	)
	invitation.status = Invitation.Status.ACCEPTED
	invitation.save(update_fields=["status", "updated_at"])
	return invitation, user
