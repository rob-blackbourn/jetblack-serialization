from typing import Annotated, TypedDict

import pytest

from jetblack_serialization import FieldValidator, gt
from jetblack_serialization.json import serialize_typed, deserialize_typed


class TypeWithFieldValidation(TypedDict):
    a: Annotated[int, FieldValidator(gt(0))]


def test_field_validation() -> None:
    # This shouldn't raise.
    original = TypeWithFieldValidation(a=1)
    text = serialize_typed(original, TypeWithFieldValidation)
    deserialize_typed(text, TypeWithFieldValidation)

    with pytest.raises(ValueError):
        # This should raise as 0 is not greater than 0.
        original = TypeWithFieldValidation(a=0)
        text = serialize_typed(original, TypeWithFieldValidation)
        deserialize_typed(text, TypeWithFieldValidation)
