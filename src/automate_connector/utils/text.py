"""Text processing helpers."""


def count_words(text: str) -> int:
    """Return the number of words in ``text``.

    Words are separated by any run of whitespace, including spaces, tabs and
    newlines. Whitespace-only input returns 0.

    Raises:
        ValueError: if ``text`` is not a ``str`` or is an empty string.
    """
    if not isinstance(text, str):
        raise ValueError("count_words expects a str")
    if len(text) == 0:
        raise ValueError("count_words does not accept empty input")
    return len(text.split())
