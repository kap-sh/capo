"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessSystemPrompt``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_system_content_block

HarnessSystemPrompt: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.harness_system_content_block.HarnessSystemContentBlock"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessSystemPrompt) -> list:
    import capo_bedrock_agentcore_control.types.harness_system_content_block

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.harness_system_content_block._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> HarnessSystemPrompt:
    import capo_bedrock_agentcore_control.types.harness_system_content_block

    out: HarnessSystemPrompt = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.harness_system_content_block._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: HarnessSystemPrompt) -> list[Any]:
    import capo_bedrock_agentcore_control.types.harness_system_content_block

    return [
        capo_bedrock_agentcore_control.types.harness_system_content_block._redact_sensitive(
            item
        )
        for item in value
    ]
