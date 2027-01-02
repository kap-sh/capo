"""Generated from Smithy shape ``com.amazonaws.qconnect#ContactAttributeKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.contact_attribute_key

ContactAttributeKeys: TypeAlias = list[
    "capo_qconnect.types.contact_attribute_key.ContactAttributeKey"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactAttributeKeys:
    return [item for item in data if item is not None]
