"""Tests for data validators."""

import pytest

from src.validators.data_validators import (
    validate_length,
    validate_non_empty,
    validate_range,
    validate_schema,
    validate_type,
)


class TestValidateRange:
    def test_within_range(self):
        assert validate_range(5, 1, 10) is True

    def test_at_min(self):
        assert validate_range(1, 1, 10) is True

    def test_at_max(self):
        assert validate_range(10, 1, 10) is True

    def test_below_range(self):
        assert validate_range(0, 1, 10) is False

    def test_above_range(self):
        assert validate_range(11, 1, 10) is False


class TestValidateType:
    def test_correct_type_int(self):
        assert validate_type(42, int) is True

    def test_correct_type_str(self):
        assert validate_type("hello", str) is True

    def test_correct_type_list(self):
        assert validate_type([1, 2], list) is True

    def test_wrong_type(self):
        assert validate_type("hello", int) is False


class TestValidateNonEmpty:
    def test_none_is_empty(self):
        assert validate_non_empty(None) is False

    def test_empty_string(self):
        assert validate_non_empty("") is False

    def test_empty_list(self):
        assert validate_non_empty([]) is False

    def test_empty_dict(self):
        assert validate_non_empty({}) is False

    def test_non_empty_string(self):
        assert validate_non_empty("hello") is True

    def test_non_empty_list(self):
        assert validate_non_empty([1]) is True

    def test_numeric_zero_is_truthy(self):
        assert validate_non_empty(0) is True

    def test_boolean_false_is_truthy(self):
        assert validate_non_empty(False) is True


class TestValidateLength:
    def test_string_within_bounds(self):
        assert validate_length("hello", min_length=1, max_length=10) is True

    def test_string_too_short(self):
        assert validate_length("hi", min_length=5) is False

    def test_string_too_long(self):
        assert validate_length("hello world", max_length=5) is False

    def test_list_length(self):
        assert validate_length([1, 2, 3], min_length=2, max_length=5) is True

    def test_no_max_length(self):
        assert validate_length("any length string") is True

    def test_invalid_type_raises(self):
        with pytest.raises(TypeError, match="must support len"):
            validate_length(42)


class TestValidateSchema:
    def test_valid_schema(self):
        schema = {
            "name": {"type": str, "required": True},
            "age": {"type": int, "required": True, "min": 0, "max": 150},
        }
        data = {"name": "John", "age": 30}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is True
        assert errors == []

    def test_missing_required_field(self):
        schema = {"name": {"type": str, "required": True}}
        data = {}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert "Missing required field: name" in errors

    def test_wrong_type(self):
        schema = {"age": {"type": int, "required": True}}
        data = {"age": "thirty"}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert any("expected type" in e for e in errors)

    def test_value_below_min(self):
        schema = {"age": {"type": int, "required": True, "min": 0}}
        data = {"age": -1}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert any("below minimum" in e for e in errors)

    def test_value_above_max(self):
        schema = {"age": {"type": int, "required": True, "max": 150}}
        data = {"age": 200}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert any("exceeds maximum" in e for e in errors)

    def test_optional_field_missing_ok(self):
        schema = {"nickname": {"type": str, "required": False}}
        data = {}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is True

    def test_min_length_validation(self):
        schema = {"name": {"type": str, "required": True, "min_length": 3}}
        data = {"name": "Jo"}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert any("below minimum" in e for e in errors)

    def test_max_length_validation(self):
        schema = {"name": {"type": str, "required": True, "max_length": 5}}
        data = {"name": "Jonathan"}
        is_valid, errors = validate_schema(data, schema)
        assert is_valid is False
        assert any("exceeds maximum" in e for e in errors)
