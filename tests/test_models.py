import datetime

import pytest
from pydantic import ValidationError

from automate_connector.reynolds import models as models_module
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


def _record_with_year(year):
    return VehicleRecord.model_validate(
        {"vin": VIN, "make": "Honda", "model": "Accord", "year": year}
    )


@pytest.mark.parametrize(
    "year",
    [1886, 1965, datetime.date.today().year],
)
def test_accepts_valid_years(year):
    assert _record_with_year(year).year == year


@pytest.mark.parametrize(
    "year",
    [1885, 0, -1, -2003, datetime.date.today().year + 1, 9999],
)
def test_rejects_out_of_range_years(year):
    with pytest.raises(ValidationError):
        _record_with_year(year)


@pytest.mark.parametrize("year", ["abc", None, 2003.5, ""])
def test_rejects_invalid_year_values(year):
    with pytest.raises(ValidationError):
        _record_with_year(year)


def test_future_year_boundary_follows_current_year(monkeypatch):
    class FrozenDate(datetime.date):
        @classmethod
        def today(cls):
            return cls(2030, 6, 1)

    monkeypatch.setattr(models_module.datetime, "date", FrozenDate)
    assert _record_with_year(2030).year == 2030
    with pytest.raises(ValidationError):
        _record_with_year(2031)
