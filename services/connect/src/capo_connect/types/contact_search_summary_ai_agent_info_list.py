"""Generated from Smithy shape ``com.amazonaws.connect#ContactSearchSummaryAiAgentInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.contact_search_summary_ai_agent_info

ContactSearchSummaryAiAgentInfoList: TypeAlias = list[
    "capo_connect.types.contact_search_summary_ai_agent_info.ContactSearchSummaryAiAgentInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContactSearchSummaryAiAgentInfoList:
    import capo_connect.types.contact_search_summary_ai_agent_info

    out: ContactSearchSummaryAiAgentInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.contact_search_summary_ai_agent_info._deserialize_json(
                item
            )
        )
    return out
