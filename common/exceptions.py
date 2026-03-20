class DomainError(Exception):
    """Base class for domain-level business exceptions."""


class TenantResolutionError(DomainError):
    """Raised when tenant context cannot be resolved."""
