"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeStringValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_string_value

ContactAttributeStringValues: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_string_value.ContactAttributeStringValue"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributeStringValues) -> list:
    return list(value)


def deserialize_json(data: list) -> ContactAttributeStringValues:
    return [item for item in data if item is not None]


def redact_sensitive(value: ContactAttributeStringValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
