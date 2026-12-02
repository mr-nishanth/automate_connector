"""Text processing helpers."""


def is_palindrome(text: str) -> bool:
    """Return True if ``text`` reads the same forward and backward.

    Space characters are ignored and letter casing is disregarded.
    Raises ValueError for non-string input or input that is empty once
    spaces are removed.
    """
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    normalized = text.replace(" ", "").casefold()
    if not normalized:
        raise ValueError("text must not be empty")
    return normalized == normalized[::-1]
