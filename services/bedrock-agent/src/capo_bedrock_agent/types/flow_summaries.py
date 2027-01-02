"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_summary

FlowSummaries: TypeAlias = list["capo_bedrock_agent.types.flow_summary.FlowSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowSummaries:
    import capo_bedrock_agent.types.flow_summary

    out: FlowSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.flow_summary._deserialize_json(item))
    return out
