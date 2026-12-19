"""JSON Serialization"""

from .annotations import JSONValue, JSONObject, JSONProperty, TypeSelector
from .serialization import (
    serialize,
    deserialize
)
from .typed_serializer import serialize_typed
from .typed_deserializer import (
    from_json_value,
    deserialize_typed
)
from .untyped_serializer import serialize_untyped
from .untyped_deserializer import deserialize_untyped
from .utils import field_type_selector

__all__ = [
    # .annotations
    'JSONValue',
    'JSONObject',
    'JSONProperty',
    'TypeSelector',

    # .serialization
    'serialize',
    'deserialize',

    # .typed_serializer
    'serialize_typed',

    # .typed_deserializer
    'from_json_value',
    'deserialize_typed',

    # .untyped_serializer
    'serialize_untyped',

    # .untyped_deserializer
    'deserialize_untyped',

    # .utils
    'field_type_selector',
]
