"""Field validators"""

from typing import Any

from .annotations import FieldValidatorCallback


def gt(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is greater than x."""
    def validator(value: Any) -> bool:
        return value > x
    return validator


def ge(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is greater than or equal to x."""
    def validator(value: Any) -> bool:
        return value >= x
    return validator


def lt(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is less than x."""
    def validator(value: Any) -> bool:
        return value < x
    return validator


def le(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is less than or equal to x."""
    def validator(value: Any) -> bool:
        return value <= x
    return validator


def min_length(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is a list with more than x items."""
    def validator(value: Any) -> bool:
        return isinstance(value, list) and len(value) > x
    return validator


def max_length(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is a list with less than x items."""
    def validator(value: Any) -> bool:
        return isinstance(value, list) and len(value) < x
    return validator
