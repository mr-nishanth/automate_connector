"""Text helper utilities."""


def to_uppercase(text: str) -> str:
    """Return ``text`` converted to uppercase.

    Raises ``ValueError`` if ``text`` is not a string or is an empty string.
    Numbers and special characters are preserved unchanged.
    """
    if not isinstance(text, str):
        raise ValueError(f"text must be a str, got {type(text).__name__}")
    if len(text) == 0:
        raise ValueError("text must not be empty")
    return text.upper()
