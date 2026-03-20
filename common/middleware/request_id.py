from contextvars import ContextVar
from uuid import uuid4

from django.utils.deprecation import MiddlewareMixin

from common.constants import REQUEST_ID_HEADER

_request_id_ctx: ContextVar[str] = ContextVar("request_id", default="")


def get_request_id() -> str:
    return _request_id_ctx.get()


class RequestIDMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request_id = request.headers.get(REQUEST_ID_HEADER, str(uuid4()))
        _request_id_ctx.set(request_id)
        request.request_id = request_id

    def process_response(self, request, response):
        request_id = getattr(request, "request_id", "")
        if request_id:
            response[REQUEST_ID_HEADER] = request_id
        return response
