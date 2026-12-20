from typing import Annotated, Any, TypedDict

from jetblack_serialization import (
    Annotation,
    FieldValidator,
    FieldValidatorCallback,
    SerializerConfig,
)
from jetblack_serialization.json import serialize_typed, deserialize_typed


def gt(x: int) -> FieldValidatorCallback:
    def validator(
            key: str,
            obj: Any,
            _annotation: Annotation,
            _is_serializing: bool,
            _config: SerializerConfig
    ) -> bool:
        return key in obj and obj[key] > x
    return validator


class TypeWithFieldValidation(TypedDict):
    a: Annotated[int, FieldValidator(gt(0))]


def test_field_validation() -> None:
    try:
        original = TypeWithFieldValidation(a=1)
        text = serialize_typed(original, TypeWithFieldValidation)
        deserialize_typed(text, TypeWithFieldValidation)
    except ValueError:
        assert False, "Should pass validation"

    try:
        original = TypeWithFieldValidation(a=0)
        text = serialize_typed(original, TypeWithFieldValidation)
        deserialize_typed(text, TypeWithFieldValidation)
        assert False, "Should fail validation"
    except ValueError:
        pass
