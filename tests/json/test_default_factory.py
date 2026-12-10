from typing import Annotated, NotRequired, TypedDict

from jetblack_serialization import DefaultValue, DefaultFactory
from jetblack_serialization.json import serialize_typed, deserialize_typed


class TypeWithDefault(TypedDict, total=False):
    a: int
    b: NotRequired[Annotated[str, DefaultValue("hello")]]


class TypeWithDefaultFactory(TypedDict, total=False):
    a: int
    b: Annotated[str, DefaultFactory(lambda : "hello")]


def test_default() -> None:
    original = TypeWithDefault(a=1)
    text = serialize_typed(original, TypeWithDefault)
    roundtrip = deserialize_typed(text, TypeWithDefault)
    assert 'b' not in original
    assert 'b' in roundtrip and roundtrip['b'] == 'hello'


def test_default_factory() -> None:
    original = TypeWithDefaultFactory(a=1)
    text = serialize_typed(original, TypeWithDefaultFactory)
    roundtrip = deserialize_typed(text, TypeWithDefaultFactory)
    assert 'b' not in original
    assert 'b' in roundtrip and roundtrip['b'] == 'hello'
