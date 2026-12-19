from typing import Annotated, Any, Literal, TypedDict

from stringcase import snakecase, camelcase

from jetblack_serialization import Annotation, SerializerConfig
from jetblack_serialization.json import (
    serialize_typed,
    deserialize_typed,
    field_type_selector,
    JSONValue,
)

CONFIG = SerializerConfig(
    key_serializer=camelcase,
    key_deserializer=snakecase,
)


class ShapeBase(TypedDict):
    type: Literal['circle', 'rectangle']
    name: str


class ShapeCircle(ShapeBase):
    radius: float


class ShapeRectangle(ShapeBase):
    width: float
    height: float


def shape_type_selector(
        data: Any,
        type_annotation: Annotation,
        is_serializing: bool,
        config: SerializerConfig
) -> Annotation:
    assert isinstance(data, dict)
    key = 'type'
    tag = key if is_serializing else config.serialize_key(key)
    match data.get(tag):
        case 'circle':
            return ShapeCircle
        case 'rectangle':
            return ShapeRectangle
        case _:
            raise ValueError(f"Unknown shape type: {data.get(tag)}")


shape_type_selector2 = field_type_selector(
    'type',
    {
        'circle': ShapeCircle,
        'rectangle': ShapeRectangle
    }
)

type Shape = Annotated[
    ShapeCircle | ShapeRectangle,
    JSONValue(type_selector=shape_type_selector)
]

type Shape2 = Annotated[
    ShapeCircle | ShapeRectangle,
    JSONValue(type_selector=shape_type_selector2)
]


def main() -> None:
    circle = ShapeCircle(name='henry', type='circle', radius=1.0)
    text = serialize_typed(circle, Shape, CONFIG)

    roundtrip = deserialize_typed(
        text,
        Annotated[
            ShapeCircle | ShapeRectangle,
            JSONValue(type_selector=shape_type_selector)
        ],
        CONFIG
    )

    assert circle == roundtrip

    roundtrip = deserialize_typed(text, Shape, CONFIG)

    assert circle == roundtrip

    roundtrip = deserialize_typed(text, Shape2, CONFIG)

    assert circle == roundtrip


if __name__ == "__main__":
    main()
