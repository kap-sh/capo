"""Generated from Smithy shape ``com.amazonaws.glacier#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.string

TagKeyList: TypeAlias = list["capo_glacier.types.string.string"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
