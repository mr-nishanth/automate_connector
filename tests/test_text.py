import pytest

from automate_connector.utils.text import to_uppercase


def test_lowercase_input():
    assert to_uppercase("hello") == "HELLO"


def test_mixed_case_input():
    assert to_uppercase("HeLLo WoRld") == "HELLO WORLD"


def test_numbers_and_special_characters_preserved():
    assert to_uppercase("abc-123_!@#") == "ABC-123_!@#"


def test_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        to_uppercase("")


@pytest.mark.parametrize("value", [None, 123, 1.5, b"abc", ["abc"], {"a": 1}])
def test_non_string_inputs_raise_value_error(value):
    with pytest.raises(ValueError):
        to_uppercase(value)
