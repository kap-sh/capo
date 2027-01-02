"""Generated from Smithy shape ``com.amazonaws.qconnect#ContactAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.contact_attribute_key
    import capo_qconnect.types.contact_attribute_value

ContactAttributes: TypeAlias = dict[
    "capo_qconnect.types.contact_attribute_key.ContactAttributeKey",
    "capo_qconnect.types.contact_attribute_value.ContactAttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ContactAttributes) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
