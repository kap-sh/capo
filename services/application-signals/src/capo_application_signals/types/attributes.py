"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Attributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.key_attribute_name
    import capo_application_signals.types.key_attribute_value

Attributes: TypeAlias = dict[
    "capo_application_signals.types.key_attribute_name.KeyAttributeName",
    "capo_application_signals.types.key_attribute_value.KeyAttributeValue",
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
