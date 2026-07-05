"""Collection utility functions."""

from typing import Any, Callable, TypeVar

T = TypeVar("T")


def flatten(nested_list: list) -> list:
    """Flatten a nested list into a single-level list."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: list, size: int) -> list[list]:
    """Split a list into chunks of the given size.

    Raises:
        ValueError: If size is less than 1.
    """
    if size < 1:
        raise ValueError("Chunk size must be at least 1")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: list) -> list:
    """Return unique elements preserving order.

    Raises:
        TypeError: If any element is not hashable.
    """
    seen = set()
    result = []
    for item in lst:
        try:
            if item not in seen:
                seen.add(item)
                result.append(item)
        except TypeError:
            raise TypeError(
                f"Cannot determine uniqueness of unhashable type "
                f"{type(item).__name__}: {item!r}"
            )
    return result


def group_by(lst: list, key_func: Callable) -> dict:
    """Group list items by the result of key_func.

    Raises:
        TypeError: If key_func returns an unhashable value.
        ValueError: If key_func raises for any item.
    """
    result: dict[Any, list] = {}
    for item in lst:
        try:
            key = key_func(item)
        except Exception as e:
            raise ValueError(
                f"key_func raised {type(e).__name__} for item {item!r}: {e}"
            ) from e
        try:
            if key not in result:
                result[key] = []
        except TypeError:
            raise TypeError(
                f"key_func returned unhashable type "
                f"{type(key).__name__} for item {item!r}: {key!r}"
            )
        result[key].append(item)
    return result


def partition(lst: list, predicate: Callable) -> tuple[list, list]:
    """Split a list into two lists based on a predicate.

    Returns a tuple of (matching, non_matching).
    """
    matching = []
    non_matching = []
    for item in lst:
        if predicate(item):
            matching.append(item)
        else:
            non_matching.append(item)
    return matching, non_matching
