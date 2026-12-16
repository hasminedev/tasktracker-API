"""Business rules of TaskTracker."""

MAX_TITLE_LENGTH = 120


class ValidationError(ValueError):
    """Raised when a title is invalid."""


def validate_title(raw: object) -> str:
    """Validate and clean a task title."""
    if raw is None:
        raise ValidationError("title is required")

    if not isinstance(raw, str):
        raise ValidationError("title must be a string")

    title = raw.strip()

    if not title:
        raise ValidationError("title must not be blank")

    if len(title) > MAX_TITLE_LENGTH:
        raise ValidationError(f"title longer than {MAX_TITLE_LENGTH} chars")

    return title
