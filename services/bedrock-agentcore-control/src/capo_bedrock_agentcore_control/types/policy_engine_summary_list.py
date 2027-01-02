"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyEngineSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_engine_summary

PolicyEngineSummaryList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.policy_engine_summary.PolicyEngineSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyEngineSummaryList:
    import capo_bedrock_agentcore_control.types.policy_engine_summary

    out: PolicyEngineSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.policy_engine_summary._deserialize_json(
                item
            )
        )
    return out
