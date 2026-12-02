import pytest

from automate_connector.utils.text import count_words


def test_single_word():
    assert count_words("hello") == 1


def test_multiple_words():
    assert count_words("one two three") == 3


def test_multiple_spaces():
    assert count_words("a    b") == 2
    assert count_words("  leading and trailing  ") == 3


def test_newlines_and_tabs():
    assert count_words("a\nb\tc") == 3
    assert count_words("line one\n\nline two\r\n") == 4


def test_whitespace_only_returns_zero():
    assert count_words("   \n\t ") == 0


def test_empty_string_raises():
    with pytest.raises(ValueError):
        count_words("")


@pytest.mark.parametrize("value", [None, 42, b"bytes", ["a"]])
def test_invalid_types_raise(value):
    with pytest.raises(ValueError):
        count_words(value)
