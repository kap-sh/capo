"""Generated from Smithy shape ``com.amazonaws.connect#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.attribute_name
    import capo_connect.types.attribute_value

Attributes: TypeAlias = dict[
    "capo_connect.types.attribute_name.AttributeName",
    "capo_connect.types.attribute_value.AttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Attributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> Attributes:
    out: Attributes = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
