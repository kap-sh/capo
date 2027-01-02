"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_search_filter

DashboardSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.dashboard_search_filter.DashboardSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DashboardSearchFilterList) -> list:
    import capo_quicksight.types.dashboard_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.dashboard_search_filter._serialize_json(item))
    return out
