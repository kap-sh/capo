"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchAppsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.search_apps_filter

SearchAppsFilterList: TypeAlias = list[
    "capo_quicksight.types.search_apps_filter.SearchAppsFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchAppsFilterList) -> list:
    import capo_quicksight.types.search_apps_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.search_apps_filter._serialize_json(item))
    return out
