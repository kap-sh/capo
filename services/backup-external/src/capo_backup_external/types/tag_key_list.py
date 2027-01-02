"""Generated from Smithy shape ``com.amazonaws.backupexternal#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup_external.types.tag_key

TagKeyList: TypeAlias = list["capo_backup_external.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
