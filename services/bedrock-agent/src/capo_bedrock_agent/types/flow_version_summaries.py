"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_version_summary

FlowVersionSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.flow_version_summary.FlowVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowVersionSummaries:
    import capo_bedrock_agent.types.flow_version_summary

    out: FlowVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.flow_version_summary._deserialize_json(item)
        )
    return out
