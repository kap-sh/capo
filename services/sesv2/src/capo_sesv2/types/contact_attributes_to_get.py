"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesToGet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name

ContactAttributesToGet: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactAttributesToGet) -> list:
    return list(value)
