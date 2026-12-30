"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.agent_summary

AgentSummaryList: TypeAlias = list["capo_quicksight.types.agent_summary.AgentSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AgentSummaryList:
    import capo_quicksight.types.agent_summary

    out: AgentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.agent_summary.deserialize_json(item))
    return out
