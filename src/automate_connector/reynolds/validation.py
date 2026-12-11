"""Shared VIN validation rule for the Reynolds connector."""

import re

VIN_PATTERN = r"[A-Z0-9]{17}"

_VIN_RE = re.compile(VIN_PATTERN)


def is_valid_vin(vin: str) -> bool:
    """Return True only for exactly 17 characters of A-Z and 0-9.

    Uses fullmatch so a trailing newline is rejected.
    """
    return isinstance(vin, str) and _VIN_RE.fullmatch(vin) is not None
