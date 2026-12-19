"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesSchema``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name
    import capo_sesv2.types.contact_attribute_type

ContactAttributesSchema: TypeAlias = dict[
    "capo_sesv2.types.contact_attribute_name.ContactAttributeName",
    "capo_sesv2.types.contact_attribute_type.ContactAttributeType",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: ContactAttributesSchema) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sesv2.types.contact_attribute_type

        out[key] = capo_sesv2.types.contact_attribute_type.serialize_json(value)
    return out


def deserialize_json(data: dict) -> ContactAttributesSchema:
    out: ContactAttributesSchema = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sesv2.types.contact_attribute_type

        out[key] = capo_sesv2.types.contact_attribute_type.deserialize_json(value)
    return out
