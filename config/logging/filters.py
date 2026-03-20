import logging

from common.middleware.request_id import get_request_id


class RequestContextFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = get_request_id()
        record.org_id = getattr(record, "org_id", None)
        record.user_id = getattr(record, "user_id", None)
        record.task_id = getattr(record, "task_id", None)
        return True
