# Field Validation

There is a `FieldValidator` annotation. This can
be used in conjunction with the other annotations.

For example:

```python
from datetime import datetime
from typing import Optional, TypedDict, Union, Annotated
from jetblack_serialization import FieldValidator, gt

class Book(TypedDict, total=False):
    book_id: int
    title: str
    author: str
    publication_date: datetime
    keywords: list[str]
    phrases: list[str]
    age: Optional[Union[datetime, int]]
    pages: Annotated[Optional[int], DefaultValue(1), FieldValidator(gt(0))]
```

The `gt` utility generates a function to check the deserialized value.
It looks like the following.

```python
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
```
