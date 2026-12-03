import pytest

from automate_connector.utils.phone import format_phone_number


def test_formats_valid_number():
    assert format_phone_number("1234567890") == "123-456-7890"


def test_preserves_leading_zeros():
    assert format_phone_number("0001112222") == "000-111-2222"


@pytest.mark.parametrize("value", ["123456789", "12345678901", "1", "123456789012345"])
def test_rejects_invalid_length(value):
    with pytest.raises(ValueError):
        format_phone_number(value)


@pytest.mark.parametrize("value", ["abcdefghij", "123abc4567", "12345678a0"])
def test_rejects_alphabetic_input(value):
    with pytest.raises(ValueError):
        format_phone_number(value)


@pytest.mark.parametrize(
    "value",
    [
        "(123) 456-7890",
        "123-456-7890",
        "123.456.7890",
        "+1234567890",
        "123 456 7890",
        "123456789\u0660",  # Arabic-Indic digit zero: not ASCII
    ],
)
def test_rejects_special_characters(value):
    with pytest.raises(ValueError):
        format_phone_number(value)


@pytest.mark.parametrize("value", ["", "          "])
def test_rejects_empty_input(value):
    with pytest.raises(ValueError):
        format_phone_number(value)


def test_rejects_non_string_input():
    with pytest.raises(ValueError):
        format_phone_number(1234567890)  # type: ignore[arg-type]
