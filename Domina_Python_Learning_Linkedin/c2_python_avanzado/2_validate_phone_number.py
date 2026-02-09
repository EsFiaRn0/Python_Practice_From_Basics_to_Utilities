"""
Phone number validation using phonenumbers.

Requires: pip install phonenumbers
"""

from typing import Optional

import phonenumbers


def is_valid_phone(number: str, region: Optional[str] = None) -> bool:
    """Return True if the phone number is valid for the given region."""
    try:
        parsed = phonenumbers.parse(number, region)
        return phonenumbers.is_valid_number(parsed)
    except phonenumbers.NumberParseException:
        return False


def format_international(number: str, region: Optional[str] = None) -> str:
    """Return the number formatted in international format if valid."""
    parsed = phonenumbers.parse(number, region)
    return phonenumbers.format_number(
        parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL
    )


if __name__ == "__main__":
    samples = [
        ("+57 300 100 2030", None),  # Colombia (E.164)
        ("+1 415 555 2671", None),   # US (E.164)
        ("(415) 555-2671", "US"),    # US local format
        ("+52 55 1234 5678", None),  # Mexico (E.164)
        ("55 1234 5678", "MX"),      # Mexico local format
        ("+54 11 2345 6789", None),  # Argentina (E.164)
        ("11 2345 6789", "AR"),      # Argentina local format
        ("+56 9 1234 5678", None),   # Chile (E.164)
        ("9 1234 5678", "CL"),       # Chile local format
        ("+1 809 555 1234", None),   # Dominican Rep. (E.164)
        ("809 555 1234", "DO"),      # Dominican Rep. local format
        ("+1 876 555 1234", None),   # Jamaica (E.164)
        ("876 555 1234", "JM"),      # Jamaica local format
        ("+44 20 7946 0958", None),  # UK (E.164)
        ("020 7946 0958", "GB"),     # UK local format
        ("12345", None),             # Invalid
    ]

    for number, region in samples:
        valid = is_valid_phone(number, region)
        print(f"Number: {number} | Region: {region} | Valid: {valid}")
        if valid:
            print("International:", format_international(number, region))
