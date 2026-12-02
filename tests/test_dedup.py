from automate_connector.reynolds.dedup import (
    ConflictDetail,
    DeduplicationResult,
    deduplicate_vehicles,
)
from automate_connector.reynolds.models import VehicleRecord

VIN_A = "1HGCM82633A004352"
VIN_B = "JH4KA8260MC000001"
VIN_C = "WBAPH7C52BE123456"


def rec(vin=VIN_A, make="Honda", model="Accord", year=2003):
    return VehicleRecord(vin=vin, make=make, model=model, year=year)


def test_empty_input_returns_empty_result():
    result = deduplicate_vehicles([])
    assert result == DeduplicationResult()
    assert result.unique_records == ()
    assert result.exact_duplicates == ()
    assert result.conflicting_duplicates == ()
    assert result.conflicts == ()


def test_unique_records_preserved_in_input_order():
    a, b, c = rec(VIN_A), rec(VIN_B, make="Toyota"), rec(VIN_C, make="BMW")
    result = deduplicate_vehicles([a, b, c])
    assert result.unique_records == (a, b, c)
    assert result.exact_duplicates == ()
    assert result.conflicting_duplicates == ()
    assert result.conflicts == ()


def test_exact_duplicate_detected():
    a = rec()
    dup = rec()
    result = deduplicate_vehicles([a, dup])
    assert result.unique_records == (a,)
    assert result.exact_duplicates == (dup,)
    assert result.conflicting_duplicates == ()
    assert result.conflicts == ()


def test_conflicting_duplicate_reports_field_names_and_values():
    a = rec(make="Honda", model="Accord", year=2003)
    dup = rec(make="Honda", model="Civic", year=2004)
    result = deduplicate_vehicles([a, dup])
    assert result.unique_records == (a,)
    assert result.exact_duplicates == ()
    assert len(result.conflicting_duplicates) == 1
    entry = result.conflicting_duplicates[0]
    assert entry.canonical == a
    assert entry.duplicate == dup
    assert [c.field for c in entry.conflicts] == ["model", "year"]
    assert entry.conflicts[0] == ConflictDetail(
        vin=VIN_A, field="model", canonical_value="Accord", duplicate_value="Civic"
    )
    assert entry.conflicts[1] == ConflictDetail(
        vin=VIN_A, field="year", canonical_value=2003, duplicate_value=2004
    )
    assert result.conflicts == entry.conflicts


def test_vin_is_never_reported_as_conflict():
    result = deduplicate_vehicles([rec(), rec(make="Ford")])
    assert all(c.field != "vin" for c in result.conflicts)


def test_multiple_duplicates_same_vin_first_kept_others_in_input_order():
    first = rec(make="Honda")
    exact = rec(make="Honda")
    conflict_1 = rec(make="Ford")
    conflict_2 = rec(make="Kia", year=1999)
    result = deduplicate_vehicles([first, exact, conflict_1, conflict_2])
    assert result.unique_records == (first,)
    assert result.exact_duplicates == (exact,)
    assert [d.duplicate for d in result.conflicting_duplicates] == [
        conflict_1,
        conflict_2,
    ]
    assert all(d.canonical is first for d in result.conflicting_duplicates)
    assert [c.duplicate_value for c in result.conflicts] == ["Ford", "Kia", 1999]


def test_first_occurrence_is_canonical_even_when_later_differs():
    first = rec(make="Honda")
    later = rec(make="Toyota")
    result = deduplicate_vehicles([first, later])
    assert result.unique_records == (first,)
    assert result.unique_records[0].make == "Honda"


def test_output_order_follows_first_occurrence_of_vins():
    a = rec(VIN_A)
    b = rec(VIN_B, make="Toyota")
    a_dup = rec(VIN_A)
    c = rec(VIN_C, make="BMW")
    b_dup = rec(VIN_B, make="Lexus")
    result = deduplicate_vehicles([a, b, a_dup, c, b_dup])
    assert result.unique_records == (a, b, c)
    assert result.exact_duplicates == (a_dup,)
    assert [d.duplicate for d in result.conflicting_duplicates] == [b_dup]


def test_deterministic_across_repeated_runs():
    records = [
        rec(VIN_A),
        rec(VIN_B, make="Toyota"),
        rec(VIN_A, make="Ford"),
        rec(VIN_B, make="Toyota"),
        rec(VIN_C, make="BMW"),
    ]
    first_run = deduplicate_vehicles(records)
    for _ in range(3):
        assert deduplicate_vehicles(records) == first_run


def test_optional_like_empty_string_differences_are_conflicts():
    # VehicleRecord has no optional fields; an empty string is an explicit value.
    filled = rec(make="Honda")
    empty = rec(make="")
    result = deduplicate_vehicles([filled, empty])
    assert result.exact_duplicates == ()
    assert len(result.conflicting_duplicates) == 1
    assert [c.field for c in result.conflicts] == ["make"]
    assert result.conflicts[0].canonical_value == "Honda"
    assert result.conflicts[0].duplicate_value == ""


def test_empty_string_vs_empty_string_is_exact_duplicate():
    a = rec(make="")
    dup = rec(make="")
    result = deduplicate_vehicles([a, dup])
    assert result.exact_duplicates == (dup,)
    assert result.conflicting_duplicates == ()


def test_vin_format_preserved_and_not_normalized():
    # Distinct VIN strings never group together; each keeps its original value.
    a = rec(VIN_A)
    b = rec(VIN_B)
    result = deduplicate_vehicles([a, b])
    assert [r.vin for r in result.unique_records] == [VIN_A, VIN_B]


def test_input_list_and_records_are_not_mutated():
    records = [
        rec(VIN_A, make="Honda"),
        rec(VIN_A, make="Ford"),
        rec(VIN_B),
        rec(VIN_A, make="Honda"),
    ]
    snapshot_dumps = [r.model_dump() for r in records]
    snapshot_list = list(records)
    ids_before = [id(r) for r in records]

    deduplicate_vehicles(records)

    assert records == snapshot_list
    assert [r.model_dump() for r in records] == snapshot_dumps
    assert [id(r) for r in records] == ids_before


def test_accepts_iterable_generator():
    a = rec()
    result = deduplicate_vehicles(r for r in [a, rec()])
    assert result.unique_records == (a,)
    assert len(result.exact_duplicates) == 1
