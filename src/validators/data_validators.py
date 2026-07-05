"""Data validation functions."""

from typing import Any


def validate_range(value: float, min_val: float, max_val: float) -> bool:
    """Validate that a value is within the specified range (inclusive)."""
    return min_val <= value <= max_val


def validate_type(value: Any, expected_type: type) -> bool:
    """Validate that a value is of the expected type."""
    return isinstance(value, expected_type)


def validate_non_empty(value: Any) -> bool:
    """Validate that a value is not empty/None/falsy."""
    if value is None:
        return False
    if isinstance(value, (str, list, dict, tuple, set)):
        return len(value) > 0
    return True


def validate_length(
    value: str | list, min_length: int = 0, max_length: int | None = None
) -> bool:
    """Validate the length of a string or list.

    Raises:
        TypeError: If value doesn't support len().
    """
    try:
        length = len(value)
    except TypeError:
        raise TypeError("Value must support len()")
    if length < min_length:
        return False
    if max_length is not None and length > max_length:
        return False
    return True


def validate_schema(data: dict, schema: dict) -> tuple[bool, list[str]]:
    """Validate a dictionary against a schema definition.

    Schema format:
        {"field_name": {"type": type, "required": bool, "min": num, "max": num}}

    Returns:
        Tuple of (is_valid, list of error messages).

    Raises:
        TypeError: If data or schema is not a dict.
    """
    if not isinstance(data, dict):
        raise TypeError(
            f"data must be a dict, got {type(data).__name__}"
        )
    if not isinstance(schema, dict):
        raise TypeError(
            f"schema must be a dict, got {type(schema).__name__}"
        )

    errors = []

    for field, rules in schema.items():
        is_required = rules.get("required", False)

        if field not in data:
            if is_required:
                errors.append(f"Missing required field: {field}")
            continue

        value = data[field]

        if "type" in rules and not isinstance(value, rules["type"]):
            errors.append(
                f"Field '{field}' expected type {rules['type'].__name__}, "
                f"got {type(value).__name__}"
            )
            continue

        if "min" in rules and isinstance(value, (int, float)):
            if value < rules["min"]:
                errors.append(
                    f"Field '{field}' value {value} is below minimum {rules['min']}"
                )

        if "max" in rules and isinstance(value, (int, float)):
            if value > rules["max"]:
                errors.append(
                    f"Field '{field}' value {value} exceeds maximum {rules['max']}"
                )

        if "min_length" in rules and isinstance(value, (str, list)):
            if len(value) < rules["min_length"]:
                errors.append(
                    f"Field '{field}' length {len(value)} is below minimum "
                    f"{rules['min_length']}"
                )

        if "max_length" in rules and isinstance(value, (str, list)):
            if len(value) > rules["max_length"]:
                errors.append(
                    f"Field '{field}' length {len(value)} exceeds maximum "
                    f"{rules['max_length']}"
                )

    return len(errors) == 0, errors
