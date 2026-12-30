"""Generated from Smithy shape ``com.amazonaws.quicksight#AgentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.agent_summary

AgentSummaries: TypeAlias = list["capo_quicksight.types.agent_summary.AgentSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AgentSummaries:
    import capo_quicksight.types.agent_summary

    out: AgentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.agent_summary.deserialize_json(item))
    return out
