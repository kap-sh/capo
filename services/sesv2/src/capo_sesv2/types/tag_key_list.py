"""Generated from Smithy shape ``com.amazonaws.sesv2#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.tag_key

TagKeyList: TypeAlias = list["capo_sesv2.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
