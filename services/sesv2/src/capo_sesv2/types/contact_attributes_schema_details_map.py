"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesSchemaDetailsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name
    import capo_sesv2.types.contact_attributes_schema_detail

ContactAttributesSchemaDetailsMap: TypeAlias = dict[
    "capo_sesv2.types.contact_attribute_name.ContactAttributeName",
    "capo_sesv2.types.contact_attributes_schema_detail.ContactAttributesSchemaDetail",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContactAttributesSchemaDetailsMap:
    out: ContactAttributesSchemaDetailsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sesv2.types.contact_attributes_schema_detail

        out[key] = capo_sesv2.types.contact_attributes_schema_detail._deserialize_json(
            value
        )
    return out
