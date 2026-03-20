from django.utils.deprecation import MiddlewareMixin

from common.middleware.tenant_context import set_current_org_id


class AuditContextMiddleware(MiddlewareMixin):
    def process_request(self, request):
        org = getattr(request, "organization", None)
        set_current_org_id(getattr(org, "id", None))

    def process_response(self, request, response):
        set_current_org_id(None)
        return response
