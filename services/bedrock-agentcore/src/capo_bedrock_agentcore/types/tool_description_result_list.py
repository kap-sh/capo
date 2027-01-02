"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ToolDescriptionResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.tool_description_output

ToolDescriptionResultList: TypeAlias = list[
    "capo_bedrock_agentcore.types.tool_description_output.ToolDescriptionOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ToolDescriptionResultList:
    import capo_bedrock_agentcore.types.tool_description_output

    out: ToolDescriptionResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.tool_description_output._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ToolDescriptionResultList) -> list[Any]:
    import capo_bedrock_agentcore.types.tool_description_output

    return [
        capo_bedrock_agentcore.types.tool_description_output._redact_sensitive(item)
        for item in value
    ]
