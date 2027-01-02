"""Generated from Smithy shape ``com.amazonaws.resiliencehub#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.tag_key

TagKeyList: TypeAlias = list["capo_resiliencehub.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
