"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributeStringValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_string_value

ContactAttributeStringValues: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_string_value.ContactAttributeStringValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributeStringValues) -> list:
    return list(value)


def _redact_sensitive(value: ContactAttributeStringValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
