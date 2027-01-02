"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AgentVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.agent_version_summary

AgentVersionSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.agent_version_summary.AgentVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AgentVersionSummaries:
    import capo_bedrock_agent.types.agent_version_summary

    out: AgentVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.agent_version_summary._deserialize_json(item)
        )
    return out
