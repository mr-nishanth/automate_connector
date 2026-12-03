"""Collection helpers using only the standard library."""

from typing import Any


def remove_duplicates(items: list) -> list:
    """Return a new list with duplicate values removed.

    The first occurrence of each value is kept and the original order is
    preserved. The input list is only read, never modified.

    Equality follows Python semantics, so values that compare equal are
    duplicates: ``1``, ``1.0`` and ``True`` are treated as the same value and
    the first one seen is kept.

    Hashable items are tracked in a set (O(n)). Unhashable items (for example
    lists or dicts) fall back to an equality check against the items already
    kept (O(n^2) for those items).
    """
    result: list[Any] = []
    seen_hashable: set[Any] = set()
    seen_unhashable: list[Any] = []

    for item in items:
        try:
            if item in seen_hashable:
                continue
            seen_hashable.add(item)
        except TypeError:
            if item in seen_unhashable:
                continue
            seen_unhashable.append(item)
        result.append(item)

    return result
