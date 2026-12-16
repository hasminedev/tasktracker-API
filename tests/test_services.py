import pytest

from app.services import ValidationError, validate_title


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("Buy milk", "Buy milk"),
        (" padded ", "padded"),
        ("a" * 120, "a" * 120),
        ("\tHello\n", "Hello"),
    ],
)
def test_validate_title_accepts_valid_titles(raw, expected):
    assert validate_title(raw) == expected


@pytest.mark.parametrize(
    "raw, message",
    [
        (None, "title is required"),
        ("", "title must not be blank"),
        ("   ", "title must not be blank"),
        (42, "title must be a string"),
        ("a" * 121, "title longer than 120 chars"),
        ("\t\n", "title must not be blank"),
    ],
)
def test_validate_title_rejects_invalid_titles(raw, message):
    with pytest.raises(ValidationError, match=message):
        validate_title(raw)
