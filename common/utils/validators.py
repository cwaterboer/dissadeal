from django.core.exceptions import ValidationError


def validate_non_empty(value: str) -> str:
    if not value or not value.strip():
        raise ValidationError("Value cannot be empty.")
    return value
