"""
Email validation with a simple regex.
Note: This is a pragmatic check, not full RFC validation.
"""

import re
from typing import Pattern

EMAIL_REGEX: Pattern[str] = re.compile(
    r"^[a-z0-9]+([._+-][a-z0-9]+)*@[a-z0-9-]+(\.[a-z]{2,})+$",
    re.IGNORECASE,
)


def is_valid_email(email: str) -> bool:
    """Return True if the email matches a simple pattern."""
    return bool(EMAIL_REGEX.fullmatch(email))


def validate_emails(emails: list[str]) -> dict[str, bool]:
    """Validate a list of emails and return results."""
    return {email: is_valid_email(email) for email in emails}


def _run_basic_tests() -> None:
    valid_samples = [
        "ana@email.com",
        "john.doe@mail.co",
        "user_name+tag@sub.domain.org",
    ]
    invalid_samples = [
        "no-at-symbol.com",
        "bad@domain",
        "bad@@domain.com",
        "spaces are@bad.com",
    ]

    for email in valid_samples:
        assert is_valid_email(email), f"Expected valid: {email}"
    for email in invalid_samples:
        assert not is_valid_email(email), f"Expected invalid: {email}"


if __name__ == "__main__":
    _run_basic_tests()

    sample_list = [
        "ana@email.com",
        "bad@@domain.com",
        "user.name@sub.domain.org",
    ]
    results = validate_emails(sample_list)
    print("Validation results:", results)
