"""Typed models matching the reynolds-connector API contract."""

import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

FIRST_AUTOMOBILE_YEAR = 1886


class VehicleRecord(BaseModel):
    """Vehicle record returned by GET /vehicles/{vin}."""

    model_config = ConfigDict(extra="ignore")

    vin: str = Field(min_length=17, max_length=17, pattern=r"^[A-Z0-9]{17}$")
    make: str
    model: str
    year: int = Field(ge=FIRST_AUTOMOBILE_YEAR)

    @field_validator("year", mode="after")
    @classmethod
    def _year_not_in_future(cls, value: int) -> int:
        # Evaluated at validation time so the bound tracks the calendar.
        current_year = datetime.date.today().year
        if value > current_year:
            raise ValueError(
                f"year must not be later than the current year ({current_year})"
            )
        return value
