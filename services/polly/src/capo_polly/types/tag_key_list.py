"""Generated from Smithy shape ``com.amazonaws.polly#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.tag_key

TagKeyList: TypeAlias = list["capo_polly.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
