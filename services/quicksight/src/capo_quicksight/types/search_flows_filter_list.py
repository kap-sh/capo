"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchFlowsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.search_flows_filter

SearchFlowsFilterList: TypeAlias = list[
    "capo_quicksight.types.search_flows_filter.SearchFlowsFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchFlowsFilterList) -> list:
    import capo_quicksight.types.search_flows_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.search_flows_filter._serialize_json(item))
    return out
