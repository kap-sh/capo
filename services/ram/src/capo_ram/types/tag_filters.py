"""Generated from Smithy shape ``com.amazonaws.ram#TagFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.tag_filter

TagFilters: TypeAlias = list["capo_ram.types.tag_filter.TagFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagFilters) -> list:
    import capo_ram.types.tag_filter

    out: list = []
    for item in value:
        out.append(capo_ram.types.tag_filter._serialize_json(item))
    return out
