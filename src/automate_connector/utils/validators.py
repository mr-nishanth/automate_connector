"""Email address validation utilities (standard library only)."""

import re

# Pragmatic pattern: local part of dot-separated atoms made of common
# RFC 5322 atom characters, and a domain of dot-separated labels ending in an
# alphabetic TLD of at least two characters. Quoted local parts and
# IP-literal domains are deliberately not supported.
_EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r"@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,}$"
)


def is_valid_email(email: str) -> bool:
    """Return True if ``email`` has a syntactically valid address format.

    Matching is case-insensitive in the sense that uppercase and lowercase
    letters are both accepted.

    Returns False for malformed addresses, such as a missing local part,
    a missing ``@``, a missing domain, a missing top-level domain, invalid
    characters, whitespace inside the address, or leading, trailing or
    consecutive dots in the local part.

    Raises:
        ValueError: If ``email`` is not a ``str``, or is empty or
            whitespace-only.
    """
    if not isinstance(email, str):
        raise ValueError(
            f"email must be a str, got {type(email).__name__}"
        )
    if not email.strip():
        raise ValueError("email must not be empty")
    return _EMAIL_PATTERN.fullmatch(email) is not None
