"""Tests for calculator advanced operations."""

import math

import pytest

from src.calculator.advanced import factorial, logarithm, power, square_root


class TestPower:
    def test_positive_exponent(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5

    def test_fractional_exponent(self):
        assert power(4, 0.5) == 2.0


class TestSquareRoot:
    def test_perfect_square(self):
        assert square_root(9) == 3.0

    def test_zero(self):
        assert square_root(0) == 0.0

    def test_non_perfect_square(self):
        assert abs(square_root(2) - math.sqrt(2)) < 1e-10

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            square_root(-1)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_positive(self):
        assert factorial(5) == 120

    def test_large(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="integers"):
            factorial(3.5)


class TestLogarithm:
    def test_natural_log(self):
        assert abs(logarithm(math.e) - 1.0) < 1e-10

    def test_log_base_10(self):
        assert abs(logarithm(100, 10) - 2.0) < 1e-10

    def test_log_base_2(self):
        assert abs(logarithm(8, 2) - 3.0) < 1e-10

    def test_non_positive_raises(self):
        with pytest.raises(ValueError, match="non-positive"):
            logarithm(0)

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-positive"):
            logarithm(-5)

    def test_invalid_base_zero_raises(self):
        with pytest.raises(ValueError, match="base must be positive"):
            logarithm(10, 0)

    def test_invalid_base_one_raises(self):
        with pytest.raises(ValueError, match="base must be positive"):
            logarithm(10, 1)

    def test_negative_base_raises(self):
        with pytest.raises(ValueError, match="base must be positive"):
            logarithm(10, -2)
