"""Generated from Smithy shape ``com.amazonaws.bedrockagent#ActionGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.action_group_summary

ActionGroupSummaries: TypeAlias = list[
    "capo_bedrock_agent.types.action_group_summary.ActionGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ActionGroupSummaries:
    import capo_bedrock_agent.types.action_group_summary

    out: ActionGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent.types.action_group_summary._deserialize_json(item)
        )
    return out
