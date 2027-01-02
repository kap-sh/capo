"""Generated from Smithy shape ``com.amazonaws.securityagent#AgentSpaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_summary

AgentSpaceSummaryList: TypeAlias = list[
    "capo_securityagent.types.agent_space_summary.AgentSpaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentSpaceSummaryList:
    import capo_securityagent.types.agent_space_summary

    out: AgentSpaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.agent_space_summary._deserialize_json(item))
    return out
