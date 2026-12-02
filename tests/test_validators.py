"""Tests for the email validation utility."""

import pytest

from automate_connector.utils.validators import is_valid_email


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "first.last+tag@sub.example.co.uk",
        "UPPER@EXAMPLE.COM",
        "MixedCase.User@Example.Org",
    ],
)
def test_valid_email_returns_true(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",  # no @
        "user@@example.com",  # multiple @
        "a@b@example.com",  # multiple @
        "user@example",  # missing domain extension
        "user@",  # missing domain
        "@example.com",  # missing username
        "us er@example.com",  # space inside
        "user@exa mple.com",  # space inside domain
        ".user@example.com",  # leading dot
        "user.@example.com",  # trailing dot
        "us..er@example.com",  # consecutive dots
        "user@example..com",  # consecutive dots in domain
        "user@example.c",  # single-letter TLD
        "user@-example.com",  # label starts with hyphen
    ],
)
def test_invalid_email_returns_false(email):
    assert is_valid_email(email) is False


def test_missing_username_returns_false():
    assert is_valid_email("@example.com") is False


def test_missing_domain_returns_false():
    assert is_valid_email("user@") is False


def test_missing_domain_extension_returns_false():
    assert is_valid_email("user@example") is False


def test_uppercase_email_returns_true():
    assert is_valid_email("USER@EXAMPLE.COM") is True


@pytest.mark.parametrize("email", ["", "   ", "\t\n"])
def test_empty_input_raises_value_error(email):
    with pytest.raises(ValueError):
        is_valid_email(email)


@pytest.mark.parametrize(
    "value",
    [None, 123, b"user@example.com", ["user@example.com"]],
)
def test_invalid_input_type_raises_value_error(value):
    with pytest.raises(ValueError):
        is_valid_email(value)


def test_return_value_is_bool():
    assert isinstance(is_valid_email("user@example.com"), bool)
    assert isinstance(is_valid_email("not-an-email"), bool)
