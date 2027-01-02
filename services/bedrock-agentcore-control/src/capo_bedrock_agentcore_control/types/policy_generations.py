"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyGenerations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_generation

PolicyGenerations: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.policy_generation.PolicyGeneration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyGenerations:
    import capo_bedrock_agentcore_control.types.policy_generation

    out: PolicyGenerations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.policy_generation._deserialize_json(
                item
            )
        )
    return out
