"""Generated from Smithy shape ``com.amazonaws.inspector2#ResourceTagFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.tag_filter

ResourceTagFilterList: TypeAlias = list["capo_inspector2.types.tag_filter.TagFilter"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTagFilterList) -> list:
    import capo_inspector2.types.tag_filter

    out: list = []
    for item in value:
        out.append(capo_inspector2.types.tag_filter._serialize_json(item))
    return out
