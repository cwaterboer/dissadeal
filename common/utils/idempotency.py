from django.core.cache import cache


def register_idempotency_key(key: str, ttl_seconds: int = 3600) -> bool:
    return cache.add(f"idempotency:{key}", "1", timeout=ttl_seconds)
