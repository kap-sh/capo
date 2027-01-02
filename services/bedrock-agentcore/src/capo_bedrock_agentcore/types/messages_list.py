"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MessagesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.message_metadata

MessagesList: TypeAlias = list[
    "capo_bedrock_agentcore.types.message_metadata.MessageMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MessagesList:
    import capo_bedrock_agentcore.types.message_metadata

    out: MessagesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.message_metadata._deserialize_json(item)
        )
    return out
