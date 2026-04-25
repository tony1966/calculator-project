import math
from typing import Union


def add(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Returns the sum of two numbers."""
    return a + b


def subtract(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Returns the difference of two numbers."""
    return a - b


def multiply(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Returns the product of two numbers."""
    return a * b


def divide(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Returns the quotient of two numbers.
    Raises ValueError if b is zero.
    """
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


def power(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """Returns a raised to the power of b."""
    return math.pow(a, b)


def sqrt(a: Union[int, float]) -> Union[int, float]:
    """
    Returns the square root of a number.
    Raises ValueError if a is negative.
    """
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number")
    return math.sqrt(a)


def sin(a: Union[int, float]) -> float:
    """Returns the sine of an angle in degrees."""
    return math.sin(math.radians(a))


def cos(a: Union[int, float]) -> float:
    """Returns the cosine of an angle in degrees."""
    return math.cos(math.radians(a))


def tan(a: Union[int, float]) -> float:
    """
    Returns the tangent of an angle in degrees.
    Raises ValueError if tangent is undefined (e.g., 90, 270 degrees).
    """
    if abs(a % 180 - 90) < 1e-9:
        raise ValueError("Tangent is undefined for this angle")
    return math.tan(math.radians(a))


def log10(a: Union[int, float]) -> float:
    """
    Returns the base-10 logarithm of a number.
    Raises ValueError if a is non-positive.
    """
    if a <= 0:
        raise ValueError("Logarithm of non-positive number")
    return math.log10(a)


def ln(a: Union[int, float]) -> float:
    """
    Returns the natural logarithm of a number.
    Raises ValueError if a is non-positive.
    """
    if a <= 0:
        raise ValueError("Logarithm of non-positive number")
    return math.log(a)
