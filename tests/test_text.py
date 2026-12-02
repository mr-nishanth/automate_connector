import pytest

from automate_connector.utils.text import is_palindrome


@pytest.mark.parametrize("text", ["racecar", "abba", "a"])
def test_valid_palindrome_returns_true(text):
    assert is_palindrome(text) is True


@pytest.mark.parametrize("text", ["hello", "abc"])
def test_non_palindrome_returns_false(text):
    assert is_palindrome(text) is False


@pytest.mark.parametrize(
    "text, expected",
    [("RaceCar", True), ("AbBc", False)],
)
def test_mixed_case_is_handled(text, expected):
    assert is_palindrome(text) is expected


@pytest.mark.parametrize(
    "text, expected",
    [("never odd or even", True), ("hello world", False), ("a b a", True)],
)
def test_spaces_are_ignored(text, expected):
    assert is_palindrome(text) is expected


@pytest.mark.parametrize("text", ["", "   "])
def test_empty_input_raises(text):
    with pytest.raises(ValueError):
        is_palindrome(text)


@pytest.mark.parametrize("value", [None, 123, b"abba", ["a", "a"]])
def test_non_string_input_raises(value):
    with pytest.raises(ValueError):
        is_palindrome(value)
