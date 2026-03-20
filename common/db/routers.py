class DefaultRouter:
    """Placeholder for future read/write database routing rules."""

    def db_for_read(self, model, **hints):
        return None

    def db_for_write(self, model, **hints):
        return None
