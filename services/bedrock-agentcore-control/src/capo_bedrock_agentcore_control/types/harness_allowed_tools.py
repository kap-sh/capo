"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessAllowedTools``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_allowed_tool

HarnessAllowedTools: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.harness_allowed_tool.HarnessAllowedTool"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessAllowedTools) -> list:
    return list(value)


def _deserialize_json(data: list) -> HarnessAllowedTools:
    return [item for item in data if item is not None]
