from contextvars import ContextVar

_org_id_ctx: ContextVar[int | None] = ContextVar("org_id", default=None)


def get_current_org_id() -> int | None:
    return _org_id_ctx.get()


def set_current_org_id(org_id: int | None) -> None:
    _org_id_ctx.set(org_id)
