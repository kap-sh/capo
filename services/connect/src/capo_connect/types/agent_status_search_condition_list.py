"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.agent_status_search_criteria

AgentStatusSearchConditionList: TypeAlias = list[
    "capo_connect.types.agent_status_search_criteria.AgentStatusSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentStatusSearchConditionList) -> list:
    import capo_connect.types.agent_status_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.agent_status_search_criteria._serialize_json(item)
        )
    return out
