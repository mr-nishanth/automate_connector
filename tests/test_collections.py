import copy

from automate_connector.utils.collections import remove_duplicates


def test_removes_duplicate_strings_preserving_first_occurrence():
    assert remove_duplicates(["b", "a", "b", "c", "a"]) == ["b", "a", "c"]


def test_removes_duplicate_numbers_preserving_first_occurrence():
    assert remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_unique_values_are_unchanged():
    assert remove_duplicates([1, 2, 3]) == [1, 2, 3]


def test_empty_list_returns_empty_list():
    assert remove_duplicates([]) == []


def test_returns_new_list_object_for_unique_input():
    original = [1, 2, 3]
    result = remove_duplicates(original)
    assert result == original
    assert result is not original


def test_mixed_data_types():
    assert remove_duplicates(["1", 1, "a", "a", 2.5, 2.5, 1]) == ["1", 1, "a", 2.5]


def test_numeric_equal_values_are_duplicates():
    # 1, 1.0 and True compare equal and hash equal, so they are duplicates.
    assert remove_duplicates([1, 1.0, True, 0, False, 0.0]) == [1, 0]


def test_unhashable_items_are_supported():
    assert remove_duplicates([[1], [2], [1], {"a": 1}, {"a": 1}]) == [
        [1],
        [2],
        {"a": 1},
    ]


def test_input_list_is_not_modified():
    original = ["b", "a", "b", 3, 3.0]
    snapshot = copy.deepcopy(original)
    identity = id(original)
    result = remove_duplicates(original)
    assert original == snapshot
    assert id(original) == identity
    assert len(original) == 5
    assert result == ["b", "a", 3]
    assert result is not original
