"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.tag_key

TagKeyList: TypeAlias = list["capo_simspaceweaver.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
