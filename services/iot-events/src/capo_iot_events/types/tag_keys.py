"""Generated from Smithy shape ``com.amazonaws.iotevents#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.tag_key

TagKeys: TypeAlias = list["capo_iot_events.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeys) -> list:
    return list(value)
