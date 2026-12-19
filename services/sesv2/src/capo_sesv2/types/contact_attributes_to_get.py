"""Generated from Smithy shape ``com.amazonaws.sesv2#ContactAttributesToGet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.contact_attribute_name

ContactAttributesToGet: TypeAlias = list[
    "capo_sesv2.types.contact_attribute_name.ContactAttributeName"
]


# --- restJson1 ser/de ---
def serialize_json(value: ContactAttributesToGet) -> list:
    return list(value)


def deserialize_json(data: list) -> ContactAttributesToGet:
    return [item for item in data if item is not None]
