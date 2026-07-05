"""Advanced mathematical operations."""

import math


def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent.

    Raises:
        ValueError: If base is zero and exponent is negative.
        OverflowError: If the result is too large to represent.
    """
    if base == 0 and exponent < 0:
        raise ValueError("Cannot raise zero to a negative power")
    try:
        return base**exponent
    except OverflowError:
        raise OverflowError(
            f"Result of {base}**{exponent} is too large to represent"
        )


def square_root(n: float) -> float:
    """Calculate the square root of n.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("Cannot calculate square root of a negative number")
    return math.sqrt(n)


def factorial(n: int) -> int:
    """Calculate the factorial of n.

    Raises:
        ValueError: If n is negative.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError("Factorial is only defined for integers")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def logarithm(n: float, base: float = math.e) -> float:
    """Calculate the logarithm of n with the given base.

    Raises:
        ValueError: If n is non-positive or base is invalid.
    """
    if n <= 0:
        raise ValueError("Logarithm is not defined for non-positive numbers")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1")
    return math.log(n, base)
