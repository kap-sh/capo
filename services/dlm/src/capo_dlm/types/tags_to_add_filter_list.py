"""Generated from Smithy shape ``com.amazonaws.dlm#TagsToAddFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.tag_filter

TagsToAddFilterList: TypeAlias = list["capo_dlm.types.tag_filter.TagFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagsToAddFilterList) -> list:
    return list(value)
