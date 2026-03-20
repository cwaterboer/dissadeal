from django.utils.deprecation import MiddlewareMixin

from common.constants import ORGANIZATION_ID_HEADER


class CurrentOrganizationMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.organization = None
        request.membership = None
        org_id = request.headers.get(ORGANIZATION_ID_HEADER)
        if not org_id:
            return
        from organizations.models.organization import Organization
        from organizations.models.membership import Membership

        try:
            organization = Organization.all_objects.filter(id=org_id).first()
            if organization is None:
                return

            user = getattr(request, "user", None)
            if not user or not user.is_authenticated:
                return

            membership = Membership.objects.filter(organization=organization, user=user).first()
            if membership is None:
                return

            request.organization = organization
            request.membership = membership
        except (TypeError, ValueError):
            request.organization = None
