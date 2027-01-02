"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessToolResultContentBlocks``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_tool_result_content_block

HarnessToolResultContentBlocks: TypeAlias = list[
    "capo_bedrock_agentcore.types.harness_tool_result_content_block.HarnessToolResultContentBlock"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessToolResultContentBlocks) -> list:
    import capo_bedrock_agentcore.types.harness_tool_result_content_block

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.harness_tool_result_content_block._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: HarnessToolResultContentBlocks) -> list[Any]:
    import capo_bedrock_agentcore.types.harness_tool_result_content_block

    return [
        capo_bedrock_agentcore.types.harness_tool_result_content_block._redact_sensitive(
            item
        )
        for item in value
    ]
