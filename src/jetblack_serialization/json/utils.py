from typing import Any

from ..config import SerializerConfig
from ..types import Annotation

from .annotations import TypeSelector


def field_type_selector(
        field: str,
        field_types: dict[str, Any]
) -> TypeSelector:

    def type_selector(
            data: Any,
            _type_annotation: Annotation,
            is_serializing: bool,
            config: SerializerConfig
    ) -> Annotation:
        assert isinstance(data, dict)
        tag = field if is_serializing else config.serialize_key(field)
        value = data.get(tag)
        if isinstance(value, str) and value in field_types:
            return field_types[value]
        else:
            raise ValueError(f"Unknown shape type: {value}")

    return type_selector
