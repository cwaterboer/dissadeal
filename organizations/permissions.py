from organizations.models.membership import Membership


def get_user_membership(user, organization):
    if not user or not getattr(user, "is_authenticated", False):
        return None
    return Membership.objects.filter(user=user, organization=organization).first()


def user_has_role(user, organization, minimum_role: str) -> bool:
    membership = get_user_membership(user, organization)
    if membership is None:
        return False
    return membership.has_at_least_role(minimum_role)
