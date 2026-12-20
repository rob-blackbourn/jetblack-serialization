"""Field validators"""

from typing import Any

from .annotations import FieldValidatorCallback
from .config import SerializerConfig
from .types import Annotation


def gt(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is greater than x."""
    def validator(
            key: str,
            obj: Any,
            _annotation: Annotation,
            is_serializing: bool,
            config: SerializerConfig
    ) -> bool:
        tag = key if is_serializing else config.serialize_key(key)
        return tag in obj and obj[tag] > x
    return validator


def ge(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is greater than or equal to x."""
    def validator(
            key: str,
            obj: Any,
            _annotation: Annotation,
            is_serializing: bool,
            config: SerializerConfig
    ) -> bool:
        tag = key if is_serializing else config.serialize_key(key)
        return tag in obj and obj[tag] >= x
    return validator


def lt(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is less than x."""
    def validator(
            key: str,
            obj: Any,
            _annotation: Annotation,
            is_serializing: bool,
            config: SerializerConfig
    ) -> bool:
        tag = key if is_serializing else config.serialize_key(key)
        return tag in obj and obj[tag] < x
    return validator


def le(x: int) -> FieldValidatorCallback:
    """Creates a field validator that checks if a field's value is less than or equal to x."""
    def validator(
            key: str,
            obj: Any,
            _annotation: Annotation,
            is_serializing: bool,
            config: SerializerConfig
    ) -> bool:
        tag = key if is_serializing else config.serialize_key(key)
        return tag in obj and obj[tag] <= x
    return validator
