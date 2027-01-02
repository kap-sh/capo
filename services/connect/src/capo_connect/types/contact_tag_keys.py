"""Generated from Smithy shape ``com.amazonaws.connect#ContactTagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_tag_key

ContactTagKeys: TypeAlias = list["capo_connect.types.contact_tag_key.ContactTagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactTagKeys) -> list:
    return list(value)
