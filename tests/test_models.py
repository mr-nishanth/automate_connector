import pytest
from pydantic import ValidationError

from automate_connector.reynolds.models import VehicleRecord

VIN = "1HGCM82633A004352"


def test_parses_contract_fields():
    rec = VehicleRecord.model_validate(
        {"vin": VIN, "make": "Honda", "model": "Accord", "year": 2003}
    )
    assert rec.vin == VIN
    assert rec.make == "Honda"
    assert rec.model == "Accord"
    assert rec.year == 2003
    assert isinstance(rec.year, int)


def test_field_names_are_exact():
    assert set(VehicleRecord.model_fields) == {"vin", "make", "model", "year"}


@pytest.mark.parametrize("missing", ["vin", "make", "model", "year"])
def test_rejects_missing_fields(missing):
    data = {"vin": VIN, "make": "Honda", "model": "Accord", "year": 2003}
    del data[missing]
    with pytest.raises(ValidationError):
        VehicleRecord.model_validate(data)


def test_rejects_non_integer_year():
    with pytest.raises(ValidationError):
        VehicleRecord.model_validate(
            {"vin": VIN, "make": "Honda", "model": "Accord", "year": "2003x"}
        )


def _record_with_vin(vin):
    return VehicleRecord.model_validate(
        {"vin": vin, "make": "Honda", "model": "Accord", "year": 2003}
    )


def test_valid_17_char_vin_is_accepted_and_preserved():
    assert _record_with_vin(VIN).vin == VIN


@pytest.mark.parametrize(
    "vin",
    [
        "1HGCM82633A00435",  # 16 chars
        "1HGCM82633A0043521",  # 18 chars
    ],
)
def test_vin_length_must_be_exactly_17(vin):
    with pytest.raises(ValidationError):
        _record_with_vin(vin)


def test_lowercase_vin_is_rejected_not_uppercased():
    with pytest.raises(ValidationError):
        _record_with_vin("1hgcm82633a004352")


@pytest.mark.parametrize(
    "vin",
    [
        "I" + VIN[1:],
        VIN[:5] + "O" + VIN[6:],
        VIN[:-1] + "Q",
    ],
)
def test_vin_with_i_o_or_q_is_rejected(vin):
    with pytest.raises(ValidationError):
        _record_with_vin(vin)


@pytest.mark.parametrize(
    "vin",
    [
        "1HGCM82633A-04352",  # hyphen
        "1HGCM82633A0043*2",  # asterisk
        "1HGCM82633A00 352",  # embedded space
        VIN[:-1] + "\n",  # trailing newline
        "\n" + VIN[1:],  # leading newline
    ],
)
def test_vin_with_special_characters_is_rejected(vin):
    with pytest.raises(ValidationError):
        _record_with_vin(vin)


@pytest.mark.parametrize("vin", ["", " " * 17])
def test_empty_or_whitespace_vin_is_rejected(vin):
    with pytest.raises(ValidationError):
        _record_with_vin(vin)
