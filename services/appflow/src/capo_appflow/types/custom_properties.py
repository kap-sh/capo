"""Generated from Smithy shape ``com.amazonaws.appflow#CustomProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.custom_property_key
    import capo_appflow.types.custom_property_value

CustomProperties: TypeAlias = dict[
    "capo_appflow.types.custom_property_key.CustomPropertyKey",
    "capo_appflow.types.custom_property_value.CustomPropertyValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CustomProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> CustomProperties:
    out: CustomProperties = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
