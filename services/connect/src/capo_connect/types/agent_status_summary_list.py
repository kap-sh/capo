"""Generated from Smithy shape ``com.amazonaws.connect#AgentStatusSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.agent_status_summary

AgentStatusSummaryList: TypeAlias = list[
    "capo_connect.types.agent_status_summary.AgentStatusSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentStatusSummaryList:
    import capo_connect.types.agent_status_summary

    out: AgentStatusSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.agent_status_summary._deserialize_json(item))
    return out
