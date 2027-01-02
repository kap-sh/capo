"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.agent_search_filter

AgentSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.agent_search_filter.AgentSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSearchFilterList) -> list:
    import capo_quicksight.types.agent_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.agent_search_filter._serialize_json(item))
    return out
