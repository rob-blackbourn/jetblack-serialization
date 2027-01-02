from typing import Mapping, TypedDict

from stringcase import snakecase, camelcase

from jetblack_serialization import SerializerConfig
from jetblack_serialization.json import deserialize, serialize

CONFIG = SerializerConfig(
    key_serializer=camelcase,
    key_deserializer=snakecase,
)


def test_issue_18() -> None:
    Basket = TypedDict('Basket', {'items': list[str]}, total=False)
    Other = TypedDict('Other', {'products': list[str]}, total=False)

    obj: Mapping = {}
    text = serialize(obj, Other)
    assert text == '{}'
    roundtrip = deserialize(text, Other)
    assert obj == roundtrip

    obj = {'items': []}
    text = serialize(obj, Basket)
    assert text == '{"items": []}'
    roundtrip = deserialize(text, Basket)
    assert obj == roundtrip

    obj = {}
    text = serialize({}, Basket)
    assert text == '{}'
    roundtrip = deserialize(text, Basket)
    assert obj == roundtrip
