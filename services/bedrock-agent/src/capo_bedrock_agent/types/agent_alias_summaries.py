"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentAliasSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_alias_summary

AgentAliasSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.agent_alias_summary.AgentAliasSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentAliasSummaries:
    import capo_bedrock_agent.types.agent_alias_summary

    out: AgentAliasSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.agent_alias_summary._deserialize_json(item))
    return out
