"""Phone number formatting utilities (standard library only)."""

_ASCII_DIGITS = frozenset("0123456789")
_PHONE_LENGTH = 10


def format_phone_number(phone: str) -> str:
    """Format a 10-digit phone number as ``123-456-7890``.

    The input must be a string of exactly 10 ASCII digits. No separators,
    whitespace or other characters are stripped; any other input raises
    ``ValueError``.
    """
    if not isinstance(phone, str):
        raise ValueError("phone number must be a string of 10 digits")
    if len(phone) != _PHONE_LENGTH:
        raise ValueError(
            f"phone number must contain exactly {_PHONE_LENGTH} digits, "
            f"got {len(phone)} characters"
        )
    if not all(ch in _ASCII_DIGITS for ch in phone):
        raise ValueError("phone number must contain only ASCII digits 0-9")
    return f"{phone[0:3]}-{phone[3:6]}-{phone[6:10]}"
