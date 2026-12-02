"""VIN-based deduplication and conflict detection for VehicleRecord objects.

The VIN is the primary identifier: records with identical VIN strings refer to
the same vehicle. The first occurrence of each VIN is kept as the canonical
record. Later records with the same VIN are classified as exact duplicates
(all fields equal) or conflicting duplicates (at least one field differs).
Inputs are never mutated.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import Any

from automate_connector.reynolds.models import VehicleRecord


@dataclass(frozen=True)
class ConflictDetail:
    """A single field-level difference between two records sharing a VIN."""

    vin: str
    field: str
    canonical_value: Any
    duplicate_value: Any


@dataclass(frozen=True)
class ConflictingDuplicate:
    """A later record whose VIN matches a canonical record but differs in fields."""

    canonical: VehicleRecord
    duplicate: VehicleRecord
    conflicts: tuple[ConflictDetail, ...]


@dataclass(frozen=True)
class DeduplicationResult:
    """Structured outcome of deduplicating a collection of vehicle records.

    unique_records: the first occurrence of each VIN, in first-occurrence order.
    exact_duplicates: later records identical to their canonical record, in input order.
    conflicting_duplicates: later records differing from their canonical record, in input order.
    conflicts: conflict details for each conflicting duplicate, in input order.
    """

    unique_records: tuple[VehicleRecord, ...] = ()
    exact_duplicates: tuple[VehicleRecord, ...] = ()
    conflicting_duplicates: tuple[ConflictingDuplicate, ...] = ()
    conflicts: tuple[ConflictDetail, ...] = field(default=())


def _compare_fields() -> tuple[str, ...]:
    return tuple(VehicleRecord.model_fields)


def _conflicts_between(
    canonical: VehicleRecord, duplicate: VehicleRecord
) -> tuple[ConflictDetail, ...]:
    left = canonical.model_dump()
    right = duplicate.model_dump()
    details: list[ConflictDetail] = []
    for name in _compare_fields():
        if name == "vin":
            continue  # equal by construction (grouping key)
        if left[name] != right[name]:
            details.append(
                ConflictDetail(
                    vin=canonical.vin,
                    field=name,
                    canonical_value=left[name],
                    duplicate_value=right[name],
                )
            )
    return tuple(details)


def deduplicate_vehicles(records: Iterable[VehicleRecord]) -> DeduplicationResult:
    """Deduplicate vehicle records by exact VIN string.

    Deterministic: unique records follow first-occurrence VIN order; duplicates
    follow input order. Input records are not modified.
    """
    canonical_by_vin: dict[str, VehicleRecord] = {}
    unique: list[VehicleRecord] = []
    exact: list[VehicleRecord] = []
    conflicting: list[ConflictingDuplicate] = []
    conflicts: list[ConflictDetail] = []

    for record in records:
        canonical = canonical_by_vin.get(record.vin)
        if canonical is None:
            canonical_by_vin[record.vin] = record
            unique.append(record)
            continue
        details = _conflicts_between(canonical, record)
        if details:
            conflicting.append(
                ConflictingDuplicate(
                    canonical=canonical, duplicate=record, conflicts=details
                )
            )
            conflicts.extend(details)
        else:
            exact.append(record)

    return DeduplicationResult(
        unique_records=tuple(unique),
        exact_duplicates=tuple(exact),
        conflicting_duplicates=tuple(conflicting),
        conflicts=tuple(conflicts),
    )
