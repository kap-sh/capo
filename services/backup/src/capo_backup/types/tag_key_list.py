"""Generated from Smithy shape ``com.amazonaws.backup#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.string

TagKeyList: TypeAlias = list["capo_backup.types.string.string"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
