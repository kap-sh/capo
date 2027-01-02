"""Generated from Smithy shape ``com.amazonaws.quicksight#GroupSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.group_search_filter

GroupSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.group_search_filter.GroupSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupSearchFilterList) -> list:
    import capo_quicksight.types.group_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.group_search_filter._serialize_json(item))
    return out
