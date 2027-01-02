"""Generated from Smithy shape ``com.amazonaws.ram#TagValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.tag_value

TagValueList: TypeAlias = list["capo_ram.types.tag_value.TagValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagValueList) -> list:
    return list(value)
