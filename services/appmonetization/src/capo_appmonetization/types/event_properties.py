"""Generated from Smithy shape ``com.amazonaws.appmonetization#EventProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.property_key
    import capo_appmonetization.types.property_value

EventProperties: TypeAlias = dict[
    "capo_appmonetization.types.property_key.PropertyKey",
    "capo_appmonetization.types.property_value.PropertyValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: EventProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
