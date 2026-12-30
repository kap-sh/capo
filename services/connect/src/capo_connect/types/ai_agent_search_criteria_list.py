"""Generated from Smithy shape ``com.amazonaws.connect#AiAgentSearchCriteriaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.ai_agent_search_criteria

AiAgentSearchCriteriaList: TypeAlias = list[
    "capo_connect.types.ai_agent_search_criteria.AiAgentSearchCriteria"
]


# --- restJson1 ser/de ---
def serialize_json(value: AiAgentSearchCriteriaList) -> list:
    import capo_connect.types.ai_agent_search_criteria

    out: list = []
    for item in value:
        out.append(capo_connect.types.ai_agent_search_criteria.serialize_json(item))
    return out
