"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowAliasSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_alias_summary

FlowAliasSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.flow_alias_summary.FlowAliasSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> FlowAliasSummaries:
    import capo_bedrock_agent.types.flow_alias_summary

    out: FlowAliasSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.flow_alias_summary.deserialize_json(item))
    return out
