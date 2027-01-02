"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.tag_key

TagKeyList: TypeAlias = list["capo_codeguru_security.types.tag_key.TagKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagKeyList) -> list:
    return list(value)
