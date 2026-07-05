"""Tests for collection utility functions."""

import pytest

from src.utils.collection_helpers import chunk, flatten, group_by, partition, unique


class TestFlatten:
    def test_nested_list(self):
        assert flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4]

    def test_deeply_nested(self):
        assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]

    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([[1, "a"], [2, "b"]]) == [1, "a", 2, "b"]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_invalid_size_raises(self):
        with pytest.raises(ValueError, match="at least 1"):
            chunk([1, 2], 0)


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty_list(self):
        assert unique([]) == []

    def test_all_same(self):
        assert unique([5, 5, 5]) == [5]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey"], 5: ["hello"]}

    def test_group_by_first_char(self):
        result = group_by(["apple", "avocado", "banana"], lambda x: x[0])
        assert result == {"a": ["apple", "avocado"], "b": ["banana"]}

    def test_empty_list(self):
        assert group_by([], len) == {}


class TestPartition:
    def test_partition_even_odd(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_matching(self):
        matching, non = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert matching == [2, 4, 6]
        assert non == []

    def test_none_matching(self):
        matching, non = partition([1, 3, 5], lambda x: x % 2 == 0)
        assert matching == []
        assert non == [1, 3, 5]

    def test_empty_list(self):
        matching, non = partition([], lambda x: True)
        assert matching == []
        assert non == []
