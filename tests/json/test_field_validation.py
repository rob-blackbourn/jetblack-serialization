from typing import Annotated, TypedDict

import pytest

from jetblack_serialization import FieldValidator, gt, min_length
from jetblack_serialization.json import serialize_typed, deserialize_typed


class TypeWithFieldValidation(TypedDict):
    a: Annotated[int, FieldValidator(gt(0))]
    b: Annotated[list[int], FieldValidator(min_length(2))]


def test_field_validation() -> None:
    # This shouldn't raise.
    original = TypeWithFieldValidation(a=1, b=[1, 2, 3])
    text = serialize_typed(original, TypeWithFieldValidation)
    deserialize_typed(text, TypeWithFieldValidation)

    with pytest.raises(ValueError):
        # This should raise as 0 is not greater than 0.
        original = TypeWithFieldValidation(a=0, b=[1, 2, 3])
        text = serialize_typed(original, TypeWithFieldValidation)
        deserialize_typed(text, TypeWithFieldValidation)

    with pytest.raises(ValueError):
        # This should raise as [1] has a length less than 2.
        original = TypeWithFieldValidation(a=1, b=[1])
        text = serialize_typed(original, TypeWithFieldValidation)
        deserialize_typed(text, TypeWithFieldValidation)
